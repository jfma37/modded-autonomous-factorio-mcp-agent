import os; HERE=os.path.dirname(os.path.abspath(__file__))
import sys,time
sys.path.insert(0,HERE)
from rc import conn,lua
r=conn()
lua(r,'''local s=game.surfaces.nauvis local f=game.forces.player
for i=0,2 do local y=400.5+i*8
 local c=s.create_entity{name="infinity-chest",position={505.5,y-3},force=f} c.set_infinity_container_filter(1,{name="iron-plate",count=1000,mode="exactly"})
 s.create_entity{name="bob-express-bulk-inserter",position={505.5,y-1},direction=defines.direction.north,force=f}
 s.create_entity{name="bob-express-bulk-inserter",position={505.5,y-2},direction=defines.direction.north,force=f}
end
-- clear B belts
for i=0,2 do for k=0,299 do local b=s.find_entity("bob-ultimate-transport-belt",{500.5+k,430.5+i*4}) b.get_transport_line(1).clear() b.get_transport_line(2).clear() end end
rcon.print("ok")''')
