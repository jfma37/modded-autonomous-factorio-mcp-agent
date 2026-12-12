local s=game.surfaces.nauvis local f=game.forces.player local o={}
local X0,Y0=500,400
s.request_to_generate_chunks({X0+150,Y0},6) s.force_generate_chunk_requests()
for _,e in pairs(s.find_entities{{X0-10,Y0-5},{X0+400,Y0+60}}) do e.destroy() end
s.create_entity{name="ee-super-substation",position={X0-6,Y0-6},force=f}
s.create_entity{name="ee-infinity-accumulator-primary-output",position={X0-6,Y0-10},force=f}
local types={"fast-inserter","bob-express-inserter","bob-express-bulk-inserter"}
local E=defines.direction.east
for i,n in ipairs(types) do
  -- A: pickup from a full dead-end belt (belt x X0..X0+14), feeder inserter + infinity chest at the start
  local y=Y0+(i-1)*8+0.5
  local c=s.create_entity{name="infinity-chest",position={X0-2.5,y},force=f} c.set_infinity_container_filter(1,{name="iron-plate",count=1000,mode="exactly"})
  local feed=s.create_entity{name="bob-express-bulk-inserter",position={X0-1.5,y},direction=defines.direction.west,force=f} -- picks west, drops east
  for k=0,14 do s.create_entity{name="bob-ultimate-transport-belt",position={X0+0.5+k,y},direction=E,force=f} end
  local ins=s.create_entity{name=n,position={X0+13.5,y-1},direction=defines.direction.south,force=f} -- picks belt (south), drops north
  s.create_entity{name="steel-chest",position={X0+13.5,y-2},force=f}
  o[#o+1]="A "..n.." pick "..ins.pickup_position.y.." drop "..ins.drop_position.y.." feed pick "..feed.pickup_position.x.." drop "..feed.drop_position.x
  -- B: chest -> inserter -> long belt
  local yb=Y0+30+(i-1)*4+0.5
  local c2=s.create_entity{name="infinity-chest",position={X0+0.5,yb-2},force=f} c2.set_infinity_container_filter(1,{name="iron-plate",count=1000,mode="exactly"})
  local ins2=s.create_entity{name=n,position={X0+0.5,yb-1},direction=defines.direction.north,force=f} -- picks north chest, drops south onto belt tile
  for k=0,299 do s.create_entity{name="bob-ultimate-transport-belt",position={X0+0.5+k,yb},direction=E,force=f} end
  o[#o+1]="B "..n.." pick "..ins2.pickup_position.y.." drop "..ins2.drop_position.y
end
rcon.print(table.concat(o,"\n"))
