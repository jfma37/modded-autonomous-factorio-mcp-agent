"""Run 7 valve check, three overflow valves (oxygen, chlorine, hydrogen sulfide): header fill and void pumps, sampled every 10 game s (crude top-up on)."""
import os, sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "..", "..", "..", "stage2", "game"))
from common import *
from topup_crude import topup

r = connect()
Q = """local s=game.surfaces.nauvis local st={} for k,x in pairs(defines.entity_status) do st[x]=k end local o={}
for _,v in pairs(s.find_entities_filtered{name='bob-overflow-valve'}) do local p=v.position
 local g=v.get_fluid_segment_fluid(1) local cap=v.has_fluid_segment(1) and v.get_fluid_segment_capacity(1) or 0
 local vp={} for _,e in pairs(s.find_entities_filtered{name='bob-void-pump',area={{p.x-1,p.y-3},{p.x+4,p.y+3}}}) do vp[#vp+1]={x=e.position.x,y=e.position.y,status=st[e.status],fin=e.products_finished+e.crafting_progress} end
 o[#o+1]={x=p.x,y=p.y,dir=v.direction,fluid=g and g.name,fill=g and cap>0 and g.amount/cap or 0,status=st[v.status],threshold=v.valve_threshold_override or v.prototype.valve_threshold,mode=v.prototype.valve_mode,pumps=vp} end
rcon.print(helpers.table_to_json(o))"""
mins = int(sys.argv[1]) if len(sys.argv) > 1 else 5
lua(r, "game.tick_paused=true game.speed=64")
rows = [luaj(r, Q)]
print("entities", json.dumps(rows[0]))
for i in range(1, mins * 6 + 1):
    topup(r)
    step_ticks(r, 600)
    o = luaj(r, Q)
    rows.append(o)
    print("t=%3ds" % (i * 10), " | ".join("%s (%g,%g) fill %.3f pumps %s" % (v.get("fluid"), v["x"], v["y"], v["fill"], [(p["status"], round(p["fin"])) for p in v["pumps"]]) for v in o), flush=True)
lua(r, "game.speed=1")
dump("valve_check.json", rows)

