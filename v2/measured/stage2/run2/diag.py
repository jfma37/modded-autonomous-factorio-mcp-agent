import sys, os
sys.path.insert(0, "v2/stage2/game")
from common import *
r = connect()
S = load("final_s2_setup.json")
tiles = S["coal_belts"]
lua(r, "storage.dg={}")
for i in range(0, len(tiles), 400):
    lua(r, "for _,p in ipairs({%s}) do storage.dg[#storage.dg+1]=p end" % ",".join("{%d,%d}" % tuple(t) for t in tiles[i:i+400]))
print(lua(r, """local s=game.surfaces.nauvis local bins={} local coal=game.forces.player.get_item_production_statistics(s)
for _,p in ipairs(storage.dg) do for _,b in pairs(s.find_entities_filtered{position={p[1]+0.5,p[2]+0.5},type={'transport-belt','underground-belt','splitter'}}) do
 local k=math.floor(p[2]/100)*100 local o=bins[tostring(k)] or {t=0,c=0} o.t=o.t+1 for l=1,b.get_max_transport_line_index() do o.c=o.c+b.get_transport_line(l).get_item_count('coal') end bins[tostring(k)]=o end end
storage.dg=nil
local d={} for _,e in pairs(s.find_entities_filtered{name='bob-mining-drill-4'}) do if e.mining_target and e.mining_target.name=='creative-mod_infinite-coal' then d[#d+1]={x=e.position.x,y=e.position.y,st=e.status,sp=e.speed_bonus} end end
rcon.print(helpers.table_to_json({tick=game.tick,bins=bins,coal_mined=coal.get_input_count('coal'),coal_used=coal.get_output_count('coal'),drills=d}))"""))
b = blueprint()["entities"]
xs = sorted({(e["position"]["x"], e["position"]["y"]) for e in b if e["name"]=="bob-boiler-5"})
print("boilers y range", min(y for x,y in xs), max(y for x,y in xs), "x", min(x for x,y in xs), max(x for x,y in xs))
