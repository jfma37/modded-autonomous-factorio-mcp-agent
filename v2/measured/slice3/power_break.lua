local s=game.surfaces.nauvis
local sub=s.find_entities_filtered{name="bob-substation-4",position={93,-7},radius=0.5}[1]
local st=sub.electric_network_statistics local P=defines.flow_precision_index
local o={}
for n,_ in pairs(st.input_counts) do o[#o+1]=string.format("in(consumed) %s %.3f MW",n,st.get_flow_count{name=n,category="input",precision_index=P.one_minute,count=false}*60/1e6) end
for n,_ in pairs(st.output_counts) do o[#o+1]=string.format("out(produced) %s %.3f MW",n,st.get_flow_count{name=n,category="output",precision_index=P.one_minute,count=false}*60/1e6) end
local m=s.find_entities_filtered{name="bob-assembling-machine-6",position={101+3.5,-17+31.5},radius=0.4}
rcon.print(table.concat(o,"\n"))
local e=s.find_entities_filtered{name="bob-assembling-machine-6"} for _,x in pairs(e) do if x.unit_number==18014 then rcon.print("18014 at bp "..(x.position.x-101)..","..(x.position.y+17).." energy "..x.energy) end end
