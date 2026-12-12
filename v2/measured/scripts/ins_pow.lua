local sub=game.surfaces.nauvis.find_entity("ee-super-substation",{196,196}) local st=sub.electric_network_statistics
local P=defines.flow_precision_index local o={}
for _,cat in ipairs({"input","output"}) do local counts=(cat=="input") and st.input_counts or st.output_counts
for n,_ in pairs(counts) do local v=st.get_flow_count{name=n,category=cat,precision_index=P.one_minute,count=false} o[#o+1]=cat..":"..n.."="..string.format("%.1f kW",v*60/1e3) end end
table.sort(o) rcon.print(game.tick.." net="..sub.electric_network_id.."\n"..table.concat(o,"\n"))
