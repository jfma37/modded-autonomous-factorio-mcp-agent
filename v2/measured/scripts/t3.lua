local s=game.surfaces.nauvis local f=game.forces.player local o={}
for _,x in ipairs({38.5,60.5,82.5}) do
  s.create_entity{name="bob-ultimate-transport-belt",position={x,27.5},direction=defines.direction.north,force=f}
end
-- load: electric interface near substation at (35,-24)
local e=s.create_entity{name="creative-mod_active-electric-energy-interface-input",position={30,-30},force=f}
o[#o+1]=tostring(e and e.valid and "iface "..e.position.x..","..e.position.y)
if e then o[#o+1]="buffer="..e.electric_buffer_size.." usage="..e.power_usage.." net="..tostring(e.electric_network_id) end
game.speed=1
rcon.print(table.concat(o,"\n"))
