"""Read-only: at the end state, which item ingredient is missing at machines in item_ingredient_shortage, per recipe."""
import os, sys, collections
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "stage2", "game"))
from common import *
r = connect()
o = luaj(r, """local o={} local S=defines.entity_status
for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{type={"assembling-machine","furnace"}}) do
 local rc=e.get_recipe() if rc then
  local a=o[rc.name] or {n=0,short=0,miss={},ing={},pos={}} o[rc.name]=a a.n=a.n+1
  for _,i in pairs(rc.ingredients) do a.ing[i.name]=i.amount end
  if e.status==S.item_ingredient_shortage then a.short=a.short+1 if #a.pos<3 then a.pos[#a.pos+1]={e.position.x,e.position.y} end
   local inv=e.get_inventory(defines.inventory.crafter_input)
   for _,i in pairs(rc.ingredients) do if i.type=='item' and inv.get_item_count(i.name)<i.amount then a.miss[i.name]=(a.miss[i.name] or 0)+1 end end
  end end end
rcon.print(helpers.table_to_json(o))""")
dump("shortage.json", o)
for k, v in sorted(o.items()):
    if v["short"]:
        print(k, "short %d/%d" % (v["short"], v["n"]), "missing", v["miss"], "ing", v["ing"], "at", v["pos"][:2])
print(int(lua(r, "rcon.print(game.tick)")), lua(r, "rcon.print(tostring(game.tick_paused)..' '..game.speed)"))
