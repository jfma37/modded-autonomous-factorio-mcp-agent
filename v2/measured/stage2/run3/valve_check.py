"""Run 3 valve check: header fill, valve state and void pumps, sampled every 10 game s (crude top-up on)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "stage2", "game"))
from common import *
from topup_crude import topup

r = connect()
Q = """local s=game.surfaces.nauvis
local v=s.find_entities_filtered{name='bob-overflow-valve'}[1]
local function fl(e) local o={} for i=1,e.fluids_count do local f=e.get_fluid(i) local g=e.has_fluid_segment(i) and e.get_fluid_segment_fluid(i)
 o[#o+1]={amount=f and f.amount or 0,name=(g and g.name) or (f and f.name),cap=e.has_fluid_segment(i) and e.get_fluid_segment_capacity(i) or e.get_fluid_capacity(i),seg=g and g.amount or 0} end return o end
local pipe=s.find_entities_filtered{position={296.5,295.5},type={'pipe','pipe-to-ground'}}[1]
local header=s.find_entities_filtered{position={294.5,295.5},type={'pipe','pipe-to-ground','pump','storage-tank'}}[1]
local st={} for k,x in pairs(defines.entity_status) do st[x]=k end
local vp={} for _,e in pairs(s.find_entities_filtered{name='bob-void-pump',area={{295,293},{300,298}}}) do vp[#vp+1]={status=st[e.status],fin=e.products_finished+e.crafting_progress,fluid=e.get_fluid_count('bob-oxygen'),x=e.position.x,y=e.position.y} end
local conn={} if v then for i=1,v.fluids_count do for _,c in pairs(v.get_fluid_box_pipe_connections(i)) do conn[#conn+1]={flow=c.flow_direction,x=c.position.x,y=c.position.y,target=c.target and c.target.name} end end end
rcon.print(helpers.table_to_json({tick=game.tick,valve={dir=v.direction,status=st[v.status],threshold=v.valve_threshold_override or v.prototype.valve_threshold,mode=v.prototype.valve_mode,fluid=fl(v),conn=conn},header=header and fl(header),out=pipe and fl(pipe),vp=vp}))"""
mins = int(sys.argv[1]) if len(sys.argv) > 1 else 5
lua(r, "game.tick_paused=true game.speed=64")
rows = []
o = luaj(r, Q); print("entity", json.dumps(o))
for i in range(1, mins * 6 + 1):
    topup(r)
    step_ticks(r, 600)
    o = luaj(r, Q); rows.append(o)
    h = o.get("header") or []
    pct = max((b["seg"] for b in h), default=0)
    print("t=%3ds header %s | valve %s %s | out %s | pumps %s" % (i * 10, [(b.get("name"), round(b["seg"]), round(b["amount"]), b["cap"]) for b in h], o["valve"].get("status"),
          [round(b["amount"], 1) for b in o["valve"]["fluid"]], [round(b["amount"], 1) for b in (o.get("out") or [])],
          [(p["status"], round(p["fin"], 1), round(p["fluid"])) for p in o["vp"]]), flush=True)
lua(r, "game.speed=1")
dump("valve_check.json", rows)
