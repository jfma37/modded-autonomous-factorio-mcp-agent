local s=game.surfaces.nauvis local o={}
local pts={$PTS}
for _,p in pairs(pts) do
 local b=s.find_entities_filtered{position={p[1]+0.5,p[2]+0.5},radius=0.4,type={"transport-belt","underground-belt","splitter"}}[1]
 local str=p[1]..","..p[2]..":"
 if b then for ln=1,2 do local c=b.get_transport_line(ln).get_contents() local t={} for _,it in pairs(c) do t[#t+1]=it.name:gsub("bob%-",""):sub(1,14).."x"..it.count end str=str.." L"..ln.."["..table.concat(t,",").."]" end else str=str.." none" end
 o[#o+1]=str
end
rcon.print(table.concat(o,"\n"))
