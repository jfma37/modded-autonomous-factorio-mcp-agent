"""Let the imported, not yet started build stand for SECONDS game seconds: the documented variation of the start state in the repeated runs.
Run it after fidelity.py and before the plant start (smoke.py, for stage 2 bootstrap.py). Usage: delay.py SECONDS"""
from common import *

seconds = int(sys.argv[1])
r = connect()
before = int(lua(r, "game.speed=1000 rcon.print(game.tick)"))
ticks = step_ticks(r, seconds * 60) if seconds else 0
lua(r, "game.speed=1")
dump("delay.json", {"seconds": seconds, "ticks": ticks, "tick_before": before, "tick_after": int(lua(r, "rcon.print(game.tick)"))})
print("start delayed by", seconds, "game seconds")
