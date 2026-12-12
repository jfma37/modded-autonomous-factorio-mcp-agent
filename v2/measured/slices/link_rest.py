"""Harnesses the first pass left unconnected: add a substation beside the harness pole nearest to a wired substation."""
from common import *
r = conn()
for k in ("4", "7", "6"):
    code = '''local s=game.surfaces.nauvis
local main=s.find_entities_filtered{name="bob-substation-4",position={93,23},radius=12}[1]
local function cu(e) return e.get_wire_connector(defines.wire_connector_id.pole_copper,true) end
local poles=s.find_entities_filtered{area=%s,name="bob-medium-electric-pole-4"}
if poles[1].electric_network_id==main.electric_network_id then rcon.print("already") return end
local subs={} for _,p in pairs(s.find_entities_filtered{name="bob-substation-4"}) do if p.electric_network_id==main.electric_network_id then subs[#subs+1]=p end end
local pole,sub,bd for _,p in pairs(poles) do for _,q in pairs(subs) do local d=(p.position.x-q.position.x)^2+(p.position.y-q.position.y)^2 if not bd or d<bd then pole,sub,bd=p,q,d end end end
local d=math.sqrt(bd)
if d<=15 and cu(pole).connect_to(cu(sub),true) then rcon.print("direct "..d) return end
local n=math.ceil(math.max(d-10,0)/30)
local prev=sub
for i=1,n+1 do
  local f=i/(n+1)*math.max(d-8,0)/d
  local at={sub.position.x+(pole.position.x-sub.position.x)*f,sub.position.y+(pole.position.y-sub.position.y)*f}
  local free=s.find_non_colliding_position("bob-substation-4",at,10,1,false)
  local e=s.create_entity{name="bob-substation-4",position=free,force=game.forces.player,raise_built=true}
  cu(prev).connect_to(cu(e),true) prev=e
end
local ok=cu(prev).connect_to(cu(pole),true)
rcon.print("added "..(n+1).." ok "..tostring(pole.electric_network_id==main.electric_network_id).." last dist "..math.sqrt((prev.position.x-pole.position.x)^2+(prev.position.y-pole.position.y)^2))''' % area_lua(k)
    print(k, lua(r, code))
