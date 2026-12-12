import os; HERE=os.path.dirname(os.path.abspath(__file__))
import sys,time,json,re
sys.path.insert(0,HERE)
from rc import conn,lua
r=conn()
types=["inserter","fast-inserter","bob-steam-inserter","bob-express-inserter","bob-express-bulk-inserter","bulk-inserter","long-handed-inserter","long-bob-express-inserter","long-bob-express-bulk-inserter","long-bob-steam-inserter","long-bulk-inserter","long-fast-inserter"]
lua(r,"for _,c in pairs(game.surfaces.nauvis.find_entities_filtered{name='steel-chest',area={{199,190},{230,210}}}) do c.clear_items_in_inventory() end game.speed=10")
def read():
    s=lua(r,open(os.path.join(HERE,"ins_read.lua")).read()).strip().split(",")
    return int(s[0]),{float(p.split(":")[0]):int(p.split(":")[1]) for p in s[1:]}
t0,c0=read(); time.sleep(1.5); t1,c1=read()
res={}
for i,n in enumerate(types):
    x=200.5+i*2+2  # chest x = X0+(i)*2+0.5
    x=200+i*2+0.5
    res[n]=round((c1[x]-c0[x])/((t1-t0)/60),2)
print(t1-t0,"ticks"); print(json.dumps(res,indent=1))
