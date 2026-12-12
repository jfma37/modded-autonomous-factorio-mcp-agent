local s=game.surfaces.nauvis local f=game.forces.player local o={}
for _,x in ipairs({38.5,60.5,82.5}) do
  local l=s.create_entity{name="mdrn-ultimate-loader",position={x,28},direction=defines.direction.north,force=f,type="input"}
  o[#o+1]=tostring(l and l.position.x..","..l.position.y.." "..l.loader_type)
  local c=s.create_entity{name="infinity-chest",position={x,29.5},force=f}
  if c then c.set_infinity_container_filter(1,{name="coal",count=100,mode="exactly"}) c.remove_unfiltered_items=false end
  o[#o+1]=tostring(c and "chest")
end
for _,x in ipairs({36.5,84.5}) do
  local p=s.create_entity{name="infinity-pipe",position={x,-27.5},force=f}
  if p then p.set_infinity_pipe_filter{name="water",percentage=1,mode="at-least"} end
  o[#o+1]=tostring(p and "pipe")
end
rcon.print(table.concat(o,"\n"))
