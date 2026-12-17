"""Diagnosis only, after run 2 was saved: drain oxygen from the oxygen pipes every 10 game s and watch nitrogen and robot brains."""
from sampler import *
r = connect()
m = Meter(r)
lua(r, "game.speed=1000")
DRAIN = """local s=game.surfaces.nauvis local t=0
for _,e in pairs(s.find_entities_filtered{type={"assembling-machine","furnace","pipe","pipe-to-ground","pump"}}) do for i=1,e.fluids_count do local f=e.get_fluid(i) if f and f.name=="bob-oxygen" then t=t+f.amount e.remove_fluid(i,1e9) end end end rcon.print(math.floor(t))"""
import sampler
real = sampler.step_ticks
drained = [0]
def step(r, n):
    drained[0] += int(lua(r, DRAIN))
    return real(r, n)
sampler.step_ticks = step
out = []
for i in range(1, 16):
    drained[0] = 0
    w = m.window()
    row = {"minute": i, "brains": w["brains"], "nitrogen": w["crafts_s"].get("bob-nitrogen"), "silicon_nitride": w["crafts_s"].get("bob-silicon-nitride"),
           "MW": round(w["power"]["demand"]), "crude_s": w["crude_s"], "oxygen_drained": drained[0]}
    out.append(row)
    print(row, flush=True)
lua(r, "game.speed=1")
dump("probe_oxygen.json", out)
