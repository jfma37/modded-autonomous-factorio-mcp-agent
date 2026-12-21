local s=game.surfaces.nauvis local o={}
local b=s.find_entities_filtered{position={$X+0.5,$Y+0.5},radius=0.4,type={"transport-belt","underground-belt","splitter"}}[1]
local seen={} local q={b} local n=0
local function sh(e) local t={} for ln=1,e.get_max_transport_line_index() do local c=e.get_transport_line(ln).get_contents() local k=0 local nm="" for _,it in pairs(c) do k=k+it.count nm=it.name:gsub("bob%-",""):sub(1,6) end t[#t+1]=k..nm end return table.concat(t,"/") end
while #q>0 and n<$N do
 local e=table.remove(q,1)
 if e and not seen[e.unit_number] then seen[e.unit_number]=true n=n+1
  o[#o+1]=e.type:sub(1,1)..math.floor(e.position.x)..","..math.floor(e.position.y).."="..sh(e)
  local nb=e.belt_neighbours
  for _,x in pairs(nb.outputs) do q[#q+1]=x end if e.type=="underground-belt" and e.belt_to_ground_type=="input" and e.underground_belt_neighbour then q[#q+1]=e.underground_belt_neighbour end

 end
end
rcon.print(table.concat(o," "))
