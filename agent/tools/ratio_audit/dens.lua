local s=game.surfaces.nauvis local o={}
for _,p in pairs({$PTS}) do
 local b=s.find_entities_filtered{position={p[1]+0.5,p[2]+0.5},radius=0.4,type={"transport-belt","underground-belt","splitter"}}[1]
 local str=p[1]..","..p[2]..":"
 if b then for ln=1,2 do local tl=b.get_transport_line(ln) local n=0 for _,it in pairs(tl.get_contents()) do n=n+it.count end str=str.." "..n end else str=str.." none" end
 o[#o+1]=str
end
rcon.print(table.concat(o,"  "))
