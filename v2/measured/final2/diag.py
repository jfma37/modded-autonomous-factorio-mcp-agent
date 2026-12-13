"""What the machines on item_ingredient_shortage are missing (60 samples, one per game second; read only)."""
import collections
from common import *

r = connect()
rects = json.load(open(os.path.join(HERE, "rects.json")))
lua(r, """game.tick_paused=true storage.td=game.surfaces.nauvis.find_entities_filtered{type={"assembling-machine","furnace"}} storage.tdc={}""")
for _ in range(60):
    step_ticks(r, 60)
    lua(r, """for k,e in ipairs(storage.td) do if e.status==defines.entity_status.item_ingredient_shortage then
local rc=e.get_recipe() local inv=e.get_inventory(defines.inventory.assembling_machine_input or defines.inventory.crafter_input)
for _,i in pairs(rc.ingredients) do if i.type=="item" and inv.get_item_count(i.name)<i.amount then
local key=rc.name.."|"..i.name.."|"..e.position.x.."|"..e.position.y storage.tdc[key]=(storage.tdc[key] or 0)+1 end end end end""")
raw = luaj(r, "rcon.print(helpers.table_to_json(storage.tdc))")
lua(r, "storage.td=nil storage.tdc=nil game.tick_paused=false")


def block_of(x, y):
    for k, (bx, by, bw, bh) in rects.items():
        if bx <= x < bx + bw and by <= y < by + bh:
            return k
    return "?"


agg = collections.defaultdict(lambda: [0, set()])
for k, n in (raw or {}).items():
    rec, ing, x, y = k.split("|")
    a = agg[(rec, ing, block_of(float(x), float(y)))]
    a[0] += n
    a[1].add((float(x), float(y)))
out = sorted(({"recipe": k[0], "missing": k[1], "block": k[2], "machine_samples": v[0], "machines": len(v[1]),
               "mean_short_machines": round(v[0] / 60, 2)} for k, v in agg.items()), key=lambda o: -o["machine_samples"])
dump("diag.json", out)
for o in out[:30]:
    print(o["recipe"], "<-", o["missing"], o["block"], o["mean_short_machines"], "of", o["machines"])
