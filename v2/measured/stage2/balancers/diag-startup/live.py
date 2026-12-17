"""Live probe of the stage 2 start (read only apart from the crude top-up the runs use): minutes 0-25, a sample every 30 game seconds.
Per sample: items per lane on the end tiles of every belt net into or out of a stage 2 distributor, lane items on the first 12 splitters
of the key distributors, fill of all belts inside each distributor, six fluid fills, status counts of their producers, power."""
import sys, os, json, collections, time
G = "C:/projects/modded-bobs-automation-test/.claude/worktrees/balancers-run2-a55cdaa/v2/stage2"
sys.path.insert(0, os.path.join(G, "game"))
os.environ.setdefault("TESI_ROOT", "C:/projects/modded-bobs-automation-test")
os.environ.setdefault("S2_OUT", os.path.dirname(os.path.abspath(__file__)))
from sampler import *  # Meter, connect, lua, luaj, step_ticks, dump

HERE = os.path.dirname(os.path.abspath(__file__))
routes = json.load(open(os.path.join(G, "final_s2_routes.json")))
place = json.load(open(os.path.join(G, "final_s2_report.json")))["place"]
rects = {k: v[:4] for k, v in place.items() if k.startswith("dist2:")}
KEY = ["dist2:carbon", "dist2:bob-limestone", "dist2:iron-plate", "dist2:bob-silicon-plate", "dist2:bob-titanium-plate"]
M = 3


def near(t, rect):
    x, y, w, h = rect
    return x - M <= t[0] <= x + w + M and y - M <= t[1] <= y + h + M


tracked = []  # one entry per belt end tile to watch
for nid, path in routes["belts"].items():
    first, last = path[0], path[-1]
    for k, rect in rects.items():
        if near(first, rect):
            tracked += [{"net": nid, "dist": k, "role": "out_start", "x": first[0], "y": first[1]}, {"net": nid, "dist": k, "role": "out_end", "x": last[0], "y": last[1]}]
        if near(last, rect):
            tracked += [{"net": nid, "dist": k, "role": "in_start", "x": first[0], "y": first[1]}, {"net": nid, "dist": k, "role": "in_end", "x": last[0], "y": last[1]}]
print(len(tracked), "tracked end tiles over", len({t["net"] for t in tracked}), "nets", flush=True)
r = connect()
meter = Meter(r)
lua(r, "storage.lv={t={},sp={},bl={}}")
for i in range(0, len(tracked), 150):
    chunk = tracked[i:i + 150]
    lua(r, """local s=game.surfaces.nauvis for _,p in ipairs({%s}) do
local b=s.find_entities_filtered{position={p[1]+0.5,p[2]+0.5},type={'transport-belt','underground-belt','splitter'}}[1]
storage.lv.t[#storage.lv.t+1]=b or false end""" % ",".join("{%d,%d}" % (t["x"], t["y"]) for t in chunk))
found = int(lua(r, "local n=0 for _,b in ipairs(storage.lv.t) do if b then n=n+1 end end rcon.print(n)"))
print("end tiles found", found, "of", len(tracked), flush=True)
# splitters (first 12 by position) and belts of each distributor
sp_idx = {}
for k, (x, y, w, h) in rects.items():
    sp_idx[k] = int(lua(r, """local s=game.surfaces.nauvis local a=s.find_entities_filtered{type='splitter',area={{%d,%d},{%d,%d}}}
table.sort(a,function(p,q) if p.position.y~=q.position.y then return p.position.y<q.position.y end return p.position.x<q.position.x end)
local n0=#storage.lv.sp+1 for i=1,math.min(%d,#a) do storage.lv.sp[#storage.lv.sp+1]=a[i] end
local b=s.find_entities_filtered{type={'transport-belt','underground-belt'},area={{%d,%d},{%d,%d}}} storage.lv.bl[%r]=b
rcon.print(n0)""" % (x, y, x + w, y + h, 12 if k in KEY else 0, x, y, x + w, y + h, k)))
nsp = int(lua(r, "rcon.print(#storage.lv.sp)"))
print("splitters tracked", nsp, flush=True)
FL = ["bob-hydrogen-chloride", "bob-hydrogen-peroxide", "heavy-oil", "bob-nitric-acid", "bob-ferric-chloride-solution", "sulfuric-acid"]
REC = ["bob-hydrogen-chloride", "bob-hydrogen-peroxide", "advanced-oil-processing", "heavy-oil-cracking", "bob-nitric-acid", "bob-ferric-chloride-solution", "sulfuric-acid",
       "carbon", "bob-limestone", "iron-plate", "bob-silicon-plate", "bob-titanium-plate", "bob-calcium-chloride", "bob-aluminium-plate"]
lua(r, "storage.lv.rec={} for _,e in ipairs(storage.tm) do local rc=e.get_recipe() if rc then storage.lv.rec[#storage.lv.rec+1]={e,rc.name} end end")

# petroleum gas feed tiles: the pipe end of each factory petroleum gas net from the blueprint (new positions)
E_ = blueprint()["entities"]
pg = [[e["position"]["x"], e["position"]["y"]] for e in E_ if e["name"] in ("pipe", "pipe-to-ground", "bob-copper-tungsten-pipe-to-ground") and 396 < e["position"]["y"] < 402 and False]
sample_lua = """local s=game.surfaces.nauvis local lv=storage.lv
local t={} for i,b in ipairs(lv.t) do if b then t[i]={b.get_transport_line(1).get_item_count(),b.get_transport_line(2).get_item_count()} else t[i]=false end end
local sp={} for i,b in ipairs(lv.sp) do local o={} for l=1,8 do o[l]=b.get_transport_line(l).get_item_count() end sp[i]=o end
local bl={} for k,l in pairs(lv.bl) do local a,b2=0,0 for _,e in ipairs(l) do if e.valid then a=a+e.get_transport_line(1).get_item_count() b2=b2+e.get_transport_line(2).get_item_count() end end bl[k]={#l,a,b2} end
local st={} local want={%s} for _,p in ipairs(lv.rec) do local e,n=p[1],p[2] if want[n] then local o=st[n] or {} local k=tostring(e.status) o[k]=(o[k] or 0)+1 st[n]=o end end
rcon.print(helpers.table_to_json({tick=game.tick,t=t,sp=sp,bl=bl,st=st}))""" % ",".join("['%s']=true" % n for n in REC)
names = {int(k): v for k, v in luaj(r, "local t={} for k,v in pairs(defines.entity_status) do t[tostring(v)]=k end rcon.print(helpers.table_to_json(t))").items()}
samples = []
lua(r, "game.tick_paused=true game.speed=1000")
t0 = time.time()
for i in range(51):
    if i:
        topup(r, 300000)
        step_ticks(r, 1800)
    s = luaj(r, sample_lua)
    s["power"] = meter.power()
    fs = meter.fluid_state()
    s["fluid"] = {f: round(fs["levels"][f]["sum"] / fs["levels"][f]["cap"], 3) if f in fs["levels"] else None for f in FL}
    s["fluid_minmax"] = {f: [round(fs["levels"][f]["min"], 3), round(fs["levels"][f]["max"], 3)] for f in FL if f in fs["levels"]}
    s["pg"] = round(fs["levels"]["petroleum-gas"]["sum"] / fs["levels"]["petroleum-gas"]["cap"], 3) if "petroleum-gas" in fs["levels"] else None
    s["st"] = {k: {names.get(int(a), a): n for a, n in v.items()} for k, v in s["st"].items()}
    s["brains"] = int(lua(r, "local n=0 for _,c in pairs(game.surfaces.nauvis.find_entities_filtered{name='void-chest'}) do n=n+c.get_inventory(defines.inventory.chest).get_item_count('bob-robot-brain-4') end rcon.print(n)"))
    samples.append(s)
    print("min %.1f MW %.0f brains %d fluids %s pg %s" % (i / 2, s["power"]["demand"], s["brains"], s["fluid"], s["pg"]), "wall %.0f s" % (time.time() - t0), flush=True)
    if i % 5 == 0:
        json.dump({"tracked": tracked, "sp_idx": sp_idx, "samples": samples}, open(os.path.join(HERE, "live.json"), "w"))
json.dump({"tracked": tracked, "sp_idx": sp_idx, "samples": samples, "rects": rects}, open(os.path.join(HERE, "live.json"), "w"))
lua(r, "game.speed=1 game.tick_paused=true storage.lv=nil")
print("done")
