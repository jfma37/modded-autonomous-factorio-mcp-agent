local s=game.surfaces.nauvis local o={}
for _,e in pairs(s.find_entities_filtered{type="inserter",area={{199,190},{230,210}}}) do e.direction=defines.direction.north end
local e=s.find_entities_filtered{type="inserter",area={{199,190},{230,210}}}[1]
rcon.print(e.name.." pick "..e.pickup_position.y.." drop "..e.drop_position.y.." status "..tostring(e.status))
