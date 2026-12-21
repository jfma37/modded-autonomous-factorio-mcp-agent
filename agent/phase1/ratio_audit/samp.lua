local s=game.surfaces.nauvis local L={}
for _,e in pairs(s.find_entities_filtered{type="inserter",area={{280,-80},{700,480}}}) do
 local t=e.pickup_target
 if t and (t.type=="transport-belt" or t.type=="underground-belt" or t.type=="splitter") then
  local names={}
  for ln=1,t.get_max_transport_line_index() do for _,it in pairs(t.get_transport_line(ln).get_contents()) do names[it.name]=true end end
  local h=e.held_stack if h.valid_for_read then names[h.name]=true end
  local o={} for n,_ in pairs(names) do o[#o+1]=n end
  L[#L+1]=e.unit_number..":"..table.concat(o,"+")
 elseif t and t.type=="assembling-machine" then
  local h=e.held_stack if h.valid_for_read then L[#L+1]=e.unit_number..":"..h.name end
 end
end
helpers.write_file("samp.txt",table.concat(L,"\n").."\n",true) rcon.print(#L)
