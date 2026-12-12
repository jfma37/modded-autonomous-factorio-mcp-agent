local s=game.surfaces.nauvis local f=game.forces.player
local X0,Y0=200,200
s.request_to_generate_chunks({X0,Y0},3) s.force_generate_chunk_requests()
local types={"inserter","fast-inserter","bob-steam-inserter","bob-express-inserter","bob-express-bulk-inserter","bulk-inserter","long-handed-inserter","long-bob-express-inserter","long-bob-express-bulk-inserter","long-bob-steam-inserter","long-bulk-inserter","long-fast-inserter"}
local o={}
-- power
local sub=s.create_entity{name="ee-super-substation",position={X0-4,Y0-4},force=f}
local acc=s.create_entity{name="ee-infinity-accumulator-primary-output",position={X0-4,Y0-8},force=f}
o[#o+1]="sub "..tostring(sub).." acc "..tostring(acc)
for i,n in ipairs(types) do
  local x=X0+(i-1)*2+0.5
  local long=n:find("long")
  local d=long and 2 or 1
  local src=s.create_entity{name="infinity-chest",position={x,Y0-d+0.5},force=f}
  src.set_infinity_container_filter(1,{name="iron-plate",count=1000,mode="exactly"})
  local ins=s.create_entity{name=n,position={x,Y0+0.5},direction=defines.direction.south,force=f}
  local snk=s.create_entity{name="steel-chest",position={x,Y0+d+0.5},force=f}
  o[#o+1]=n.." ins="..tostring(ins and ins.pickup_position.y..","..ins.drop_position.y).." src="..tostring(src and src.position.y).." snk="..tostring(snk and snk.position.y)
end
rcon.print(table.concat(o,"\n"))
