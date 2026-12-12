import os; HERE=os.path.dirname(os.path.abspath(__file__))
import sys,time,json
sys.path.insert(0,HERE)
from rc import conn,lua
r=conn()
rd='''local o={tostring(game.tick)} for _,c in pairs(game.surfaces.nauvis.find_entities_filtered{name="steel-chest",area={{299,200},{350,210}}}) do o[#o+1]=c.position.x..":"..c.get_inventory(defines.inventory.chest).get_item_count() end rcon.print(table.concat(o,","))'''
def read():
    s=lua(r,rd).strip().split(","); return int(s[0]),{float(p.split(":")[0]):int(p.split(":")[1]) for p in s[1:]}
lua(r,'for _,c in pairs(game.surfaces.nauvis.find_entities_filtered{name="steel-chest",area={{299,200},{350,210}}}) do local p=c.position c.destroy() game.surfaces.nauvis.create_entity{name="steel-chest",position=p,force=game.forces.player} end game.speed=10')
t0,c0=read(); time.sleep(1.2); t1,c1=read()
types=["fast-inserter","bob-express-inserter","bob-express-bulk-inserter","long-bob-express-inserter"]
vecs=["1/1","2/2","3/3","1/3","3/1","2/3"]
res={}; col=0
for n in types:
    for v in vecs:
        col+=1; x=300+col*2+0.5
        res[f"{n} {v}"]=round((c1[x]-c0[x])/((t1-t0)/60),1)
print(t1-t0)
for k,v in res.items(): print(k,v)
