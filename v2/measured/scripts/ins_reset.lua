local s=game.surfaces.nauvis
for _,c in pairs(s.find_entities_filtered{name="steel-chest",area={{199,190},{230,210}}}) do local p=c.position c.destroy() s.create_entity{name="steel-chest",position=p,force=game.forces.player} end
rcon.print("ok")
