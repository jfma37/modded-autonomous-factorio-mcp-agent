"""Import the stage 2 blueprint (common.DESIGN) at blueprint = world coordinates, revive ghosts, fill modules, check wires and drill coverage."""
import common
from common import *
from mcp_server.rcon import lua_str
from placing import place

r = connect()
E = blueprint()["entities"]
rec = place(r, "v2/stage2/%s.txt" % DESIGN, E, common)

# recipes that Bob's mods leave locked (sulfur, sulfuric-acid): enable every recipe the design uses
rec["recipes_enabled"] = luaj(r, """local f=game.forces.player local o={} for _,n in pairs({%s}) do local rc=f.recipes[n] if rc and not rc.enabled then rc.enabled=true o[#o+1]=n end end
rcon.print(helpers.table_to_json(o))""" % ",".join(lua_str(n) for n in sorted({e["recipe"] for e in E if "recipe" in e} | ({"item-bob-sodium-hydroxide-incineration"} if any(e["name"] == "electric-incinerator" for e in E) else set()))))
print("recipes enabled:", rec["recipes_enabled"])

# modules: 8 in every drill, 5 in every pumpjack, 1 in every electric incinerator (sodium hydroxide overflow, 2026-12-18)
rec["modules"] = luaj(r, """local s=game.surfaces.nauvis local o={}
for name,k in pairs({['bob-mining-drill-4']=8,['bob-pumpjack-3']=5,['electric-incinerator']=1}) do local n,full=0,0
 for _,e in pairs(s.find_entities_filtered{name=name}) do n=n+1 local inv=e.get_module_inventory() inv.clear() inv.insert{name='ee-super-speed-module',count=k}
  if inv.get_item_count('ee-super-speed-module')==k then full=full+1 end end o[name]={entities=n,full=full,per=k} end
rcon.print(helpers.table_to_json(o))""")
print("modules:", rec["modules"])

# mining coverage: every tile of every drill's mining area holds a resource of one kind
rec["drill_coverage"] = luaj(r, """local s=game.surfaces.nauvis local bad={} local n=0
for _,e in pairs(s.find_entities_filtered{name='bob-mining-drill-4'}) do n=n+1 local rad=e.prototype.get_mining_drill_radius()
 local rs=s.find_entities_filtered{type='resource',area={{e.position.x-rad,e.position.y-rad},{e.position.x+rad,e.position.y+rad}}}
 local names={} for _,x in pairs(rs) do names[x.name]=true end local k=0 for _ in pairs(names) do k=k+1 end
 local want=math.floor(rad*2+0.5)^2 if #rs<want or k~=1 then bad[#bad+1]={x=e.position.x,y=e.position.y,resources=#rs,want=want,kinds=k} end end
rcon.print(helpers.table_to_json({drills=n,bad=bad}))""")
print("drill coverage:", rec["drill_coverage"]["drills"], "drills,", len(rec["drill_coverage"]["bad"]), "with a gap or mixed ore")
rec["offshore_pumps"] = luaj(r, """local o={} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{name='offshore-pump'}) do local k=tostring(e.status) o[k]=(o[k] or 0)+1 end rcon.print(helpers.table_to_json(o))""")
rec["tick_end"] = int(lua(r, "rcon.print(game.tick)"))
rec["after"] = luaj(r, COUNT)
dump("import.json", rec)
print("total after:", sum(rec["after"]["nauvis"].values()), "of", len(E))
