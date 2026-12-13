"""Read-only per-lane probe of the electronics paths on the running v2 build.
Steps the game 4 ticks at a time, changes no entity; leaves the game unpaused as it found it.
Reads the layout and helpers from the v2-rerun-3934f23 worktree (RERUN), writes only next to itself."""
import json, os, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
RERUN = os.environ.get("TESI_RERUN", r"C:\projects\modded-bobs-automation-test\.claude\worktrees\v2-rerun-3934f23\v2")
sys.path.insert(0, os.path.join(RERUN, "measured", "final2"))
from common import connect, lua, luaj, step_ticks

SECONDS = int(sys.argv[1]) if len(sys.argv) > 1 else 120
R = json.load(open(os.path.join(RERUN, "assembly", "final_routes.json")))
ends = json.load(open(os.path.join(RERUN, "measured", "final2", "ends.json")))
I, P = "bob-integrated-electronics", "bob-processing-electronics"

probes = []  # one per net end; path tiles ordered from the measured end


def add(group, e, end):
    tiles = [[t[0] + 0.5, t[1] + 0.5] for t in R["belts"][str(e["net"])]]
    if end == "end":
        tiles.reverse()
    probes.append({"key": "%s|%d" % (group, e["net"]), "group": group, "net": e["net"], "src": e["src"], "src_port": e["src_port"],
                   "dst": e["dst"], "dst_port": e["dst_port"], "items": e["items"], "need": e["rate"], "tiles": tiles[:60]})


for e in ends:
    s, d = e["src"], e["dst"]
    if d in ("dist:" + I, "dist:" + P):
        short = "int" if d.endswith(I) else "proc"
        add(short + "_maker_out", e, "start")
        add(short + "_dist_in", e, "end")
    elif s in ("dist:" + I, "dist:" + P):
        add(("int" if s.endswith(I) else "proc") + "_dist_out", e, "end")
    elif d.startswith(("pack4@", "pack7@", "pack10@")):
        add("pack_other_in", e, "end")
    elif s.startswith(("pack4@", "pack7@", "pack10@")):
        add("packed_out", e, "end")
    elif d == "5:integrated_electronics":
        add("maker_in", e, "end")

packers = {k: v for k, v in R["place"].items() if k.startswith(("pack4@", "pack7@", "pack10@"))}
r = connect()
paused_before = lua(r, "rcon.print(tostring(game.tick_paused))") == "true"


ONLY = os.environ.get("TESI_ONLY")
if ONLY:
    probes = [p for p in probes if str(p["net"]) in ONLY.split(",")]
    for p in probes:
        x, y = p["tiles"][0]
        p["tiles"] = [[x, y + k] for k in range(1, 9)] + p["tiles"]


def lstr(s):
    return "helpers.json_to_table([==[%s]==])" % json.dumps(s, separators=(",", ":"))


lua(r, "storage.dg={probes={},inserters={},machines={},n=0}")
for i in range(0, len(probes), 10):
    lua(r, """local s=game.surfaces.nauvis for _,p in pairs(%s) do local b={key=p.key,dens={},seen={{},{}},rate={0,0},occ={0,0},names={{},{}},samples=0}
for _,t in ipairs(p.tiles) do local e=s.find_entities_filtered{position=t,type='transport-belt'}[1]
if e then if not b.tile and e.belt_shape=='straight' then b.tile=e b.at=t end if #b.dens<10 then b.dens[#b.dens+1]=e end end end
storage.dg.probes[#storage.dg.probes+1]=b end""" % lstr(probes[i:i + 10]))

# packer inserters; side P or Q by which side of the packed (middle) belt the inserter sits on
for name, (x, y) in packers.items():
    h = 4 if name.startswith("pack4@") else 3
    lua(r, """local s=game.surfaces.nauvis for _,e in pairs(s.find_entities_filtered{type='inserter',area={{%d,%d},{%d,%d}}}) do
storage.dg.inserters[#storage.dg.inserters+1]={e=e,packer='%s',side=(e.position.x<%f and 'P' or 'Q'),hist={}} end""" % (x, y, x + 5, y + h, name, x + 2.5))

lua(r, """local s=game.surfaces.nauvis
local want={['cp-processing-board']=true,['cp-advanced-processing-board']=true,['bob-integrated-electronics']=true,['bob-processing-electronics']=true}
for _,m in pairs(s.find_entities_filtered{type='assembling-machine'}) do local rc=m.get_recipe()
if rc and want[rc.name] then local rec={e=m,recipe=rc.name,hist={},ins={},outs={},short={}}
for _,i in pairs(s.find_entities_filtered{type='inserter',area={{m.position.x-6,m.position.y-6},{m.position.x+6,m.position.y+6}}}) do
if i.drop_target==m then rec.ins[#rec.ins+1]={e=i,hist={}} elseif i.pickup_target==m then rec.outs[#rec.outs+1]={e=i,hist={}} end end
storage.dg.machines[#storage.dg.machines+1]=rec end end""")

# every 4 ticks: items passing the rate tile (new item ids) and packer inserter status
# every 60 ticks: lane occupancy of the last tiles and machine / machine inserter status
SAMPLE = """local g=storage.dg g.n=g.n+1 local slow=(g.n%15==1) local first=(g.n==1)
for _,b in ipairs(g.probes) do if b.tile then for l=1,2 do
local now={} for _,d in pairs(b.tile.get_transport_line(l).get_detailed_contents()) do now[d.unique_id]=true
if not first and not b.seen[l][d.unique_id] then b.rate[l]=b.rate[l]+d.stack.count end end b.seen[l]=now
if slow then for _,e in ipairs(b.dens) do for _,d in pairs(e.get_transport_line(l).get_detailed_contents()) do
b.occ[l]=b.occ[l]+1 b.names[l][d.stack.name]=(b.names[l][d.stack.name] or 0)+1 end end end end
if slow then b.samples=b.samples+1 end end end
for _,i in ipairs(g.inserters) do local k=tostring(i.e.status) i.hist[k]=(i.hist[k] or 0)+1 end
if slow then for _,m in ipairs(g.machines) do local k=tostring(m.e.status) m.hist[k]=(m.hist[k] or 0)+1
local short=false if m.e.status==defines.entity_status.item_ingredient_shortage then local inv=m.e.get_inventory(defines.inventory.crafter_input)
for _,ing in pairs(m.e.get_recipe().ingredients) do if ing.type=='item' and inv.get_item_count(ing.name)<ing.amount then
m.short[ing.name]=(m.short[ing.name] or 0)+1 short=true end end end
for _,list in ipairs({m.ins,m.outs}) do for _,i in ipairs(list) do local kk=tostring(i.e.status) i.hist[kk]=(i.hist[kk] or 0)+1 end end
if short then for _,i in ipairs(m.ins) do local t=i.e.pickup_target if t and t.type:find('belt') then
i.short_n=(i.short_n or 0)+1 i.lane=i.lane or {{},{}}
for l=1,2 do for _,d in pairs(t.get_transport_line(l).get_detailed_contents()) do
i.lane[l][d.stack.name]=(i.lane[l][d.stack.name] or 0)+d.stack.count end end end end end end end"""

t0 = int(lua(r, "game.tick_paused=true rcon.print(game.tick)"))
try:
    for k in range(SECONDS * 15 + 1):
        lua(r, SAMPLE)
        step_ticks(r, 4)
    ticks = int(lua(r, "rcon.print(game.tick)")) - t0
    raw = {"ticks": ticks, "rate_window_ticks": SECONDS * 60}
    raw["status_names"] = luaj(r, "local t={} for k,v in pairs(defines.entity_status) do t[tostring(v)]=k end rcon.print(helpers.table_to_json(t))")
    got = []
    n = int(lua(r, "rcon.print(#storage.dg.probes)"))
    for i in range(1, n + 1, 20):
        got += luaj(r, """local o={} for j=%d,math.min(%d,#storage.dg.probes) do local b=storage.dg.probes[j]
o[#o+1]={key=b.key,at=b.at,dens_tiles=#b.dens,rate=b.rate,occ=b.occ,names=b.names,samples=b.samples} end rcon.print(helpers.table_to_json(o))""" % (i, i + 19))
    for p, g in zip(probes, got):
        assert p["key"] == g["key"]
        p.pop("tiles")
        p.update(g)
    raw["probes"] = probes
    raw["inserters"] = luaj(r, """local o={} for _,i in ipairs(storage.dg.inserters) do o[#o+1]={packer=i.packer,side=i.side,x=i.e.position.x,y=i.e.position.y,hist=i.hist} end rcon.print(helpers.table_to_json(o))""")
    machines = []
    n = int(lua(r, "rcon.print(#storage.dg.machines)"))
    for i in range(1, n + 1, 20):
        machines += luaj(r, """local o={} for j=%d,math.min(%d,#storage.dg.machines) do local m=storage.dg.machines[j]
local function f(l) local t={} for _,i in ipairs(l) do t[#t+1]={x=i.e.position.x,y=i.e.position.y,name=i.e.name,hist=i.hist,short_n=i.short_n,lane=i.lane} end return t end
o[#o+1]={x=m.e.position.x,y=m.e.position.y,recipe=m.recipe,hist=m.hist,short=m.short,ins=f(m.ins),outs=f(m.outs)} end rcon.print(helpers.table_to_json(o))""" % (i, i + 19))
    raw["machines"] = machines
finally:
    lua(r, "storage.dg=nil game.tick_paused=%s" % ("true" if paused_before else "false"))
json.dump(raw, open(os.path.join(HERE, "diag2_topup.json" if ONLY else "diag2.json"), "w"), indent=1)
print("ticks", ticks, "probes", len(probes), "without tile", sum("at" not in p for p in probes), "machines", len(machines), "inserters", len(raw["inserters"]))
