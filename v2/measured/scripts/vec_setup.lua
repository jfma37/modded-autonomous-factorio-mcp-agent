local s=game.surfaces.nauvis local f=game.forces.player
local X0,Y0=300,200
s.request_to_generate_chunks({X0,Y0},3) s.force_generate_chunk_requests()
local sub=s.create_entity{name="ee-super-substation",position={X0-4,Y0-8},force=f}
local acc=s.create_entity{name="ee-infinity-accumulator-primary-output",position={X0-4,Y0-12},force=f}
local o={}
local types={"fast-inserter","bob-express-inserter","bob-express-bulk-inserter","long-bob-express-inserter"}
local vecs={{1,1},{2,2},{3,3},{1,3},{3,1},{2,3}}
local col=0
for _,n in ipairs(types) do for _,v in ipairs(vecs) do
  col=col+1 local x=X0+col*2+0.5 local y=Y0+0.5
  local src=s.create_entity{name="infinity-chest",position={x,y-v[1]},force=f} src.set_infinity_container_filter(1,{name="iron-plate",count=1000,mode="exactly"})
  local ins=s.create_entity{name=n,position={x,y},direction=defines.direction.north,force=f}
  local ok,err=pcall(function() ins.pickup_position={x,y-v[1]} ins.drop_position={x,y+v[2]} end)
  local snk=s.create_entity{name="steel-chest",position={x,y+v[2]},force=f}
  o[#o+1]=n.." "..v[1].."/"..v[2].." ok="..tostring(ok)..(ok and "" or (" "..tostring(err))).." pick="..ins.pickup_position.y-y.." drop="..ins.drop_position.y-y
end end
rcon.print(table.concat(o,"\n"))
