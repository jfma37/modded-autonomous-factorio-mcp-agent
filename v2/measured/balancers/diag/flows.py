"""Read only: items per second through the end tile of every belt into and out of every distributor, against the demand
of the net, and the recipe machine statuses of the chain around the robot brain. Steps 4 ticks at a time, changes no
entity, restores the pause state. Based on final5/diag/probe.py."""
import collections, json, os, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from common import connect, lua, luaj, step_ticks, V2

SECONDS = 60
R = json.load(open(os.path.join(V2, "assembly", "final_routes.json")))
ends = json.load(open(os.path.join(HERE, "..", "ends.json")))
probes = []
for e in ends:
    if e["dst"].startswith("dist:"):
        grp, rev = "dist_in", True      # tile at the distributor end of the net
    elif e["src"].startswith("dist:"):
        grp, rev = "dist_out", False    # tile at the consumer end of the net
    else:
        continue
    tiles = [[t[0] + 0.5, t[1] + 0.5] for t in R["belts"][str(e["net"])]]
    if rev:
        tiles = tiles[::-1]
    else:
        tiles = tiles[::-1]  # consumer end is the last tile: search backwards from it
    probes.append({"group": grp, "net": e["net"], "src": e["src"], "src_port": e["src_port"], "dst": e["dst"],
                   "dst_port": e["dst_port"], "need": e["rate"], "items": e["items"], "tiles": tiles[:60]})

r = connect()
paused_before = lua(r, "rcon.print(tostring(game.tick_paused))") == "true"
lstr = lambda s: "helpers.json_to_table([==[%s]==])" % json.dumps(s, separators=(",", ":"))
lua(r, "storage.dg={probes={},n=0}")
for i in range(0, len(probes), 10):
    lua(r, """local s=game.surfaces.nauvis for _,p in pairs(%s) do local b={seen={{},{}},rate={0,0},occ={0,0},samples=0}
for _,t in ipairs(p.tiles) do local e=s.find_entities_filtered{position=t,type='transport-belt'}[1]
if e and e.belt_shape=='straight' then b.tile=e b.at=t break end end storage.dg.probes[#storage.dg.probes+1]=b end""" % lstr(probes[i:i + 10]))
SAMPLE = """local g=storage.dg g.n=g.n+1 local slow=(g.n%15==1) local first=(g.n==1)
for _,b in ipairs(g.probes) do if b.tile then for l=1,2 do local now={}
for _,d in pairs(b.tile.get_transport_line(l).get_detailed_contents()) do now[d.unique_id]=true
if not first and not b.seen[l][d.unique_id] then b.rate[l]=b.rate[l]+d.stack.count end if slow then b.occ[l]=b.occ[l]+d.stack.count end end b.seen[l]=now end
if slow then b.samples=b.samples+1 end end end"""
t0 = int(lua(r, "game.tick_paused=true game.speed=1000 rcon.print(game.tick)"))
try:
    for k in range(SECONDS * 15 + 1):
        lua(r, SAMPLE)
        step_ticks(r, 4)
    ticks = int(lua(r, "rcon.print(game.tick)")) - t0
    got = []
    for i in range(1, len(probes) + 1, 20):
        got += luaj(r, """local o={} for j=%d,math.min(%d,#storage.dg.probes) do local b=storage.dg.probes[j]
o[#o+1]={found=b.tile~=nil,at=b.at,rate=b.rate,occ=b.occ,samples=b.samples} end rcon.print(helpers.table_to_json(o))""" % (i, i + 19))
finally:
    lua(r, "storage.dg=nil game.speed=1 game.tick_paused=%s" % ("true" if paused_before else "false"))
for p, g in zip(probes, got):
    p.pop("tiles")
    p.update(found=g["found"], at=g.get("at"))
    if g["found"]:
        p["rate_per_lane"] = [round(v / SECONDS, 2) for v in g["rate"]]
        p["delivered"] = round(sum(g["rate"]) / SECONDS, 2)
        p["items_per_tile_lane"] = [round(v / g["samples"], 2) for v in g["occ"]]
json.dump({"ticks": ticks, "seconds": SECONDS, "probes": probes}, open(os.path.join(HERE, "flows.json"), "w"), indent=1)
print(len(probes), "probes,", sum(1 for p in probes if not p["found"]), "without a straight tile")
