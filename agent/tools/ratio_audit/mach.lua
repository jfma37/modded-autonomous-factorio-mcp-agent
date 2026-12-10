local s=game.surfaces.nauvis local o={} local m2={} for k,v in pairs(defines.entity_status) do m2[v]=k end
for _,e in pairs(s.find_entities_filtered{type="assembling-machine",area={{$X0,$Y0},{$X1,$Y1}}}) do
 local inv=e.get_inventory(defines.inventory.crafter_input) local out=e.get_inventory(defines.inventory.crafter_output)
 local a={} for _,it in pairs(inv.get_contents()) do a[#a+1]=it.name:gsub("bob%-",""):sub(1,12).."="..it.count end
 local b={} for _,it in pairs(out.get_contents()) do b[#b+1]=it.name:gsub("bob%-",""):sub(1,12).."="..it.count end
 o[#o+1]=e.position.x..","..e.position.y.." "..m2[e.status].." prog="..string.format("%.2f",e.crafting_progress).." in["..table.concat(a,",").."] out["..table.concat(b,",").."]"
end
for _,e in pairs(s.find_entities_filtered{type="inserter",area={{$X0,$Y0},{$X1,$Y1}}}) do
 local h=e.held_stack o[#o+1]="  ins "..e.position.x..","..e.position.y.." "..m2[e.status].." "..(h.valid_for_read and h.name:gsub("bob%-",""):sub(1,12).."x"..h.count or "-")
end
rcon.print(table.concat(o,"\n"))
