"""Cold start. The plants burn coal that comes from drills that need the plants' power, over about 950 belt tiles.
1. fill every coal belt tile of the coal nets with coal (both lanes), so coal reaches the boilers at once;
2. fill the fuel slot of every boiler (default 200 coal, a full stack).
Usage: bootstrap.py [coal_per_boiler]"""
from common import *

r = connect()
n = int(sys.argv[1]) if len(sys.argv) > 1 else 200
setup = load(DESIGN + "_setup.json")
tiles = setup.get("coal_belts", [])
rec = {"coal_belt_tiles": len(tiles)}
if tiles:
    lua(r, "storage.cb={}")
    for i in range(0, len(tiles), 400):
        lua(r, "for _,p in ipairs({%s}) do storage.cb[#storage.cb+1]=p end" % ",".join("{%d,%d}" % tuple(t) for t in tiles[i:i + 400]))
    rec["belts"] = luaj(r, """local s=game.surfaces.nauvis local nb,ni=0,0
for _,p in ipairs(storage.cb) do for _,b in pairs(s.find_entities_filtered{position={p[1]+0.5,p[2]+0.5},type={'transport-belt','underground-belt','splitter'}}) do nb=nb+1
 for l=1,b.get_max_transport_line_index() do local tl=b.get_transport_line(l) while tl.can_insert_at_back() do if tl.insert_at_back({name='coal',count=1}) then ni=ni+1 else break end end end end end
storage.cb=nil rcon.print(helpers.table_to_json({belt_entities=nb,coal_items=ni}))""")
rec["boilers"] = luaj(r, """local n,k=0,0 for _,b in pairs(game.surfaces.nauvis.find_entities_filtered{name='bob-boiler-5'}) do n=n+1
local inv=b.get_fuel_inventory() if inv.get_item_count()<%d then k=k+inv.insert{name='coal',count=%d-inv.get_item_count()} end end
rcon.print(helpers.table_to_json({boilers=n,coal=k,tick=game.tick}))""" % (n, n))
print("bootstrap:", rec)
dump("bootstrap.json", rec)
