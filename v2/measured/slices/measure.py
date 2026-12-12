"""Steps 5/6: list every harness machine once, warm up 180 game s, then sample for ten 3600-tick windows."""
import time, gzip
from common import *

r = conn()
offsets = json.load(open(os.path.join(HERE, "offsets.json")))
setup = ["storage.tesi_m={}", "local s=game.surfaces.nauvis local o={}"]
for key in HARNESS:
    setup.append('''for _,e in pairs(s.find_entities_filtered{area=%s,type={"assembling-machine","furnace"}}) do
 local i=#storage.tesi_m+1 storage.tesi_m[i]=e local rc=e.get_recipe()
 o[i]={k="%s",n=e.name,rec=rc and rc.name,x=e.position.x-(%f),y=e.position.y-(%f),sp=e.crafting_speed,en=rc and rc.energy,pr=e.productivity_bonus} end'''
                 % (area_lua(key), key, offsets[key][0], offsets[key][1]))
setup.append("rcon.print(helpers.table_to_json(o))")
machines = json.loads(lua(r, "\n".join(setup)))
status_names = json.loads(lua(r, "local t={} for k,v in pairs(defines.entity_status) do t[tostring(v)]=k end rcon.print(helpers.table_to_json(t))"))
print(len(machines), "machines", flush=True)

SAMPLE = '''/sc local s=game.surfaces.nauvis local m={} for i,e in ipairs(storage.tesi_m) do m[#m+1]=e.status or 0 m[#m+1]=e.products_finished+e.crafting_progress end
local lanes={} for i,k in ipairs(storage.tesi_counters) do local v={} for _,g in pairs(k.c.get_signals(defines.wire_connector_id.combinator_output_red) or {}) do v[g.signal.name]=g.count end lanes[i]=v end
local sub=s.find_entities_filtered{name="bob-substation-4",position={93,-7},radius=0.5}[1]
local st=sub.electric_network_statistics local P=defines.flow_precision_index local c,tot={},0
for n,_ in pairs(st.output_counts) do local v=st.get_flow_count{name=n,category="output",precision_index=P.five_seconds,count=false}*60/1e6 c[n]=v tot=tot+v end
local pr={} for n,_ in pairs(st.input_counts) do pr[n]=st.get_flow_count{name=n,category="input",precision_index=P.five_seconds,count=false}*60/1e6 end
local coal=0 local bs={} for _,b in pairs(s.find_entities_filtered{name="bob-boiler-5"}) do coal=coal+b.get_fuel_inventory().get_item_count() bs[tostring(b.status)]=(bs[tostring(b.status)] or 0)+1 end
rcon.print(helpers.table_to_json({tick=game.tick,speed=game.speed,m=m,lanes=lanes,out=c,tot=tot,prod=pr,coal=coal,boil=bs,players=#game.connected_players}))'''

WARM, WIN, NWIN = 180 * 60, 3600, 10
first = json.loads(r.run(SAMPLE))
T0 = first["tick"] + WARM
end = T0 + WIN * NWIN
print("start tick", first["tick"], "measure from", T0, "to", end, flush=True)
out = gzip.open(os.path.join(HERE, "raw_samples.jsonl.gz"), "wt")
out.write(json.dumps({"T0": T0, "WIN": WIN, "NWIN": NWIN, "machines": machines, "status_names": status_names, "first": first}) + "\n")
last_print = 0
while True:
    s = json.loads(r.run(SAMPLE))
    out.write(json.dumps(s, separators=(",", ":")) + "\n")
    if s["tick"] - last_print >= 3600:
        last_print = s["tick"]
        bad = sum(1 for i in range(0, len(s["m"]), 2) if s["m"][i] != 1)
        print("tick", s["tick"], "window", round((s["tick"] - T0) / WIN, 2), "MW", round(s["tot"], 1), "coal", s["coal"], "not working", bad, flush=True)
    if s["tick"] >= end:
        break
    time.sleep(0.4)
out.close()
print("done", flush=True)
