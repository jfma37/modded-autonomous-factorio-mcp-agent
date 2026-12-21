local s=game.surfaces.nauvis
local sub=s.find_entities_filtered{name="ee-super-substation",area={{280,-80},{700,480}},limit=1}[1]
local st=sub.electric_network_statistics local o={}
for n,v in pairs(st.input_counts) do o[#o+1]={n,st.get_flow_count{name=n,category="input",precision_index=defines.flow_precision_index.one_minute,count=false}} end
table.sort(o,function(a,b) return a[2]>b[2] end)
local t={} for i=1,math.min(40,#o) do t[#t+1]=o[i][1].."="..string.format("%.0f",o[i][2]) end
rcon.print(table.concat(t," "))
