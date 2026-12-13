"""Delivered rate on every distributor output belt at steady state: count the distinct items that pass the belt tile
in front of the consumer (sampled every few game ticks), against demand and against the splitter simulation."""
import collections
from common import *

SECONDS = 120
r = connect()
H = json.load(open(os.path.join(V2, "handover", "handover.json")))
ends = [e for e in json.load(open(os.path.join(HERE, "ends.json"))) if e["src"].startswith("dist:")]
lua(r, "storage.tr={}")
for i in range(0, len(ends), 60):
    pos = ",".join("{%d,%d}" % (e["x"], e["y"]) for e in ends[i:i + 60])
    lua(r, """local s=game.surfaces.nauvis for _,p in ipairs({%s}) do
local b=s.find_entities_filtered{position={p[1]+0.5,p[2]+0.5},type={"transport-belt","underground-belt","splitter"}}[1]
storage.tr[#storage.tr+1]={b=b,seen={},n=0} end""" % pos)
info = luaj(r, """local len,speed=1e9,0 local types={} for _,t in ipairs(storage.tr) do local b=t.b types[b.type]=(types[b.type] or 0)+1
for i=1,2 do len=math.min(len,b.get_transport_line(i).line_length) end speed=math.max(speed,b.prototype.belt_speed) end
rcon.print(helpers.table_to_json({min_length=len,speed=speed,types=types}))""")
step = max(1, int(info["min_length"] / info["speed"] * 0.8))
print("ends", len(ends), info, "sample every", step, "ticks", flush=True)
# first call only remembers what is already on the tile; later calls count new item ids
SAMPLE = """for _,t in ipairs(storage.tr) do local now={} for i=1,2 do for _,d in ipairs(t.b.get_transport_line(i).get_detailed_contents()) do
now[d.unique_id]=true if %s and not t.seen[d.unique_id] then t.n=t.n+d.stack.count end end end t.seen=now end rcon.print(game.tick)"""
lua(r, "game.tick_paused=true game.speed=1000")
first = int(lua(r, SAMPLE % "false"))
for _ in range(SECONDS * 60 // step):
    step_ticks(r, step)
    last = int(lua(r, SAMPLE % "true"))
counts = luaj(r, "local o={} for _,t in ipairs(storage.tr) do o[#o+1]=t.n end rcon.print(helpers.table_to_json(o))")
lua(r, "storage.tr=nil game.speed=1 game.tick_paused=false")
secs = (last - first) / 60
out = []
for e, n in zip(ends, counts):
    item, i = e["src"][5:], int(e["src_port"][1:])
    demand = H["intermediate"][item]["consumers"][i]["rate"]
    out.append(dict(item=item, output=i, consumer=e["dst"], port=e["port"] if "port" in e else e["dst_port"], x=e["x"], y=e["y"],
                    demand=round(demand, 3), sim_delivered=H["distributors"][item]["sim"]["delivered"][i],
                    measured=round(n / secs, 3), ratio=round(n / secs / demand, 4)))
dump("rates.json", {"seconds": secs, "sample_ticks": step, "tile": info, "outputs": out})
by = collections.defaultdict(list)
for o in out:
    by[o["item"]].append(o)
low = sorted((o for o in out if o["ratio"] < 0.98), key=lambda o: o["ratio"])
L = ["# Distributor output rates, %.0f game seconds after the 2 hour run" % secs, "",
     "Items passing the belt tile in front of each consumer, counted every %d ticks. %d outputs; %d below 98%% of demand." % (step, len(out), len(low)),
     "", "## Per distributor", "", "| distributor | outputs | demand /s | measured /s | measured/demand | lowest output | outputs below 98% |", "|---|---|---|---|---|---|---|"]
for item, v in sorted(by.items(), key=lambda kv: sum(o["measured"] for o in kv[1]) / sum(o["demand"] for o in kv[1])):
    d, m = sum(o["demand"] for o in v), sum(o["measured"] for o in v)
    L.append("| %s | %d | %.2f | %.2f | %.3f | %.3f | %d |" % (item, len(v), d, m, m / d, min(o["ratio"] for o in v), sum(o["ratio"] < 0.98 for o in v)))
L += ["", "## Outputs below 98% of demand", "", "| distributor | output | consumer | port | demand /s | measured /s | ratio |", "|---|---|---|---|---|---|---|"]
L += ["| %s | %d | %s | %s | %.3f | %.3f | %.3f |" % (o["item"], o["output"], o["consumer"], o["port"], o["demand"], o["measured"], o["ratio"]) for o in low]
open(os.path.join(HERE, "rates.md"), "w").write("\n".join(L) + "\n")
print("secs", secs, "below 98%:", len(low), "total ratio", round(sum(o["measured"] for o in out) / sum(o["demand"] for o in out), 4))
for o in low[:15]:
    print(o["item"], o["output"], o["consumer"], o["demand"], o["measured"])
