"""Step 2: import final.txt at blueprint = world coordinates, revive the ghosts, record the origin (blueprint SHA-256, git commit, mods) in the world."""
import common
from common import *
from placing import place

r = connect()
E = blueprint()["entities"]
rec = place(r, BLUEPRINT, E, common)
rec["tick_end"] = int(lua(r, "rcon.print(game.tick)"))
rec["after"] = luaj(r, COUNT)
dump("import.json", rec)
print("total after:", sum(rec["after"]["nauvis"].values()), "of", len(E))
