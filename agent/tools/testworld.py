"""Run the isolated test copy of Factorio on localhost. Worlds: "factorio-testworld" (default) and
"factorio-testworld-v2" (set TESI_WORLD, or use the v2-*.cmd wrappers; own save, ports 27016/34198, milestones-v2/).

    python tools/testworld.py serve          # serve factorio-testworld until stopped (work is kept)
    python tools/testworld.py serve --fresh  # rebuild it from the scenario (the old save is backed up)
    python tools/testworld.py play           # open the game client and join the server
    python tools/testworld.py stop           # save and quit the running server
    python tools/testworld.py save-as BLUEPRINT   # factorio-testworld-BLUEPRINT, on request or when it is finished
    python tools/testworld.py complete-milestone NAME --target ITEM=RATE --area X1 Y1 X2 Y2 [--push]
    python tools/testworld.py save             plain Save of the running world, without stopping it
    python tools/testworld.py smoke          # try every bridge action on a throwaway copy of the world

The game copy is factorio-test/ inside the repo root (gitignored): the scenario is read from
factorio-test/client-data/scenarios and the served save is factorio-test/saves/factorio-testworld.zip.
The RCON password is generated into .rcon-password in the repo root (gitignored).
TESI_ROOT names another checkout that holds both; code, item data and milestones still come from this one.
"""
import argparse, json, os, secrets, shutil, socket, subprocess, sys, time
from contextlib import contextmanager
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))
from mcp_server.rcon import Rcon, lua_str          # noqa: E402
from tesi.blueprint import decode, encode  # noqa: E402
from tesi import milestone  # noqa: E402
from tesi.saves import (GAME_PORT, MARKER, RCON_PORT, SUFFIX, WORLD, SaveError, confirmed_save,  # noqa: E402
                        identity_file, new_identity, save_snapshot, verify_save)

# TESI_ROOT: the checkout that holds factorio-test/ and .rcon-password, when this one is a git worktree without them
ROOT = Path(os.environ.get("TESI_ROOT") or REPO.parent).resolve()
GAME = ROOT / "factorio-test"
EXE = GAME / "bin" / "x64" / ("factorio.exe" if os.name == "nt" else "factorio")
SAVES = GAME / "saves"
WORLD_SAVE = SAVES / f"{WORLD}.zip"
SAVE_EVERY = 600    # wall-clock seconds between plain saves while serving
PORT = RCON_PORT    # RCON (TCP): 27015, v2 27016 (tesi.saves)
# GAME_PORT (UDP, what the client connects to): 34197, v2 34198 (tesi.saves)


def password() -> str:
    """Generated once, readable by the owner only (on Windows the file keeps the folder's permissions)."""
    f = ROOT / ".rcon-password"
    try:
        with os.fdopen(os.open(f, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), "w") as new:
            new.write(secrets.token_urlsafe(24))
    except FileExistsError:
        f.chmod(0o600)  # a file made by an earlier version
    return f.read_text().strip()


def common():
    return [str(EXE), "-c", str(GAME / "config" / "config.ini"), "--mod-directory", str(GAME / "mods")]


def server_settings() -> Path:
    f = GAME / "config" / (f"server-settings-{SUFFIX}.json" if SUFFIX else "server-settings.json")
    s = json.loads((GAME / "data" / "server-settings.example.json").read_text(encoding="utf-8"))
    s.update(name="tesi-test" + (f"-{SUFFIX}" if SUFFIX else ""), visibility={"public": False, "lan": False},
             require_user_verification=False, auto_pause=False, autosave_interval=0)
    f.write_text(json.dumps(s, indent=2), encoding="utf-8")
    return f


def bind_port(kind: int, port: int = 0) -> int:
    """Bind 127.0.0.1:port and release it; returns the port (port 0: any free one). OSError if something holds it."""
    with socket.socket(socket.AF_INET, kind) as s:
        if hasattr(socket, "SO_EXCLUSIVEADDRUSE"):  # Windows
            s.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
        elif kind == socket.SOCK_STREAM:  # elsewhere: ignore TIME_WAIT leftovers, a listener still blocks
            s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        s.bind(("127.0.0.1", port))
        return s.getsockname()[1]


def require_free_ports():
    for kind, port in ((socket.SOCK_DGRAM, GAME_PORT), (socket.SOCK_STREAM, PORT)):
        try:
            bind_port(kind, port)
        except OSError:
            raise SystemExit(f"port {port} is already in use (is a server running?): nothing was started or changed")


@contextmanager
def server(*start: str, isolated: bool = False):
    """Start a headless server (localhost only), yield an Rcon, quit it on exit.

    The configured ports must be free, or RCON could reach another world's server. isolated=True (throwaway work) uses free
    ports and a one-off password that no other server knows, so a successful login identifies the server just started."""
    if isolated:
        game_port, rcon_port = bind_port(socket.SOCK_DGRAM), bind_port(socket.SOCK_STREAM)
        secret, tag = secrets.token_urlsafe(24), "-tmp"
    else:
        require_free_ports()
        game_port, rcon_port, secret, tag = GAME_PORT, PORT, password(), ""
    log = (GAME / f"server-console{'-' + SUFFIX if SUFFIX else ''}{tag}.log").open("w", encoding="utf-8")
    p = subprocess.Popen(common() + [
        *start, "--server-settings", str(server_settings()),
        "--bind", f"127.0.0.1:{game_port}", "--rcon-bind", f"127.0.0.1:{rcon_port}", "--rcon-password", secret],
        stdout=log, stderr=subprocess.STDOUT)
    try:
        r = None
        for _ in range(240):
            if p.poll() is not None:
                raise RuntimeError(f"server exited with {p.returncode}, see {log.name}")
            try:
                r = Rcon("127.0.0.1", rcon_port, secret)
                break
            except OSError:
                time.sleep(1)
        if r is None:
            raise RuntimeError("RCON did not come up")
        r.run("/sc local x=1")  # first Lua command only warns about achievements
        r.run("/sc local x=1")
        r.proc = p
        yield r
        if p.poll() is None:
            try:
                r.run("/quit")
            except OSError:
                pass  # already quitting (stop command or Ctrl+C)
            try:
                p.wait(timeout=120)
            except subprocess.TimeoutExpired:
                print("the server did not quit in 120 s and is being killed", flush=True)
    finally:
        if p.poll() is None:
            p.kill()
            p.wait()
        log.close()


def lua(r: Rcon, code: str) -> str:
    return r.run("/sc " + " ".join(code.split())).strip()


def save_game(r: Rcon, path: Path):
    confirmed_save(lambda: r.run(f"/sc game.server_save({lua_str(path.stem)})"), path)


def save_world(r: Rcon, world: Path = WORLD_SAVE):
    """Plain Save (overwrites the loaded world), confirmed by the file on disk."""
    proc = getattr(r, "proc", None)
    confirmed_save(lambda: r.run("/server-save"), world, alive=proc and (lambda: proc.poll() is None))


def backup():
    if WORLD_SAVE.exists():
        old = ROOT / "archive" / "saves"
        old.mkdir(parents=True, exist_ok=True)
        stamp = time.strftime("%Y%m%d-%H%M%S")
        shutil.copy2(WORLD_SAVE, old / f"{WORLD}-{stamp}.zip")


def create_world():
    """Turn the scenario into the save that is served."""
    require_free_ports()  # before the old save is removed
    source = GAME / "client-data" / "scenarios" / WORLD
    shutil.copytree(source, GAME / "scenarios" / WORLD, dirs_exist_ok=True)
    WORLD_SAVE.unlink(missing_ok=True)  # backup() has already copied it
    with server("--start-server-load-scenario", WORLD, isolated=True) as r:
        save_game(r, WORLD_SAVE)


def smoke():
    """Runs on a copy of the world, which is deleted afterwards; the real save is not touched."""
    if not WORLD_SAVE.exists():
        create_world()
    copy = SAVES / "smoke-tmp.zip"
    shutil.copyfile(WORLD_SAVE, copy)
    try:
        with server("--start-server", str(copy), isolated=True) as r:
            run_smoke(r)
    finally:
        copy.unlink(missing_ok=True)


def run_smoke(r: Rcon):
    def step(name, *args):
        print(f"{name}: {r.call(name, *args)[:300].strip()}")

    info = json.loads(lua(r, """
        local s = game.surfaces.nauvis
        local maxx, n, kinds = 0, 0, {}
        for _, e in pairs(s.find_entities()) do
            n = n + 1
            kinds[e.name] = (kinds[e.name] or 0) + 1
            maxx = math.max(maxx, e.position.x)
        end
        local surfaces = {}
        for _, v in pairs(game.surfaces) do surfaces[#surfaces + 1] = v.name end
        rcon.print(helpers.table_to_json{surfaces = surfaces, entities = n, kinds = kinds, maxx = maxx,
            global_network = s.has_global_electric_network, tile = s.get_tile(0, 0).name})"""))
    print("world:", info)
    ox, oy = (int(info["maxx"]) // 32 + 3) * 32, 0  # at least two chunks east of anything on the map
    area = (ox - 10, oy - 10, ox + 20, oy + 20)
    print("test area:", area)
    lua(r, f"local s = game.surfaces.nauvis s.request_to_generate_chunks({{{ox}, {oy}}}, 2) "
           "s.force_generate_chunk_requests()")
    step("clear_area", *area)
    # inserter -> assembler -> inserter -> chest, fed from the west
    ent = lambda n, name, x, **kw: dict(entity_number=n, name=name, position={"x": x, "y": 0.5}, **kw)
    bp = encode({"blueprint": {"item": "blueprint", "version": 562949954797568, "entities": [
        ent(1, "inserter", 1.5, direction=12),
        ent(2, "assembling-machine-1", 3.5, recipe="iron-gear-wheel"),
        ent(3, "inserter", 5.5, direction=12),
        ent(4, "steel-chest", 6.5)]}})
    step("import_blueprint", bp, ox + 4, oy + 0.5)
    a, c = (ox + 3.5, oy + 0.5), (ox + 6.5, oy + 0.5)
    step("place_source", "item", "iron-plate", a[0] - 3, a[1], 100)
    step("place_source", "fluid", "water", a[0], a[1] + 8)
    got = decode(json.loads(r.call("read_area", *area))["bp"])["blueprint"]["entities"]
    print("read_area:", sorted(e["name"] for e in got))

    def measure():
        step("set_speed", 10)
        time.sleep(2)
        step("start_measure", "iron-gear-wheel", 1800, *c)
        for _ in range(30):
            time.sleep(1)
            res = r.call("result")
            if '"done":true' in res or '"ok":true' not in res:
                break
        print("result:", res.strip())
        step("get_status", *area)

    step("place_power", *area)
    step("check_power", *area)
    measure()
    step("set_speed", 1)
    # a rectangle far enough to need a chain of substations
    far = (ox + 150, oy + 150, ox + 270, oy + 200)
    step("place_power", *far)
    step("check_power", *far)
    step("clear_area", *area)


# a player who joins becomes admin, with cheat mode, in the map editor (flying, instant building)
SETUP_PLAYER = """
    local p = game.get_player(NAME)
    p.admin = true
    p.cheat_mode = true
    if p.controller_type ~= defines.controllers.editor then p.toggle_map_editor() end
    game.tick_paused = false"""


def serve():
    if "--fresh" in sys.argv:
        backup()  # the only automatic copy: --fresh would otherwise lose the current save
    if "--fresh" in sys.argv or not WORLD_SAVE.exists():
        create_world()
    with server("--start-server", str(WORLD_SAVE)) as r:
        print(f"serving {WORLD}: game 127.0.0.1:{GAME_PORT}, RCON 127.0.0.1:{PORT}. "
              "Stop with stop-server or Ctrl+C", flush=True)
        (SAVES / MARKER).write_text(WORLD_SAVE.stem, encoding="utf-8")
        token = new_identity()  # scripts that change the world check that they talk to this server
        lua(r, f'storage.tesi_identity = "{token}"')
        identity_file(SAVES).write_text(token, encoding="utf-8")
        print("entities in the world:", lua(r, "local n = 0 for _, s in pairs(game.surfaces) do n = n + #s.find_entities() end rcon.print(n)"), flush=True)
        for name in milestone.missing_entries(SAVES, REPO.parent):
            print("warning: save", name, "has no entry in milestones/TIMELINE.md", flush=True)
        done = set()
        saved = time.monotonic()
        confirmed, alive_at = False, time.time()
        try:
            while True:
                if time.monotonic() - saved >= SAVE_EVERY:
                    saved = time.monotonic()
                    try:
                        save_world(r)  # plain Save: overwrites the world, no new file
                        print(time.strftime("%H:%M:%S"), "saved", WORLD_SAVE.name, flush=True)
                    except SaveError as why:
                        print(time.strftime("%H:%M:%S"), "NOT saved:", why, flush=True)
                names = lua(r, "for _, p in pairs(game.connected_players) do rcon.print(p.name) end").splitlines()
                alive_at = time.time()
                for name in players_to_set_up(names, done):
                    lua(r, SETUP_PLAYER.replace("NAME", lua_str(name)))
                    print("set up", name, flush=True)
                done = set(names)
                time.sleep(2)
        except KeyboardInterrupt:
            try:
                save_world(r)
                confirmed = True
            except (OSError, SaveError) as why:
                print("could not save through the server:", why, flush=True)
        except OSError as why:
            print("lost the connection to the server:", why, flush=True)
        finally:
            (SAVES / MARKER).unlink(missing_ok=True)
            identity_file(SAVES).unlink(missing_ok=True)
    report_stop(r.proc.returncode, confirmed, alive_at)


def players_to_set_up(names: list, done: set) -> list:
    """Who gets admin, cheat mode and the editor: the name in config/player-name.txt only; without that file, whoever joins
    (the server listens on 127.0.0.1 only)."""
    owner = player_name()
    return [n for n in dict.fromkeys(names) if n and n not in done and (not owner or n == owner)]


def report_stop(returncode, confirmed: bool, alive_at: float):
    """Say "saved" only with evidence: our own confirmed save, or a clean exit that left a freshly written, readable world."""
    try:
        verify_save(WORLD_SAVE)
        written = WORLD_SAVE.stat().st_mtime
    except (OSError, RuntimeError):
        raise SystemExit(f"FAILED: {WORLD_SAVE} is missing or unreadable; restore a snapshot before serving again")
    when = time.strftime("%H:%M:%S", time.localtime(written))
    if confirmed or (returncode == 0 and written >= alive_at - 60):
        print(f"server stopped, work saved in {WORLD_SAVE} (written {when})")
    else:
        raise SystemExit(f"NOT CONFIRMED: the server ended (exit code {returncode}) without a confirmed save. "
                         f"{WORLD_SAVE.name} was last written at {when}; later changes may be lost")


def player_name() -> str:
    """The one name the client joins with, kept in config/player-name.txt (local, not in git)."""
    f = GAME / "config" / "player-name.txt"
    return f.read_text(encoding="utf-8").strip() if f.exists() else ""


def play():
    """Client of the test copy. It needs its own write folder, or it clashes with the server's lock.

    Without Steam running the client has no name and the server makes a new, empty character for it,
    so the name is fixed here: the world keeps the same character, inventory and editor mode.
    """
    name = player_name()
    if name:
        (GAME / "client-data").mkdir(exist_ok=True)
        (GAME / "client-data" / "player-data.json").write_text(json.dumps({"service-username": name}))
    else:
        print("warning: no config/player-name.txt, the client joins under whatever name Steam gives it")
    cfg = GAME / "config" / "config-client.ini"
    if not cfg.exists():
        # absolute paths: __PATH__executable__ would point into Steam if Steam relaunched the game
        cfg.write_text(f"[path]\nread-data={(GAME / 'data').as_posix()}\n"
                       f"write-data={(GAME / 'client-data').as_posix()}\n"
                       "[sound]\nmaster-volume=0.02\n", encoding="utf-8")
    # stops the Steam build from relaunching the Steam install; Steam looks for it in the working folder
    (EXE.parent / "steam_appid.txt").write_text("427520")
    subprocess.Popen([str(EXE), "-c", str(cfg), "--mod-directory", str(GAME / "mods"),
                      "--mp-connect", f"127.0.0.1:{GAME_PORT}"], cwd=EXE.parent)


def save_as():
    """Save as: only when the owner asks or a blueprint is completed."""
    r = Rcon("127.0.0.1", PORT, password())
    try:
        name = save_snapshot(" ".join(sys.argv[2:]), SAVES, lambda n: '"ok":true' in r.call("save_as", n))
    except (OSError, SaveError, ValueError) as why:
        raise SystemExit(f"NOT saved: {why}")
    print("saved", f"{name}.zip")


def complete_milestone():
    """A blueprint is built and works: check it, Save as, record in milestones/ and commit."""
    ap = argparse.ArgumentParser(prog="testworld.py complete-milestone")
    ap.add_argument("name")
    ap.add_argument("--target", action="append", required=True, metavar="ITEM=RATE")
    ap.add_argument("--area", nargs=4, type=float, required=True, metavar=("X1", "Y1", "X2", "Y2"))
    ap.add_argument("--warmup", type=float, default=120, help="game seconds")
    ap.add_argument("--window", type=float, default=60, help="game seconds")
    ap.add_argument("--push", action="store_true", help="also push to " + milestone.BRANCH)
    a = ap.parse_args(sys.argv[2:])
    targets = {k: float(v) for k, v in (t.split("=", 1) for t in a.target)}
    try:
        print(milestone.complete(Rcon("127.0.0.1", PORT, password()), a.name, targets, a.area, repo=REPO.parent,
                                 saves=SAVES, items_json=REPO.parent / "data" / "all-items.json",
                                 warmup_s=a.warmup, window_s=a.window, do_push=a.push))
    except milestone.Refused as why:
        raise SystemExit(f"milestone refused, nothing saved or committed: {why}")


def save_now(r: Rcon = None, world: Path = WORLD_SAVE):
    """Plain Save of the running world (no Save as), confirmed by the file on disk."""
    try:
        r = r or Rcon("127.0.0.1", PORT, password())
    except OSError:
        raise SystemExit("NOT saved: the server is not running")
    try:
        save_world(r, world)
    except (OSError, SaveError) as why:
        raise SystemExit(f"NOT saved: {why}")
    print(time.strftime("%H:%M:%S"), "saved", world.name)


def give_books(r: Rcon = None, player: str = ""):
    """Put the blueprint books from blueprints/ into a player's inventory in the running world.

    Nothing is deleted or built; a book whose label the inventory already has is not added twice.
    """
    r = r or Rcon("127.0.0.1", PORT, password())
    player = player or player_name()
    if not player:
        raise SystemExit("give-books: no player name (config/player-name.txt)")
    if lua(r, f"rcon.print(game.get_player({lua_str(player)}) ~= nil)") != "true":
        raise SystemExit(f"give-books: the world has no player {player!r}")
    for book in sorted((REPO.parent / "blueprints").rglob("*.txt")):
        text = book.read_text(encoding="utf-8").strip()
        if not text.startswith("0"):
            continue
        lua(r, "storage.tmp_book = ''")
        for i in range(0, len(text), 2500):  # RCON packets are small
            lua(r, f"storage.tmp_book = storage.tmp_book .. {lua_str(text[i:i + 2500])}")
        print(book.name, "->", lua(r, f"""
            local inv = game.get_player({lua_str(player)}).get_main_inventory()
            local s = inv.find_empty_stack()
            if not s then rcon.print("no free slot") return end
            s.set_stack{{name = "blueprint-book"}}
            local rc = s.import_stack(storage.tmp_book)
            storage.tmp_book = nil
            if rc == -1 then s.clear() rcon.print("import failed") return end
            local label = s.label
            for i = 1, #inv do
                local o = inv[i]
                if o.valid_for_read and o.is_blueprint_book and o.label == label and (o.item_number or 0) ~= (s.item_number or 0) then
                    s.clear()
                    rcon.print("already there: " .. tostring(label))
                    return
                end
            end
            rcon.print("added: " .. tostring(label))"""))


def stop():
    """Save, confirm the file, then quit. If the save cannot be confirmed the server keeps running."""
    try:
        r = Rcon("127.0.0.1", PORT, password())
    except OSError:
        raise SystemExit("nothing to stop: the server is not running")
    save_now(r)
    r.run("/quit")
    print("stop requested; the server window reports when it has stopped")


if __name__ == "__main__":
    {"smoke": smoke, "serve": serve, "save": save_now, "give-books": give_books, "play": play, "stop": stop, "save-as": save_as,
     "complete-milestone": complete_milestone}[sys.argv[1]]()
