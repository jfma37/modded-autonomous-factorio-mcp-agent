local s=game.surfaces.nauvis local f=game.forces.player local o={}
local x0,y0=-200.5,700.5
for _,e in pairs(s.find_entities{{x0-5,y0-5},{x0+200,y0+400}}) do e.destroy() end
local row=0
for _,pt in ipairs({"pipe-to-ground","bob-bronze-pipe-to-ground","bob-titanium-pipe-to-ground","bob-copper-tungsten-pipe-to-ground"}) do
 for _,gap in ipairs({10,11,12,22,23,24,26,27,28}) do
  for _,dirset in ipairs({{"east","west"},{"west","east"}}) do
   row=row+1 local y=y0+row*2
   local a=s.create_entity{name="pipe",position={x0,y},force=f}
   local p1=s.create_entity{name=pt,position={x0+1,y},direction=defines.direction[dirset[1]],force=f}
   local p2=s.create_entity{name=pt,position={x0+1+gap+1,y},direction=defines.direction[dirset[2]],force=f}
   local b=s.create_entity{name="pipe",position={x0+1+gap+2,y},force=f}
   if p1 and p2 and a and b then
    o[#o+1]=pt.." gap="..gap.." dirs="..dirset[1].."/"..dirset[2].." linked="..tostring(a.get_fluid_segment_id(1)==b.get_fluid_segment_id(1)).." (a-p1 "..tostring(a.get_fluid_segment_id(1)==p1.get_fluid_segment_id(1))..")"
   else o[#o+1]=pt.." gap="..gap.." create failed" end
  end
 end
end
rcon.print(table.concat(o,"\n"))
