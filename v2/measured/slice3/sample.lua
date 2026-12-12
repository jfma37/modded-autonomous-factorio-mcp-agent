local s=game.surfaces.nauvis
local o={tick=game.tick,m={},b={}}
local OX,OY=101,-17
for _,e in pairs(s.find_entities_filtered{name="bob-assembling-machine-6"}) do
  o.m[#o.m+1]={e.unit_number,e.status,e.products_finished,e.get_recipe().name=="bob-silicon-powder" and 1 or 0,e.position.x-OX,e.position.y-OY,e.crafting_progress}
end
-- product belts: columns (bp x) ; first tile y=first belt, last tile = loader y -1
local cols={0.5,12.5,13.5,25.5,26.5,38.5,39.5,51.5,52.5,64.5,65.5,77.5}
for _,cx in ipairs(cols) do
  local lo=s.find_entities_filtered{name="mdrn-ultimate-loader",position={cx+OX,33.5+OY},radius=0.4}[1]
  local last=s.find_entities_filtered{name="bob-ultimate-transport-belt",position={cx+OX,32.5+OY},radius=0.4}[1]
  local first=s.find_entities_filtered{name="bob-ultimate-transport-belt",position={cx+OX,0.5+OY},radius=0.4}[1]
  local tot1,tot2,n=0,0,0
  for _,b in pairs(s.find_entities_filtered{name="bob-ultimate-transport-belt",area={{cx+OX-0.4,OY},{cx+OX+0.4,34+OY}}}) do tot1=tot1+b.get_transport_line(1).get_item_count() tot2=tot2+b.get_transport_line(2).get_item_count() n=n+1 end
  o.b[#o.b+1]={cx,last.get_transport_line(1).get_item_count(),last.get_transport_line(2).get_item_count(),first.get_transport_line(1).get_item_count(),first.get_transport_line(2).get_item_count(),tot1,tot2,n,lo.status}
end
-- power
local sub=s.find_entities_filtered{name="bob-substation-4",position={93,-7},radius=0.5}[1]
local st=sub.electric_network_statistics local P=defines.flow_precision_index
local c={} local tot=0
for n,_ in pairs(st.output_counts) do local v=st.get_flow_count{name=n,category="output",precision_index=P.one_minute,count=false}*60/1e6 c[n]=v tot=tot+v end
local pr=0 for n,_ in pairs(st.input_counts) do pr=pr+st.get_flow_count{name=n,category="input",precision_index=P.one_minute,count=false}*60/1e6 end
o.pw={consumers=c,total=tot,produced=pr}
local ts={} for _,t in pairs(s.find_entities_filtered{name="bob-steam-turbine-3"}) do ts[t.status]=(ts[t.status] or 0)+1 end o.turb=ts
local coal=0 local bs={} for _,b in pairs(s.find_entities_filtered{name="bob-boiler-5"}) do coal=coal+b.get_fuel_inventory().get_item_count() bs[b.status]=(bs[b.status] or 0)+1 end o.coal=coal o.boil=bs
local ps=game.forces.player.get_item_production_statistics(s)
o.prod={wafer=ps.get_input_count("bob-silicon-wafer"),powder=ps.get_input_count("bob-silicon-powder")}
o.speed=game.speed
rcon.print(helpers.table_to_json(o))
