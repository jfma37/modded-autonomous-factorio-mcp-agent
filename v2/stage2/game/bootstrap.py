"""Cold start: 20 coal into the fuel slot of every boiler (270). The drills need power before the coal belts deliver."""
from common import *

r = connect()
n = int(sys.argv[1]) if len(sys.argv) > 1 else 20
o = luaj(r, """local n,k=0,0 for _,b in pairs(game.surfaces.nauvis.find_entities_filtered{name='bob-boiler-5'}) do n=n+1
local inv=b.get_fuel_inventory() if inv.get_item_count()<%d then k=k+inv.insert{name='coal',count=%d-inv.get_item_count()} end end
rcon.print(helpers.table_to_json({boilers=n,coal=k,tick=game.tick}))""" % (n, n))
print("bootstrap:", o)
dump("bootstrap.json", o)
