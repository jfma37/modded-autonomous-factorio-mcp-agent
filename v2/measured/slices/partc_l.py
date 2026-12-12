"""Part C extra: an L of 250 tiles east + 250 tiles south (500 pipes, bounding box 251 x 251): is the limit per axis or on the path?"""
import time
from common import *
r = conn()
code = '''local s=game.surfaces.nauvis local X,y,A,B=%d,%f,%d,%d
s.request_to_generate_chunks({X+128,y+128},6) s.force_generate_chunk_requests()
local function put(name,x,yy,dir) return s.create_entity{name=name,position={x,yy},direction=dir,force=game.forces.player,raise_built=true} end
local src=put("infinity-pipe",X+0.5,y) src.set_infinity_pipe_filter{name="water",percentage=1,mode="at-least"}
for i=1,A do put("pipe",X+0.5+i,y) end
for j=1,B do put("pipe",X+0.5+A,y+j) end
local px=X+0.5+A
local pump=put("bob-pump-4",px,y+B+1.5,defines.direction.south)
local tank=put("storage-tank",px+1,y+B+4,defines.direction.north)
local main=s.find_entities_filtered{name="bob-substation-4",position={93,23},radius=12}[1]
local sub=s.create_entity{name="bob-substation-4",position={px+3,y+B+2},force=game.forces.player,raise_built=true}
local function cu(e) return e.get_wire_connector(defines.wire_connector_id.pole_copper,true) end
cu(sub).connect_to(cu(main),false)
storage.tesi_c[#storage.tesi_c+1]={tank=tank,pump=pump,line=src} rcon.print(#storage.tesi_c)'''
res = []
for k, (A, B) in enumerate([(50, 50), (150, 150), (180, 180), (250, 250), (319, 319)]):
  i = int(lua(r, code % (900 + k * 340, 700.5, A, B)))
  time.sleep(2)
  out = []
  for _ in range(2):
      lua(r, "storage.tesi_c[%d].tank.clear_fluid_inside() storage.tesi_t0=game.tick" % i)
      time.sleep(1.2)
      out.append(json.loads(lua(r, 'local c=storage.tesi_c[%d] rcon.print(helpers.table_to_json({ticks=game.tick-storage.tesi_t0,amount=c.tank.get_fluid_count("water")}))' % i)))
  rec = {"east": A, "south": B, "pipes": A + B, "bounding_box_tiles": [A + 1, B + 1], "flow_per_s": [round(m["amount"] / (m["ticks"] / 60), 1) for m in out]}
  print(rec, flush=True); res.append(rec)
json.dump(res, open(os.path.join(HERE, "partc_L.json"), "w"), indent=1)
