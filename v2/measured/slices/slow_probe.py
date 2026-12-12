"""Step 6: for every machine below full rate: its inserters (which side, what lane) and, while short, which ingredient."""
import collections, time
from common import *
r = conn()
R = json.load(open(os.path.join(HERE, "results.json")))
off = json.load(open(os.path.join(HERE, "offsets.json")))
M = R["machines_below_100"]
setup = ["storage.tesi_slow={}", "local s=game.surfaces.nauvis local o={}"]
for i, m in enumerate(M):
    x, y = m["bp_x"] + off[m["slice"]][0], m["bp_y"] + off[m["slice"]][1]
    setup.append('''do local e=s.find_entities_filtered{type={"assembling-machine","furnace"},position={%f,%f},radius=0.3}[1] storage.tesi_slow[%d]=e
local b=e.selection_box local function inside(p) return p.x>b.left_top.x and p.x<b.right_bottom.x and p.y>b.left_top.y and p.y<b.right_bottom.y end
local ins={} for _,k in pairs(s.find_entities_filtered{type="inserter",position=e.position,radius=6}) do
 local into,outof=inside(k.drop_position),inside(k.pickup_position)
 if into or outof then local other=into and k.pickup_position or k.drop_position
  local c={} for _,bl in pairs(s.find_entities_filtered{type="transport-belt",position=other,radius=0.1}) do
   for l=1,2 do for _,it in pairs(bl.get_transport_line(l).get_contents()) do c[#c+1]=l..":"..it.name end end end
  ins[#ins+1]={role=into and "in" or "out",n=k.name,x=k.position.x-e.position.x,y=k.position.y-e.position.y,bx=other.x-e.position.x,by=other.y-e.position.y,lanes=c} end end
local ing={} for _,g in pairs(e.get_recipe().ingredients) do ing[g.name]=g.amount end
o[%d]={ins=ins,ing=ing} end''' % (x, y, i + 1, i + 1))
setup.append("rcon.print(helpers.table_to_json(o))")
info = json.loads(lua(r, "\n".join(setup)))
short = [collections.Counter() for _ in M]
for _ in range(400):
    rows = json.loads(lua(r, '''local o={} for i,e in ipairs(storage.tesi_slow) do local st=e.status local m=""
if st==defines.entity_status.item_ingredient_shortage then for _,g in pairs(e.get_recipe().ingredients) do if g.type=="item" and e.get_item_count(g.name)<g.amount then m=m..g.name.." " end end end
o[i]=m end rcon.print(helpers.table_to_json(o))'''))
    for i, v in enumerate(rows):
        if v:
            short[i][v.strip()] += 1
    time.sleep(0.02)
for i, m in enumerate(M):
    m["inserters"] = info[i]["ins"]
    m["short_of"] = dict(short[i])
json.dump(R, open(os.path.join(HERE, "results.json"), "w"), indent=1)
seen = set()
for m in M:
    k = (m["slice"], m["recipe"], m["bp_y"])
    if k in seen:
        continue
    seen.add(k)
    print(m["slice"], m["recipe"], (m["bp_x"], m["bp_y"]), m["percent"], "short", m["short_of"])
    for k_ in m["inserters"]:
        print("     ", k_)
