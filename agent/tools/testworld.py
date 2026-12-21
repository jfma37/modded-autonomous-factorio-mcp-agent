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

The scenario is read from ../factorio-test/client-data/scenarios, the served save is
../factorio-test/saves/factorio-testworld.zip. The RCON password is generated into
../.rcon-password, outside the repo.
"""
import argparse, json, os, secrets, shutil, socket, subprocess, sys, time
from contextlib import contextmanager
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))
from mcp_server.rcon import Rcon          # noqa: E402
from tesi.blueprint import decode, encode  # noqa: E402
from tesi import milestone  # noqa: E402
from tesi.saves import (GAME_PORT, MARKER, RCON_PORT, SUFFIX, WORLD, identity_file, log_snapshot,  # noqa: E402
                        new_identity, snapshot_name)

ROOT = REPO.parent
GAME = ROOT / "factorio-test"
EXE = GAME / "bin" / "x64" / "factorio.exe"
SAVES = GAME / "saves"
WORLD_SAVE = SAVES / f"{WORLD}.zip"
SAVE_EVERY = 600    # wall-clock seconds between plain saves while serving
PORT = RCON_PORT    # RCON (TCP): 27015, v2 27016 (tesi.saves)
# GAME_PORT (UDP, what the client connects to): 34197, v2 34198 (tesi.saves)


def password() -> str:
    f = ROOT / ".rcon-password"
    if not f.exists():
        f.write_text(secrets.token_urlsafe(24))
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
        yield r
        if p.poll() is None:
            try:
                r.run("/quit")
            except OSError:
                pass  # already quitting (stop command or Ctrl+C)
            p.wait(timeout=120)
    finally:
        if p.poll() is None:
            p.kill()
            p.wait()
        log.close()


def lua(r: Rcon, code: str) -> str:
    return r.run("/sc " + " ".join(code.split())).strip()


def save_game(r: Rcon, path: Path):
    """server_save is asynchronous: wait until the file is written and stops growing."""
    started, last = time.time(), -1
    r.run(f'/sc game.server_save("{path.stem}")')
    for _ in range(180):
        time.sleep(1)
        done = path.exists() and path.stat().st_mtime >= started - 2
        size = path.stat().st_size if done else -1
        if size > 0 and size == last:
            return
        last = size
    raise RuntimeError(f"{path} was not saved")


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
    local p = game.get_player("NAME")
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
        for name in milestone.missing_entries(SAVES, ROOT):
            print("warning: save", name, "has no entry in milestones/TIMELINE.md", flush=True)
        done = set()
        saved = time.monotonic()
        try:
            while True:
                if time.monotonic() - saved >= SAVE_EVERY:
                    r.run("/server-save")  # plain Save: overwrites the world, no new file
                    saved = time.monotonic()
                    print(time.strftime("%H:%M:%S"), "saved", WORLD_SAVE.name, flush=True)
                names = lua(r, "for _, p in pairs(game.connected_players) do rcon.print(p.name) end").split()
                for name in set(names) - done:
                    lua(r, SETUP_PLAYER.replace("NAME", name))
                    print("set up", name, flush=True)
                done = set(names)
                time.sleep(2)
        except (KeyboardInterrupt, OSError):
            pass
        finally:
            (SAVES / MARKER).unlink(missing_ok=True)
            identity_file(SAVES).unlink(missing_ok=True)
    print("server stopped, work saved in", WORLD_SAVE)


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
    name = snapshot_name(" ".join(sys.argv[2:]), SAVES)
    reply = Rcon("127.0.0.1", PORT, password()).call("save_as", name).strip()
    if '"ok":true' in reply:
        log_snapshot(SAVES, name)
    print(reply)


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
        print(milestone.complete(Rcon("127.0.0.1", PORT, password()), a.name, targets, a.area, repo=ROOT,
                                 saves=SAVES, items_json=ROOT / "data" / "all-items.json",
                                 warmup_s=a.warmup, window_s=a.window, do_push=a.push))
    except milestone.Refused as why:
        raise SystemExit(f"milestone refused, nothing saved or committed: {why}")


def save_now(r: Rcon = None, world: Path = WORLD_SAVE):
    """Plain Save of the running world (no Save as), confirmed by the file on disk."""
    try:
        r = r or Rcon("127.0.0.1", PORT, password())
    except OSError:
        raise SystemExit("NOT saved: the server is not running")
    before = world.stat().st_mtime
    r.run("/server-save")
    last = -1
    for _ in range(180):
        time.sleep(1)
        size = world.stat().st_size if world.exists() and world.stat().st_mtime > before else -1
        if size > 0 and size == last:
            print(time.strftime("%H:%M:%S"), "saved", world.name)
            return
        last = size
    raise SystemExit(f"NOT confirmed: {world.name} did not change")


def give_books(r: Rcon = None, player: str = ""):
    """Put the blueprint books from blueprints/ into a player's inventory in the running world.

    Nothing is deleted or built; a book whose label the inventory already has is not added twice.
    """
    r = r or Rcon("127.0.0.1", PORT, password())
    player = player or player_name()
    if not player:
        raise SystemExit("give-books: no player name (config/player-name.txt)")
    if lua(r, f'rcon.print(game.get_player("{player}") ~= nil)') != "true":
        raise SystemExit(f"give-books: the world has no player {player!r}")
    for book in sorted((ROOT / "blueprints").rglob("*.txt")):
        text = book.read_text(encoding="utf-8").strip()
        if not text.startswith("0"):
            continue
        lua(r, "storage.tmp_book = ''")
        for i in range(0, len(text), 2500):  # RCON packets are small
            lua(r, f"storage.tmp_book = storage.tmp_book .. '{text[i:i + 2500]}'")
        print(book.name, "->", lua(r, f"""
            local inv = game.get_player("{player}").get_main_inventory()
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
    Rcon("127.0.0.1", PORT, password()).run("/quit")
    print("stop requested")


if __name__ == "__main__":
    {"smoke": smoke, "serve": serve, "save": save_now, "give-books": give_books, "play": play, "stop": stop, "save-as": save_as,
     "complete-milestone": complete_milestone}[sys.argv[1]]()
