import sys,os; sys.path.insert(0,'.')
from rc import rc
area=sys.argv[1] if len(sys.argv)>1 else '{{280,-80},{700,480}}'
out=sys.argv[2] if len(sys.argv)>2 else 'comp.txt'
r=rc()
code='''local s=game.surfaces.nauvis local L={}
for _,e in pairs(s.find_entities_filtered{area=%s}) do
 local t=e.type local x="" local pu,dr,rc,md,fl="","","","",""
 if t=="underground-belt" then x=e.belt_to_ground_type end
 if t=="splitter" then x=(e.splitter_input_priority or "").."/"..(e.splitter_output_priority or "").."/"..(e.splitter_filter and e.splitter_filter.name or "") end
 if t=="inserter" then pu=e.pickup_position.x..","..e.pickup_position.y dr=e.drop_position.x..","..e.drop_position.y
   local tg=e.pickup_target if tg then fl=tg.name end fl=fl..">" tg=e.drop_target if tg then fl=fl..tg.name end end
 if t=="assembling-machine" or t=="furnace" then local r_=e.get_recipe() rc=r_ and r_.name or "" local mi=e.get_module_inventory() if mi then for _,it in pairs(mi.get_contents()) do md=md..it.name.."x"..it.count.." " end end end
 L[#L+1]=e.name.."|"..t.."|"..e.position.x.."|"..e.position.y.."|"..e.direction.."|"..x.."|"..pu.."|"..dr.."|"..rc.."|"..md.."|"..fl.."|"..e.unit_number
end
helpers.write_file("%s",table.concat(L,"\\n"),false) rcon.print(#L)'''%(area,out)
print(r.run('/sc '+code.replace('\n',' ')))

import shutil,pathlib
shutil.copy(pathlib.Path(__file__).resolve().parents[3]/'factorio-test'/'script-output'/out, out)
