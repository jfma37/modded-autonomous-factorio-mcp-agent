local s=game.surfaces.nauvis local o={}
local old=s.find_entities_filtered{name="$FROM"}[1]
local pos,force,buf,prod,use=old.position,old.force,old.electric_buffer_size,old.power_production,old.power_usage
local energy=old.energy
o[#o+1]=string.format("old %s @%s,%s buffer %.4g production %.4g usage %.4g energy %.4g",old.name,pos.x,pos.y,buf,prod,use,energy)
old.destroy()
local e=s.create_entity{name="$TO",position=pos,force=force}
e.electric_buffer_size=buf e.power_production=prod e.power_usage=use e.energy=energy
o[#o+1]=string.format("new %s @%s,%s buffer %.4g production %.4g usage %.4g net %s",e.name,e.position.x,e.position.y,e.electric_buffer_size,e.power_production,e.power_usage,tostring(e.electric_network_id))
rcon.print(table.concat(o,"\n"))
