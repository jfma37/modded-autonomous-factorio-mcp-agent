"""Part C: infinity pipe (water) -> line of E tiles -> bob-pump-4 -> empty storage tank; flow = tank fill rate.
'pipe' = E plain pipes. 'ug' = the same E tiles as copper-tungsten pipe-to-ground pairs (distance 27) plus plain pipes for the rest.
Each line is built 8 tiles below the last, south of the harnesses, and left in place."""
import time
from common import *

r = conn()
X, Y = 400, 700
CASES = [50, 185, 300, 318, 319, 320, 321, 400]


def build(n, kind, row):
    y = Y + row * 8 + 0.5
    code = '''local s=game.surfaces.nauvis
s.request_to_generate_chunks({%d,%d},1) local X,y,N,ug=%d,%f,%d,%s
s.request_to_generate_chunks({X+N/2,y},math.ceil(N/64)+2) s.force_generate_chunk_requests()
local function put(name,x,yy,dir) return s.create_entity{name=name,position={x,yy},direction=dir,force=game.forces.player,raise_built=true} end
local src=put("infinity-pipe",X+0.5,y) src.set_infinity_pipe_filter{name="water",percentage=1,mode="at-least"}
local t,boxes,pairs_=1,0,0
if ug then while N-t+1>=28 do put("bob-copper-tungsten-pipe-to-ground",X+t+0.5,y,defines.direction.west) put("bob-copper-tungsten-pipe-to-ground",X+t+27.5,y,defines.direction.east) t=t+28 boxes=boxes+2 pairs_=pairs_+1 end end
while t<=N do put("pipe",X+t+0.5,y) t=t+1 boxes=boxes+1 end
local pump=put("bob-pump-4",X+N+2,y,defines.direction.east)
local tank=put("storage-tank",X+N+4.5,y+1,defines.direction.north)
local main=s.find_entities_filtered{name="bob-substation-4",position={93,23},radius=12}[1]
local sub=s.create_entity{name="bob-substation-4",position={X+N+2,y+3},force=game.forces.player,raise_built=true}
local function cu(e) return e.get_wire_connector(defines.wire_connector_id.pole_copper,true) end
cu(sub).connect_to(cu(main),false)
storage.tesi_c=storage.tesi_c or {} local id=#storage.tesi_c+1 storage.tesi_c[id]={tank=tank,pump=pump,line=src}
rcon.print(id.." "..boxes.." "..pairs_)''' % (X + n // 2, int(y), X, y, n, "true" if kind == "ug" else "false")
    ident, boxes, npairs = map(int, lua(r, code).split())
    return ident, boxes, npairs


def measure(ident):
    lua(r, "storage.tesi_c[%d].tank.clear_fluid_inside() storage.tesi_t0=game.tick" % ident)
    time.sleep(1.2)
    out = json.loads(lua(r, '''local c=storage.tesi_c[%d] local st={} for k,v in pairs(defines.entity_status) do st[v]=k end
rcon.print(helpers.table_to_json({ticks=game.tick-storage.tesi_t0,amount=c.tank.get_fluid_count("water"),pump=st[c.pump.status],line=c.line.get_fluid_count("water")}))''' % ident))
    return out


res = []
row = 0
for kind in ("pipe", "ug"):
    for n in CASES:
        ident, boxes, npairs = build(n, kind, row); row += 1
        time.sleep(2)
        a = measure(ident); b = measure(ident)
        rec = {"kind": kind, "line_tiles": n, "extent_with_source": n + 1, "fluid_boxes_in_line": boxes, "ug_pairs": npairs,
               "flow_per_s": [round(m["amount"] / (m["ticks"] / 60), 1) for m in (a, b)], "pump_status": b["pump"], "readings": [a, b]}
        res.append(rec)
        print(kind, n, boxes, rec["flow_per_s"], b["pump"], b["line"], flush=True)
json.dump(res, open(os.path.join(HERE, "partc.json"), "w"), indent=1)
