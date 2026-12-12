"""Owner's rule: an overextended pipe line gets a 4800/s pump (bob-pump-4). Applied to the six test lines that carried nothing
(E = 320, 321, 400, plain and pipe-to-ground): pump in the middle, then the tank fill rate again."""
import time
from common import *
r = conn()
X, Y = 400, 700
res = []
for row, kind, n in [(5, "pipe", 320), (6, "pipe", 321), (7, "pipe", 400), (13, "ug", 320), (14, "ug", 321), (15, "ug", 400)]:
    y = Y + row * 8 + 0.5
    code = '''local s=game.surfaces.nauvis local X,y,N,ug,id=%d,%f,%d,%s,%d
local a=math.floor(N/2)
if ug then a=1+28*math.floor(N/56) end
local b=ug and a+27 or a+1
for _,e in pairs(s.find_entities_filtered{area={{X+a+0.1,y-0.3},{X+b+0.9,y+0.3}}}) do e.destroy{raise_destroy=true} end
local function put(name,x,yy,dir) return s.create_entity{name=name,position={x,yy},direction=dir,force=game.forces.player,raise_built=true} end
local m=ug and a+13 or a
for t=a,b do if t~=m and t~=m+1 then put("pipe",X+t+0.5,y) end end
local pump=put("bob-pump-4",X+m+1,y,defines.direction.east)
local pole=put("bob-medium-electric-pole-4",X+m+0.5,y-1)
local main=s.find_entities_filtered{name="bob-substation-4",position={93,23},radius=12}[1]
local function cu(e) return e.get_wire_connector(defines.wire_connector_id.pole_copper,true) end
cu(pole).connect_to(cu(main),false)
storage.tesi_c[id].mid=pump rcon.print(m)''' % (X, y, n, "true" if kind == "ug" else "false", row + 1)
    at = int(lua(r, code))
    time.sleep(2)
    out = []
    for _ in range(2):
        lua(r, "storage.tesi_c[%d].tank.clear_fluid_inside() storage.tesi_t0=game.tick" % (row + 1))
        time.sleep(1.2)
        out.append(json.loads(lua(r, 'local c=storage.tesi_c[%d] rcon.print(helpers.table_to_json({ticks=game.tick-storage.tesi_t0,amount=c.tank.get_fluid_count("water")}))' % (row + 1))))
    rec = {"kind": kind, "line_tiles": n, "pump_at_tile": at, "flow_per_s": [round(m["amount"] / (m["ticks"] / 60), 1) for m in out]}
    res.append(rec); print(rec, flush=True)
json.dump(res, open(os.path.join(HERE, "partc_pumps.json"), "w"), indent=1)
