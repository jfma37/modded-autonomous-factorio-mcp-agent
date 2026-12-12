import os; HERE=os.path.dirname(os.path.abspath(__file__))
import sys,json
sys.path.insert(0,HERE)
sys.path.insert(0,os.path.join(HERE,"..","..","..","agent"))
from rc import conn,lua
r=conn()
print(lua(r,'''local s=game.surfaces.nauvis s.request_to_generate_chunks({60,0},4) s.force_generate_chunk_requests()
for _,n in ipairs({"mdrn-ultimate-loader","bob-ultimate-loader","ultimate-loader","creative-mod_active-electric-energy-interface-input","infinity-pipe","infinity-chest"}) do rcon.print(n,prototypes.entity[n] and "ok" or "MISSING") end
local p=prototypes.entity["bob-substation-4"] rcon.print("supply",p.get_supply_area_distance and p.get_supply_area_distance() or "?")'''))
from tesi.blueprint import decode,encode
t=open('blueprints/power/810MW steam turbines (fixed).txt').read().strip()
print(r.call("import_blueprint",t,60,0)[:200])
print(lua(r,'''local mn,mx={1e9,1e9},{-1e9,-1e9} local c=0 for _,e in pairs(game.surfaces.nauvis.find_entities()) do c=c+1 mn[1]=math.min(mn[1],e.position.x) mn[2]=math.min(mn[2],e.position.y) mx[1]=math.max(mx[1],e.position.x) mx[2]=math.max(mx[2],e.position.y) end rcon.print(c,mn[1],mn[2],mx[1],mx[2])'''))
