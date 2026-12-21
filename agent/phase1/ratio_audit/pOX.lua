local s=game.surfaces.nauvis
local function free(x,y) for _,e in pairs(s.find_entities_filtered{position={x,y},radius=0.3}) do if e.type~="resource" then return false end end return true end
if not (free(165.5,427.5) and free(165.5,428.5)) then rcon.print("occupied") return end
local i=s.create_entity{name="fast-inserter",position={165.5,427.5},direction=defines.direction.north,force="player"}
local c=s.create_entity{name="infinity-chest",position={165.5,428.5},force="player"}
c.remove_unfiltered_items=true
local b=s.find_entities_filtered{name="bob-ultimate-transport-belt",position={165.5,413.5},radius=0.2}[1]
local bc=b.get_or_create_control_behavior() bc.read_contents=true bc.read_contents_mode=defines.control_behavior.transport_belt.content_read_mode.hold
local ok=b.get_wire_connector(defines.wire_connector_id.circuit_green,true).connect_to(i.get_wire_connector(defines.wire_connector_id.circuit_green,true),false)
local ic=i.get_or_create_control_behavior() ic.circuit_enable_disable=true
ic.circuit_condition={first_signal={type="item",name="bob-cobalt-oxide"},comparator=">",constant=1}
rcon.print("inserter pu "..i.pickup_position.x..","..i.pickup_position.y.." from "..(i.pickup_target and i.pickup_target.name or "-").." drop "..(i.drop_target and i.drop_target.name or "-").." wire "..tostring(ok).." power "..tostring(i.energy>0 or i.is_connected_to_electric_network()))
