"""Join the nine harness networks to the plant with a chain of substations (script wires, reach checked)."""
from common import *

r = conn()


def stats():
    return json.loads(lua(r, '''local s=game.surfaces.nauvis
local sub=s.find_entities_filtered{name="bob-substation-4",position={93,-7},radius=0.5}[1]
local st=sub.electric_network_statistics local P=defines.flow_precision_index
local c,tot={},0 for n,_ in pairs(st.output_counts) do local v=st.get_flow_count{name=n,category="output",precision_index=P.five_seconds,count=false}*60/1e6 c[n]=v tot=tot+v end
rcon.print(helpers.table_to_json({consumers=c,total=tot}))'''))


base = stats()
print("baseline (plant + slice 3 harness):", base)
targets = [list(HARNESS[k][1]) for k in HARNESS]
code = '''local s=game.surfaces.nauvis
local targets=%s
local conn={s.find_entities_filtered{name="bob-substation-4",position={93,23},radius=12}[1]}
local placed,fail=0,{}
local function wire(a,b) return a.get_wire_connector(defines.wire_connector_id.pole_copper,true).connect_to(b.get_wire_connector(defines.wire_connector_id.pole_copper,true),true) end
for _,t in ipairs(targets) do
  local tx,ty=t[1]-6,t[2]+3
  local best,bd for _,p in ipairs(conn) do local d=(p.position.x-tx)^2+(p.position.y-ty)^2 if not bd or d<bd then best,bd=p,d end end
  local n=math.ceil(math.sqrt(bd)/30)
  local prev=best
  for i=1,n do
    local x=best.position.x+(tx-best.position.x)*i/n local y=best.position.y+(ty-best.position.y)*i/n
    local e=s.create_entity{name="bob-substation-4",position={math.floor(x+0.5),math.floor(y+0.5)},force=game.forces.player,raise_built=true}
    placed=placed+1 conn[#conn+1]=e
    if not wire(prev,e) and prev.electric_network_id~=e.electric_network_id then fail[#fail+1]="chain "..x..","..y end
    prev=e
  end
  local pole,pd for _,p in pairs(s.find_entities_filtered{name="bob-medium-electric-pole-4",position={t[1],t[2]},radius=40}) do
    local d=(p.position.x-prev.position.x)^2+(p.position.y-prev.position.y)^2 if p.position.x>=t[1]-3 and p.position.y>=t[2]-3 and (not pd or d<pd) then pole,pd=p,d end end
  if not wire(prev,pole) and prev.electric_network_id~=pole.electric_network_id then fail[#fail+1]="pole "..t[1]..","..t[2].." dist "..math.sqrt(pd) end
end
local nets={} for _,p in pairs(s.find_entities_filtered{type="electric-pole"}) do nets[p.electric_network_id]=(nets[p.electric_network_id] or 0)+1 end
rcon.print(helpers.table_to_json({placed=placed,fail=fail,nets=nets}))''' % ("{" + ",".join("{%d,%d}" % tuple(t) for t in targets) + "}")
raw = lua(r, code)
print(raw[:600])
res = json.loads(raw)
print(res)
json.dump({"baseline_before_harnesses": base, "substation_chain": res}, open(os.path.join(HERE, "power.json"), "w"), indent=1)
