"""Shared helpers for the final assembly setup, smoke test and whole-chain run (v2 server only)."""
import json, os, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
V2 = os.path.abspath(os.path.join(HERE, "..", ".."))
# the checkout the v2 server is served from (RCON password file and agent package live there)
ROOT = os.environ.get("TESI_ROOT", r"C:\projects\modded-bobs-automation-test")
sys.path.insert(0, os.path.join(ROOT, "agent"))
from mcp_server.rcon import Rcon  # noqa: E402

RCON_PORT = 27016  # v2 server; 27015 belongs to the old world, which stays stopped


def connect():
    r = Rcon("127.0.0.1", RCON_PORT, open(os.path.join(ROOT, ".rcon-password")).read().strip())
    r.sock.settimeout(900)
    r.run("/sc local x=1")
    return r


def lua(r, code):
    out = r.run("/sc " + code).strip()
    if out.startswith("Cannot execute command") or "Error when running" in out:
        raise RuntimeError(out[:2000])
    return out


def luaj(r, code):
    return json.loads(lua(r, code))


def blueprint():
    j = json.load(open(os.path.join(V2, "assembly", "final.json")))
    return j.get("blueprint", j)


def dump(name, obj):
    with open(os.path.join(HERE, name), "w") as f:
        json.dump(obj, f, indent=1)


def step_ticks(r, n):
    """Advance the paused game by exactly n ticks and wait until they have run; returns ticks run."""
    start = int(lua(r, "game.tick_paused=true rcon.print(game.tick) game.ticks_to_run=%d" % n))
    while True:
        left, tick = lua(r, "rcon.print(game.ticks_to_run..' '..game.tick)").split()
        if int(left) == 0:
            return int(tick) - start
        time.sleep(0.02)
