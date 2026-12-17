"""Read only: for every machine in ingredient shortage, which ingredient is missing (sampled every 30 ticks for 120 s)."""
import collections
from common import *

r = connect()
lua(r, "storage.sh={m=game.surfaces.nauvis.find_entities_filtered{type={'assembling-machine','furnace'}},c={}}")
SAMPLE = """local c=storage.sh.c for _,m in ipairs(storage.sh.m) do local rc=m.get_recipe()
local k=rc.name c[k]=c[k] or {n=0,short=0,miss={}} c[k].n=c[k].n+1
if m.status==defines.entity_status.item_ingredient_shortage then c[k].short=c[k].short+1 local inv=m.get_inventory(defines.inventory.crafter_input)
for _,i in pairs(rc.ingredients) do if i.type=='item' and inv.get_item_count(i.name)<i.amount then c[k].miss[i.name]=(c[k].miss[i.name] or 0)+1 end end end end"""
lua(r, "game.tick_paused=true game.speed=1000")
try:
    for _ in range(240):
        step_ticks(r, 30)
        lua(r, SAMPLE)
    out = luaj(r, "rcon.print(helpers.table_to_json(storage.sh.c))")
finally:
    lua(r, "storage.sh=nil game.speed=1 game.tick_paused=false")
dump("short.json", out)
for k, v in sorted(out.items(), key=lambda kv: -kv[1]["short"] / kv[1]["n"]):
    if v["short"] / v["n"] >= 0.005:
        print(k, "short %.1f%%" % (100 * v["short"] / v["n"]), {a: round(b / v["n"] * 100, 1) for a, b in dict(v["miss"]).items()})
