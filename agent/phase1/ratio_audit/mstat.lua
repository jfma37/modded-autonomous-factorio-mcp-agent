local s=game.surfaces.nauvis local L={game.tick} local m2={} for k,v in pairs(defines.entity_status) do m2[v]=k end
for _,e in pairs(s.find_entities_filtered{type="assembling-machine",area={{280,-80},{700,480}}}) do
 local rc=e.get_recipe()
 if rc then
  local st=m2[e.status] or tostring(e.status) local miss=""
  if e.status==defines.entity_status.item_ingredient_shortage or e.status==defines.entity_status.fluid_ingredient_shortage then
   local inv=e.get_inventory(defines.inventory.crafter_input)
   for _,i in pairs(rc.ingredients) do
    if i.type=="item" and inv.get_item_count(i.name)<i.amount then miss=miss..i.name.."+" end
    if i.type=="fluid" and e.get_fluid_count(i.name)<i.amount then miss=miss..i.name.."+" end
   end
  end
  L[#L+1]=e.unit_number..":"..st..":"..miss..":"..e.products_finished
 end
end
helpers.write_file("mstat.txt",table.concat(L,"\n").."\n#\n",true) rcon.print(#L)
