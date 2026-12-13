"""Read-only per-lane probe of the electronic components path (the shortest recipe's cause). Steps 4 ticks at a time,
changes no entity, restores the pause state. Based on final2/diag2/probe.py."""
import collections, json, os, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from common import connect, lua, luaj, step_ticks, V2

SECONDS = 120
ITEM = "bob-electronic-components"
R = json.load(open(os.path.join(V2, "assembly", "final_routes.json")))
ends = json.load(open(os.path.join(HERE, "..", "ends.json")))
probes = []
for e in ends:
    if e["dst"] == "dist:" + ITEM:
        grp = [("maker_out", "start"), ("dist_in", "end")]
    elif e["src"] == "dist:" + ITEM:
        grp = [("dist_out_at_dist", "start"), ("dist_out_at_consumer", "end")]
    else:
        continue
    for g, end in grp:
        tiles = [[t[0] + 0.5, t[1] + 0.5] for t in R["belts"][str(e["net"])]]
        if end == "end":
            tiles.reverse()
        probes.append({"group": g, "net": e["net"], "src": e["src"], "src_port": e["src_port"], "dst": e["dst"],
                       "dst_port": e["dst_port"], "need": e["rate"], "tiles": tiles[:60]})

r = connect()
paused_before = lua(r, "rcon.print(tostring(game.tick_paused))") == "true"
lstr = lambda s: "helpers.json_to_table([==[%s]==])" % json.dumps(s, separators=(",", ":"))
lua(r, "storage.dg={probes={},machines={},n=0}")
for i in range(0, len(probes), 10):
    lua(r, """local s=game.surfaces.nauvis for _,p in pairs(%s) do local b={seen={{},{}},rate={0,0},occ={0,0},samples=0}
for _,t in ipairs(p.tiles) do local e=s.find_entities_filtered{position=t,type='transport-belt'}[1]
if e and e.belt_shape=='straight' then b.tile=e b.at=t break end end storage.dg.probes[#storage.dg.probes+1]=b end""" % lstr(probes[i:i + 10]))
lua(r, """local s=game.surfaces.nauvis local want={['cp-advanced-circuit-board']=true,['cp-processing-board']=true,['bob-electronic-components']=true}
for _,m in pairs(s.find_entities_filtered{type='assembling-machine'}) do local rc=m.get_recipe()
if rc and want[rc.name] then local rec={e=m,recipe=rc.name,hist={},ins={},outs={},short=0}
for _,i in pairs(s.find_entities_filtered{type='inserter',area={{m.position.x-5,m.position.y-5},{m.position.x+5,m.position.y+5}}}) do
if i.drop_target==m then rec.ins[#rec.ins+1]={e=i,hist={},items={}} elseif i.pickup_target==m then rec.outs[#rec.outs+1]={e=i,hist={}} end end
storage.dg.machines[#storage.dg.machines+1]=rec end end""")
SAMPLE = """local g=storage.dg g.n=g.n+1 local slow=(g.n%15==1) local first=(g.n==1)
for _,b in ipairs(g.probes) do if b.tile then for l=1,2 do local now={}
for _,d in pairs(b.tile.get_transport_line(l).get_detailed_contents()) do now[d.unique_id]=true
if not first and not b.seen[l][d.unique_id] then b.rate[l]=b.rate[l]+d.stack.count end if slow then b.occ[l]=b.occ[l]+d.stack.count end end b.seen[l]=now end
if slow then b.samples=b.samples+1 end end end
if slow then for _,m in ipairs(g.machines) do local k=tostring(m.e.status) m.hist[k]=(m.hist[k] or 0)+1
local short=m.e.status==defines.entity_status.item_ingredient_shortage
for _,list in ipairs({m.ins,m.outs}) do for _,i in ipairs(list) do local kk=tostring(i.e.status) i.hist[kk]=(i.hist[kk] or 0)+1 end end
if short then for _,i in ipairs(m.ins) do local t=i.e.pickup_target if t and t.valid and t.type:find('belt') then i.n=(i.n or 0)+1
for l=1,2 do for _,d in pairs(t.get_transport_line(l).get_detailed_contents()) do local key=l..':'..d.stack.name
i.items[key]=(i.items[key] or 0)+d.stack.count end end end end end end end"""
t0 = int(lua(r, "game.tick_paused=true game.speed=1000 rcon.print(game.tick)"))
try:
    for k in range(SECONDS * 15 + 1):
        lua(r, SAMPLE)
        step_ticks(r, 4)
    ticks = int(lua(r, "rcon.print(game.tick)")) - t0
    names = luaj(r, "local t={} for k,v in pairs(defines.entity_status) do t[tostring(v)]=k end rcon.print(helpers.table_to_json(t))")
    got = []
    for i in range(1, len(probes) + 1, 20):
        got += luaj(r, """local o={} for j=%d,math.min(%d,#storage.dg.probes) do local b=storage.dg.probes[j]
o[#o+1]={found=b.tile~=nil,at=b.at,rate=b.rate,occ=b.occ,samples=b.samples} end rcon.print(helpers.table_to_json(o))""" % (i, i + 19))
    n = int(lua(r, "rcon.print(#storage.dg.machines)"))
    machines = []
    for i in range(1, n + 1, 15):
        machines += luaj(r, """local o={} for j=%d,math.min(%d,#storage.dg.machines) do local m=storage.dg.machines[j]
local function f(l) local t={} for _,i in ipairs(l) do t[#t+1]={x=i.e.position.x,y=i.e.position.y,name=i.e.name,hist=i.hist,short_n=i.n,items=i.items} end return t end
o[#o+1]={x=m.e.position.x,y=m.e.position.y,recipe=m.recipe,hist=m.hist,ins=f(m.ins),outs=f(m.outs)} end rcon.print(helpers.table_to_json(o))""" % (i, i + 14))
finally:
    lua(r, "storage.dg=nil game.speed=1 game.tick_paused=%s" % ("true" if paused_before else "false"))
secs = SECONDS
for p, g in zip(probes, got):
    p.pop("tiles")
    p.update(found=g["found"], at=g.get("at"))
    if g["found"]:
        p["rate_per_lane"] = [round(v / secs, 2) for v in g["rate"]]
        p["items_per_tile_lane"] = [round(v / g["samples"], 2) for v in g["occ"]]
for m in machines:
    m["hist"] = {names[k]: v for k, v in m["hist"].items()}
    for i in (m["ins"] or []) if isinstance(m["ins"], list) else []:
        i["hist"] = {names[k]: v for k, v in i["hist"].items()}
    for i in (m["outs"] or []) if isinstance(m["outs"], list) else []:
        i["hist"] = {names[k]: v for k, v in i["hist"].items()}
json.dump({"ticks": ticks, "probes": probes, "machines": machines}, open(os.path.join(HERE, "diag.json"), "w"), indent=1)
for p in sorted(probes, key=lambda p: (p["group"], p["net"])):
    print(p["group"], p["net"], p["src"].split("@")[0][-18:], p["src_port"], "->", p["dst"].split("@")[0][-18:], p["dst_port"], "need", p["need"], "lanes/s", p.get("rate_per_lane"), "occ", p.get("items_per_tile_lane"))
by = collections.defaultdict(list)
for m in machines:
    by[m["recipe"]].append(m)
for rec, ms in by.items():
    mh = collections.Counter()
    for m in ms:
        mh.update(m["hist"])
    ih, oh = collections.defaultdict(collections.Counter), collections.defaultdict(collections.Counter)
    for m in ms:
        for i in m["ins"] if isinstance(m["ins"], list) else []:
            ih[i["name"]].update(i["hist"])
        for i in m["outs"] if isinstance(m["outs"], list) else []:
            oh[i["name"]].update(i["hist"])
    pct = lambda c: {k: round(100 * v / sum(c.values()), 1) for k, v in c.most_common()}
    print(rec, len(ms), "machines", pct(mh))
    for k, c in ih.items():
        print("   in ", k, pct(c))
    for k, c in oh.items():
        print("   out", k, pct(c))
