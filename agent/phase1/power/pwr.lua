local s=game.surfaces.nauvis local o={}
local a=s.find_entities_filtered{type="electric-energy-interface"}
for _,e in pairs(a) do o[#o+1]="eei "..e.name.." @"..e.position.x..","..e.position.y end
local n={} for k,_ in pairs(prototypes.entity) do if string.find(k,"infinity%-accumulator") then n[#n+1]=k end end o[#o+1]=table.concat(n," ")
local p=s.find_entities_filtered{name="bob-substation-4",area={{-640,-415},{-565,-340}},limit=1}[1]
local st=p.electric_network_statistics
local fi=defines.flow_precision_index.five_seconds
local prod={} for k,_ in pairs(st.output_counts) do prod[#prod+1]=k.."="..string.format("%.1fMW",st.get_flow_count{name=k,category="output",precision_index=fi,count=false}*60/1e6) end
o[#o+1]="production: "..table.concat(prod," ")
local tot=0 for k,_ in pairs(st.input_counts) do tot=tot+st.get_flow_count{name=k,category="input",precision_index=fi,count=false} end o[#o+1]=string.format("consumption %.1f MW",tot*60/1e6)
rcon.print(table.concat(o,"\n"))
