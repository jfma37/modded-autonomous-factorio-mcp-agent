import os; HERE=os.path.dirname(os.path.abspath(__file__))
import sys,time,json
sys.path.insert(0,HERE)
from rc import conn,lua
r=conn()
cases=json.load(open(os.path.join(HERE,"pipe3_cases.json")))
Y0=300.5
lua(r,"game.speed=1")
reset='''local s=game.surfaces.nauvis for _,t in pairs(s.find_entities_filtered{name="bob-storage-tank-4",area={{-210,290},{250,520}}}) do local c=t.get_fluid_count("crude-oil") t.clear_fluid_inside() end
for i=0,%d do local y=%s+i*8 local a=s.find_entity("bob-storage-tank-4",{-202.5,y-1}) if a then a.insert_fluid{name="crude-oil",amount=100000} end end rcon.print(game.tick)'''%(len(cases)-1,Y0)
rd='''local s=game.surfaces.nauvis local o={game.tick}
for _,t in pairs(s.find_entities_filtered{name="bob-storage-tank-4",area={{-210,290},{250,520}}}) do o[#o+1]=string.format("%.1f,%.1f,%.0f",t.position.x,t.position.y,t.get_fluid_count("crude-oil")) end rcon.print(table.concat(o,";"))'''
def parse(s):
    p=s.strip().split(";"); d={}
    for x in p[1:]:
        a=x.split(","); d[(float(a[0]),float(a[1]))]=float(a[2])
    return int(p[0]),d
lua(r,reset)
time.sleep(0.3)
t0,a=parse(lua(r,rd)); time.sleep(2.5); t1,b=parse(lua(r,rd))
dt=(t1-t0)/60
print("window ticks",t1-t0)
for i,(pt,L,span) in enumerate(cases):
    y=Y0+i*8
    # dst tank: find the one with y+1
    dst=[k for k in b if abs(k[1]-(y+1))<0.01]
    if not dst: print(pt,L,span,"no dst"); continue
    k=dst[0]
    print(pt,L,span,"flow/s=%.0f"%((b[k]-a[k])/dt),"dst now %.0f"%b[k])
