local s=game.surfaces.nauvis local names={} for k,v in pairs(defines.entity_status) do names[v]=k end
local o={}
for _,bx in ipairs({11.5,63.5,24.5}) do
 for _,by in ipairs({31.5,28.5}) do
  local i=s.find_entities_filtered{name="fast-inserter",position={101+bx,-17+by},radius=0.3}[1]
  if i then o[#o+1]=string.format("ins bp(%.1f,%.1f) %s pick(%.2f,%.2f) drop(%.2f,%.2f) target=%s lane? belt items %s",bx,by,names[i.status],i.pickup_position.x-101,i.pickup_position.y+17,i.drop_position.x-101,i.drop_position.y+17,i.drop_target and i.drop_target.name or "nil", i.drop_target and (i.drop_target.get_transport_line(1).get_item_count().."/"..i.drop_target.get_transport_line(2).get_item_count()) or "") end
 end
end
rcon.print(table.concat(o,"\n"))
