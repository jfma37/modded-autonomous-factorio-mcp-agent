"""Shared helpers for the stage 2 game test (v2 server only); the factory scripts in v2/assembly/game build on them.
Code, blueprint and item data always come from the checkout these scripts lie in. TESI_ROOT names the checkout that holds the game folder
factorio-test/ and .rcon-password, needed when the scripts run from a git worktree. The password file is read, never copied."""
import json, os, sys, time
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
S2 = os.path.abspath(os.path.join(HERE, ".."))
V2 = os.path.abspath(os.path.join(S2, ".."))
REPO = os.path.abspath(os.path.join(V2, ".."))
ROOT = os.environ.get("TESI_ROOT") or REPO
OUT = os.environ.get("S2_OUT", os.path.join(V2, "measured", "stage2"))  # results; not committed
os.makedirs(OUT, exist_ok=True)
sys.path.insert(0, os.path.join(REPO, "agent"))
from mcp_server.rcon import Rcon  # noqa: E402
from tesi.saves import check_identity, confirmed_save  # noqa: E402
from tesi.blueprint import load as load_blueprint  # noqa: E402

DESIGN = os.environ.get("S2_DESIGN", "final_s2")  # files to import, below v2/stage2; e.g. candidate/final_s2 measures a rebuild before it is published
RCON_PORT = 27016  # v2 server; 27015 belongs to the old world, which stays stopped
WORLD = "factorio-testworld-v2"
SAVES = Path(os.environ.get("TESI_SAVES", os.path.join(ROOT, "factorio-test", "saves")))
AREA = ((-20, -20), (580, 930))  # generated and checked area


def connect():
    r = Rcon("127.0.0.1", RCON_PORT, open(os.path.join(ROOT, ".rcon-password")).read().strip(), timeout=900)
    r.run("/sc local x=1")

    def same_world(client):  # no script touches any other world, also after a reconnect
        check_identity(lua(client, 'rcon.print(storage.tesi_identity or "")'), SAVES, WORLD)

    same_world(r)
    r.on_reconnect = same_world
    return r


def lua(r, code):
    out = r.run("/sc " + code).strip()
    if out.startswith("Cannot execute command") or "Error when running" in out:
        raise RuntimeError(out[:2000])
    return out


def luaj(r, code):
    return json.loads(lua(r, code))


def backup_world(r, timeout=300, tag="before-stage2"):
    """Save the running world under a new name and wait until the file is complete and readable. Returns its path."""
    name = f"{WORLD}-{tag}-{time.strftime('%Y%m%d-%H%M%S')}"
    path = SAVES / f"{name}.zip"
    if path.exists():
        raise RuntimeError(f"backup {path} already exists")
    confirmed_save(lambda: lua(r, 'game.server_save("%s")' % name), path, timeout)
    return path


def load(name):
    return json.load(open(os.path.join(S2, name)))


def blueprint():
    j = load_blueprint(os.path.join(S2, DESIGN + ".json"))  # decoded from the committed .txt
    return j.get("blueprint", j)


def dump(name, obj):
    with open(os.path.join(OUT, name), "w") as f:
        json.dump(obj, f, indent=1)


STALL_S = 120  # seconds without one game tick before the server counts as stalled


def step_ticks(r, n, stall_s=STALL_S):
    """Advance the paused game by exactly n ticks and wait until they have run; returns ticks run. Raises if no tick passes for stall_s seconds."""
    start = int(lua(r, "game.tick_paused=true rcon.print(game.tick) game.ticks_to_run=%d" % n))
    last, since = None, time.monotonic()
    while True:
        left, tick = lua(r, "rcon.print(game.ticks_to_run..' '..game.tick)").split()
        if int(left) == 0:
            return int(tick) - start
        if tick != last:
            last, since = tick, time.monotonic()
        elif time.monotonic() - since > stall_s:
            raise RuntimeError(f"the server stalled: no game tick for {stall_s} s, {left} of {n} ticks left")
        time.sleep(0.02)


COUNT = """local t={} for _,s in pairs(game.surfaces) do local c={} for _,e in pairs(s.find_entities()) do c[e.name]=(c[e.name] or 0)+1 end t[s.name]=c end
rcon.print(helpers.table_to_json(t))"""
