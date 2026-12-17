exec(open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "h.py")).read())
import time
sys.path.insert(0, V2 + r"\stage2\game")
from topup_crude import topup
SETUP="""local s=game.surfaces.nauvis local o={}
for x=218.5,226.5 do for y=3.5,7.5 do assert(s.create_entity{name='creative-mod_infinite-bob-bauxite-ore',position={x,y},amount=60000,force='neutral'}) end end
local function mk(x,dir) local d=assert(s.create_entity{name='bob-mining-drill-4',position={x,5.5},direction=dir,force='player'})
  local mi=d.get_module_inventory() mi.insert{name='ee-super-speed-module',count=8} return d end
local d1=mk(220.5,4) local d2=mk(224.5,12)
local belts={} for y=5.5,22.5 do belts[#belts+1]=assert(s.create_entity{name='bob-ultimate-transport-belt',position={222.5,y},direction=8,force='player'}) end
local pole=assert(s.create_entity{name='bob-medium-electric-pole-4',position={226.5,5.5},force='player'})
o.drop={d1.drop_position.x,d2.drop_position.x} o.net={pole.electric_network_id,d1.electric_network_id,d2.electric_network_id}
o.mods={d1.get_module_inventory().get_item_count(),d2.get_module_inventory().get_item_count()}
o.eff={d1.speed_bonus,d1.productivity_bonus}
storage.ab={d={d1,d2},belts=belts,probe=belts[4],st={{},{}},nb={0,0},prev={{},{}},ticks=0,run=false}
rcon.print(helpers.table_to_json(o))"""
print(lua(r,SETUP))
HANDLER="""script.on_event(defines.events.on_tick,function(ev)
 local A=storage.ab if not A or not A.run then return end
 A.ticks=A.ticks+1
 for i,d in ipairs(A.d) do local st=d.status A.st[i][st]=(A.st[i][st] or 0)+1 end
 for l=1,2 do local cur={} local nb=0 for _,it in ipairs(A.probe.get_transport_line(l).get_detailed_contents()) do cur[it.unique_id]=true if not A.prev[l][it.unique_id] then nb=nb+1 end end A.prev[l]=cur A.nb[l]=A.nb[l]+nb end
 A.belts[#A.belts].clear_items_inside() A.belts[#A.belts-1].clear_items_inside() A.belts[#A.belts-2].clear_items_inside()
end) rcon.print('ok')"""
print(lua(r,HANDLER))
# warm 20 s with test running, then measure 60 s alongside the real drills
lua(r,"storage.ab.run=true storage.dg.cmd='stop'")
for _ in range(2): topup(r); step_ticks(r,600)
lua(r,"storage.ab.st={{},{}} storage.ab.nb={0,0} storage.ab.ticks=0 storage.dg.cmd='reset'")
for _ in range(6): topup(r); step_ticks(r,600)
j=luaj(r,"""local A=storage.ab local D=storage.dg local o={ticks=A.ticks,st=A.st,nb=A.nb,names=D.stat,real_ticks=D.ticks,real_dst=D.dst,pts={}}
for i,pt in ipairs(D.pts) do if i==1 then o.pts[1]={name=pt.name,nb=pt.nb} end end
rcon.print(helpers.table_to_json(o))""")
dump("ab_test.json",j)
n=j["names"]; T=j["ticks"]
def nd(d): return {str(i+1):v for i,v in enumerate(d) if v is not None} if isinstance(d,list) else d
print("TEST drills (free belt end-cleared):",[{n[k]:round(v/T,3) for k,v in nd(d).items()} for d in j["st"]],"flow lanes /s",[round(x/(T/60),2) for x in j["nb"]])
print("REAL drills (same window):",[{n[k]:round(v/j['real_ticks'],3) for k,v in nd(d).items()} for d in j["real_dst"]],"flow lanes /s",[round(x/(j['real_ticks']/60),2) for x in j["pts"][0]["nb"]])
