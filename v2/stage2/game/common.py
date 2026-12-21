"""Shared helpers for the stage 2 game test (v2 server only). Run from the PC checkout; the RCON password file is read, never copied."""
import json, os, sys, time
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
S2 = os.path.abspath(os.path.join(HERE, ".."))
V2 = os.path.abspath(os.path.join(S2, ".."))
ROOT = os.environ.get("TESI_ROOT", os.path.abspath(os.path.join(V2, "..")))
OUT = os.environ.get("S2_OUT", os.path.join(V2, "measured", "stage2"))  # results; not committed
os.makedirs(OUT, exist_ok=True)
sys.path.insert(0, os.path.join(ROOT, "agent"))
from mcp_server.rcon import Rcon  # noqa: E402
from tesi.saves import check_identity, verify_save  # noqa: E402

RCON_PORT = 27016  # v2 server; 27015 belongs to the old world, which stays stopped
WORLD = "factorio-testworld-v2"
SAVES = Path(os.environ.get("TESI_SAVES", os.path.join(ROOT, "factorio-test", "saves")))
AREA = ((-20, -20), (580, 930))  # generated and checked area


def connect():
    r = Rcon("127.0.0.1", RCON_PORT, open(os.path.join(ROOT, ".rcon-password")).read().strip())
    r.sock.settimeout(900)
    r.run("/sc local x=1")
    check_identity(lua(r, 'rcon.print(storage.tesi_identity or "")'), SAVES, WORLD)  # no script touches any other world
    return r


def lua(r, code):
    out = r.run("/sc " + code).strip()
    if out.startswith("Cannot execute command") or "Error when running" in out:
        raise RuntimeError(out[:2000])
    return out


def luaj(r, code):
    return json.loads(lua(r, code))


def backup_world(r, timeout=300):
    """Save the running world under a new name and wait until the file is complete and readable. Returns its path."""
    name = f"{WORLD}-before-stage2-{time.strftime('%Y%m%d-%H%M%S')}"
    path = SAVES / f"{name}.zip"
    if path.exists():
        raise RuntimeError(f"backup {path} already exists")
    lua(r, 'game.server_save("%s")' % name)
    last, end = -1, time.time() + timeout
    while time.time() < end:  # server_save is asynchronous: wait until the file exists and stops growing
        time.sleep(1)
        size = path.stat().st_size if path.exists() else -1
        if size > 0 and size == last:
            break
        last = size
    verify_save(path)
    return path


def load(name):
    return json.load(open(os.path.join(S2, name)))


def blueprint():
    j = load("final_s2.json")
    return j.get("blueprint", j)


def dump(name, obj):
    with open(os.path.join(OUT, name), "w") as f:
        json.dump(obj, f, indent=1)


def step_ticks(r, n):
    """Advance the paused game by exactly n ticks and wait until they have run; returns ticks run."""
    start = int(lua(r, "game.tick_paused=true rcon.print(game.tick) game.ticks_to_run=%d" % n))
    while True:
        left, tick = lua(r, "rcon.print(game.ticks_to_run..' '..game.tick)").split()
        if int(left) == 0:
            return int(tick) - start
        time.sleep(0.02)


COUNT = """local t={} for _,s in pairs(game.surfaces) do local c={} for _,e in pairs(s.find_entities()) do c[e.name]=(c[e.name] or 0)+1 end t[s.name]=c end
rcon.print(helpers.table_to_json(t))"""
