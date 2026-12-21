local s=game.surfaces.nauvis local bad,n=0,0 local where={}
for _,e in pairs(s.find_entities_filtered{type={"assembling-machine","furnace","inserter","mining-drill","pump","lab","beacon","radar","lamp","rocket-silo","loader","loader-1x1"}}) do
 n=n+1 local st=e.status if st==defines.entity_status.low_power or st==defines.entity_status.no_power then bad=bad+1 if #where<5 then where[#where+1]=e.name.."@"..e.position.x..","..e.position.y end end end
local p=s.find_entities_filtered{name="bob-substation-4",area={{-640,-415},{-565,-340}},limit=1}[1]
local st=p.electric_network_statistics local fi=defines.flow_precision_index.five_seconds
local prod={} for k,_ in pairs(st.output_counts) do local v=st.get_flow_count{name=k,category="output",precision_index=fi,count=false}*60/1e6 if v>0.05 then prod[#prod+1]=k.."="..string.format("%.1fMW",v) end end
local c=0 for k,_ in pairs(st.input_counts) do c=c+st.get_flow_count{name=k,category="input",precision_index=fi,count=false} end
local eei=s.count_entities_filtered{type="electric-energy-interface"}
rcon.print(string.format("tick %d consumers %d low/no power %d %s | %s | consumption %.1f MW | energy interfaces %d",game.tick,n,bad,table.concat(where," "),table.concat(prod," "),c*60/1e6,eei))
