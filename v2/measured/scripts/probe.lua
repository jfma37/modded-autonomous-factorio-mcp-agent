local s=game.surfaces.nauvis local o={}
local t={} for _,e in pairs(s.find_entities_filtered{name="bob-steam-turbine-3"}) do local st=e.status local k=tostring(st) t[k]=(t[k] or 0)+1 end
local b={} for _,e in pairs(s.find_entities_filtered{name="bob-boiler-5"}) do local k=tostring(e.status) b[k]=(b[k] or 0)+1 end
local function d(x) local r={} for k,v in pairs(x) do r[#r+1]=k.."="..v end return table.concat(r," ") end
local names={} for k,v in pairs(defines.entity_status) do names[v]=k end
local t2={} for k,v in pairs(t) do t2[names[tonumber(k)] or k]=v end
local b2={} for k,v in pairs(b) do b2[names[tonumber(k)] or k]=v end
o[#o+1]="tick "..game.tick.." turbines: "..d(t2).." | boilers: "..d(b2)
local sub=s.find_entities_filtered{name="bob-substation-4",limit=1}[1]
local st=sub.electric_network_statistics
local P=defines.flow_precision_index
o[#o+1]="net "..sub.electric_network_id
local out,inn=0,0
for n,_ in pairs(st.output_counts) do local v=st.get_flow_count{name=n,category="output",precision_index=P.one_minute,count=false} out=out+v end
for n,_ in pairs(st.input_counts) do local v=st.get_flow_count{name=n,category="input",precision_index=P.one_minute,count=false} inn=inn+v end
o[#o+1]=string.format("one_minute: produced(input cat)=%.1f MW  consumed(output cat)=%.1f MW", inn*60/1e6, out*60/1e6)
local sat=0 local e=s.find_entities_filtered{name="creative-mod_active-electric-energy-interface-input",limit=1}[1]
if e then o[#o+1]="iface net="..e.electric_network_id.." usageMW="..(e.power_usage*60/1e6).."  buf="..e.energy end
local coal=0 for _,b in pairs(s.find_entities_filtered{name="bob-boiler-5"}) do local inv=b.get_fuel_inventory() coal=coal+inv.get_item_count() end
o[#o+1]="coal in boilers "..coal
rcon.print(table.concat(o,"\n"))
