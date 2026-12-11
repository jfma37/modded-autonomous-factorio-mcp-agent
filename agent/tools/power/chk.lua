local s=game.surfaces.nauvis local o={} local A={{-640,-415},{-565,-340}}
local nets={} for _,e in pairs(s.find_entities_filtered{area=A,name="bob-substation-4"}) do nets[e.electric_network_id]=(nets[e.electric_network_id] or 0)+1 end
for k,v in pairs(nets) do o[#o+1]="net "..k.." subs "..v end
local nb,fw,fs,nf=0,0,0,0 local st={}
for k,v in pairs(defines.entity_status) do st[v]=k end
local hs={}
for _,b in pairs(s.find_entities_filtered{area=A,name="bob-boiler-5"}) do nb=nb+1 local c=b.get_fluid_contents() if (c.water or 0)>0 then fw=fw+1 end if (c.steam or 0)>0 then fs=fs+1 end local f=b.get_fuel_inventory() if f and not f.is_empty() then nf=nf+1 end local k=st[b.status] or "?" hs[k]=(hs[k] or 0)+1 end
o[#o+1]="boilers "..nb.." water "..fw.." steam "..fs.." fuel "..nf
for k,v in pairs(hs) do o[#o+1]="  boiler "..k.." "..v end
local ht={} local tw=0 for _,t in pairs(s.find_entities_filtered{area=A,name="bob-steam-turbine-3"}) do local k=st[t.status] or "?" ht[k]=(ht[k] or 0)+1 if (t.get_fluid_contents().steam or 0)>0 then tw=tw+1 end end
for k,v in pairs(ht) do o[#o+1]="  turbine "..k.." "..v end o[#o+1]="turbines with steam "..tw
local pp=0 for _,p in pairs(s.find_entities_filtered{area=A,name="offshore-pump"}) do if p.status==defines.entity_status.working then pp=pp+1 end end o[#o+1]="offshore pumps working "..pp
local hi={} for _,i in pairs(s.find_entities_filtered{area=A,name="fast-inserter"}) do local k=st[i.status] or "?" hi[k]=(hi[k] or 0)+1 end for k,v in pairs(hi) do o[#o+1]="  inserter "..k.." "..v end
rcon.print(table.concat(o,"\n"))
