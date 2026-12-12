import os; HERE=os.path.dirname(os.path.abspath(__file__))
import sys,time
sys.path.insert(0,HERE)
from rc import conn,lua
r=conn()
lua(r,'''local s=game.surfaces.nauvis for i=0,2 do s.create_entity{name="bob-ultimate-transport-belt",position={499.5,400.5+i*8},direction=defines.direction.east,force=game.forces.player} end game.speed=1''')
rd='''local s=game.surfaces.nauvis local o={tostring(game.tick)}
for i=0,2 do local c=s.find_entity("steel-chest",{513.5,398.5+i*8}) o[#o+1]=c.get_inventory(defines.inventory.chest).get_item_count()
 local n=0 for k=0,299 do local b=s.find_entity("bob-ultimate-transport-belt",{500.5+k,430.5+i*4}) if b then n=n+b.get_transport_line(1).get_item_count()+b.get_transport_line(2).get_item_count() end end o[#o+1]=n
 local nb=0 for k=0,14 do local b=s.find_entity("bob-ultimate-transport-belt",{500.5+k,400.5+i*8}) nb=nb+b.get_transport_line(1).get_item_count()+b.get_transport_line(2).get_item_count() end o[#o+1]=nb end
rcon.print(table.concat(o," "))'''
# warm up belts (A full)
lua(r,"game.speed=10"); time.sleep(5)
lua(r,'''local s=game.surfaces.nauvis for i=0,2 do s.find_entity("steel-chest",{513.5,398.5+i*8}).clear_items_in_inventory() end''')
a=lua(r,rd).split(); time.sleep(1.2); b=lua(r,rd).split()
dt=int(b[0])-int(a[0]); print("ticks",dt)
names=["fast","express","express-bulk"]
for i,n in enumerate(names):
    pick=(int(b[1+i*3])-int(a[1+i*3]))/(dt/60); drop=(int(b[2+i*3])-int(a[2+i*3]))/(dt/60)
    print(n,"belt->chest %.1f/s"%pick," chest->belt %.1f/s"%drop," belt A items",b[3+i*3])
lua(r,"game.speed=1")
