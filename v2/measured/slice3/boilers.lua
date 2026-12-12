local t={} local names={} for k,v in pairs(defines.entity_status) do names[v]=k end
for _,b in pairs(game.surfaces.nauvis.find_entities_filtered{name="bob-boiler-5"}) do t[#t+1]=b.get_fuel_inventory().get_item_count()..names[b.status]:sub(1,3) end
table.sort(t) rcon.print(game.tick.." "..table.concat(t," "))
