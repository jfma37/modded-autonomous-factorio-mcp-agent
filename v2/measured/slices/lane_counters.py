"""Exact lane counts for the packers: the last tile of each packed belt is read in pulse mode into an
arithmetic combinator that adds its own output (a running total per item; each packed lane carries one item).
Test aids only; lane_counters.py remove takes them away again."""
from common import *

r = conn()
ox, oy = json.load(open(os.path.join(HERE, "offsets.json")))["pack"]
if len(sys.argv) > 1 and sys.argv[1] == "remove":
    print(lua(r, '''local n=0 for _,c in pairs(storage.tesi_counters or {}) do if c.c.valid then c.c.destroy{raise_destroy=true} n=n+1 end
if c.b.valid then local cb=c.b.get_control_behavior() if cb then cb.read_contents=false end end end storage.tesi_counters=nil rcon.print("removed "..n)'''))
    sys.exit()
print(lua(r, '''local s=game.surfaces.nauvis
local loaders=s.find_entities_filtered{area=%s,name="mdrn-ultimate-loader"}
table.sort(loaders,function(a,b) return a.position.x<b.position.x end)
storage.tesi_counters={} local out={}
for i,lo in ipairs(loaders) do
  local b=s.find_entities_filtered{type="transport-belt",position={lo.position.x,lo.position.y-1},radius=0.3}[1]
  local c=s.create_entity{name="arithmetic-combinator",position={lo.position.x,lo.position.y+3.5},direction=defines.direction.south,force=game.forces.player,raise_built=true}
  local cb=b.get_or_create_control_behavior()
  cb.read_contents=true cb.read_contents_mode=defines.control_behavior.transport_belt.content_read_mode.pulse
  c.get_or_create_control_behavior().parameters={first_signal={type="virtual",name="signal-each"},operation="+",second_constant=0,output_signal={type="virtual",name="signal-each"}}
  local I=defines.wire_connector_id
  local ok1=b.get_wire_connector(I.circuit_red,true).connect_to(c.get_wire_connector(I.combinator_input_red,true))
  local ok2=c.get_wire_connector(I.combinator_output_red,true).connect_to(c.get_wire_connector(I.combinator_input_red,true))
  storage.tesi_counters[i]={c=c,b=b}
  out[#out+1]=i.." x="..b.position.x-(%f).." "..tostring(ok1).." "..tostring(ok2)
end
rcon.print(table.concat(out,"; "))''' % (area_lua("pack"), ox)))
import time
time.sleep(3)
print(lua(r, '''local t={} for i,k in ipairs(storage.tesi_counters) do local sig=k.c.get_signals(defines.wire_connector_id.combinator_output_red) or {}
local v={} for _,g in pairs(sig) do v[#v+1]=g.signal.name.."="..g.count end t[#t+1]=i..":"..k.c.status.." "..table.concat(v,",") end rcon.print(table.concat(t,"; "))'''))
