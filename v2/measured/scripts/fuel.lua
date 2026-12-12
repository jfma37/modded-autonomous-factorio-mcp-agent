local n=0 for _,b in pairs(game.surfaces.nauvis.find_entities_filtered{name="bob-boiler-5"}) do
 local inv=b.get_fuel_inventory() local c=inv.get_item_count("coal") if c<40 then n=n+inv.insert{name="coal",count=50-c} end end
rcon.print("inserted "..n)
