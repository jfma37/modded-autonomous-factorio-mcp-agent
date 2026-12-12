local s=game.surfaces.nauvis local o={tostring(game.tick)}
for _,c in pairs(s.find_entities_filtered{name="steel-chest",area={{199,190},{230,210}}}) do o[#o+1]=c.position.x..":"..c.get_inventory(defines.inventory.chest).get_item_count() end
rcon.print(table.concat(o,","))
