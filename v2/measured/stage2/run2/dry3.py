import sys
sys.path.insert(0, "v2/stage2/game")
from common import *
r = connect()
print(lua(r, """local s=game.surfaces.nauvis local n,dry=0,{}
for _,e in pairs(s.find_entities_filtered{type={'assembling-machine','furnace'}}) do local rc=e.get_recipe() if rc then for _,i in pairs(rc.ingredients) do if i.type=='fluid' then n=n+1 if e.get_fluid_count(i.name)<=0 then local k=rc.name..' / '..i.name dry[k]=(dry[k] or 0)+1 end end end end end
rcon.print(helpers.table_to_json({tick=game.tick,paused=game.tick_paused,fluid_inputs=n,dry=dry}))"""))
