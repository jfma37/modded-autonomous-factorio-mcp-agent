"""One-drill test (about 3 game minutes): why do coal drills give 6.7 /s instead of 37.5 /s?
Builds 6 isolated test drills east of the stage 2 area (x 700 to 760), each on its own 5x5 patch, powered by an infinity accumulator, output into a steel chest
that is emptied every 60 ticks. Variants: resource amount 8000 (as in stage 2), 60000, 300000, 3000000; 8 modules; 8000 with 0 modules and with 4 modules.
Needs the v2 server running with the stage2-1 world (or any v2 world). Removes its own entities at the end."""
from common import *

r = connect()
lua(r, "game.tick_paused=true game.speed=1")
info = luaj(r, """local p=prototypes.entity['bob-mining-drill-4'] local rp=prototypes.entity['creative-mod_infinite-coal']
rcon.print(helpers.table_to_json({mining_speed=p.mining_speed, radius=p.get_mining_drill_radius(), modules=p.module_inventory_size,
 energy_usage=p.get_max_energy_usage and p.get_max_energy_usage() or 0,
 infinite=rp.infinite_resource,minimum=rp.minimum_resource_amount,normal=rp.normal_resource_amount,depletion=rp.infinite_depletion_resource_amount,
 mining_time=rp.mineable_properties.mining_time,products=rp.mineable_properties.products}))""")
print("prototypes:", info)
VARIANTS = [("amount8000_8mod", 8000, 8), ("amount60000_8mod", 60000, 8), ("amount300000_8mod", 300000, 8), ("amount3000000_8mod", 3000000, 8),
            ("amount8000_0mod", 8000, 0), ("amount8000_4mod", 8000, 4)]
lua(r, "storage.dt={}")
for i, (name, amount, mods) in enumerate(VARIANTS):
    x0, y0 = 700 + 10 * i, 20
    print(name, lua(r, """local s=game.surfaces.nauvis local f=game.forces.player
s.request_to_generate_chunks({%d,%d},1) s.force_generate_chunk_requests()
for x=%d,%d do for y=%d,%d do s.create_entity{name='creative-mod_infinite-coal',position={x+0.5,y+0.5},amount=%d,force='neutral'} end end
local d=s.create_entity{name='bob-mining-drill-4',position={%f,%f},direction=defines.direction.north,force=f}
local c=s.create_entity{name='steel-chest',position=d.drop_position,force=f}
local a=s.create_entity{name='ee-infinity-accumulator-primary-output',position={%f,%f},force=f}
a.electric_buffer_size=1e9 a.power_production=1e8 a.power_usage=0 a.energy=1e9
local pole=s.create_entity{name='bob-medium-electric-pole-4',position={%f,%f},force=f}
if %d>0 then d.get_module_inventory().insert{name='ee-super-speed-module',count=%d} end
storage.dt[%d]={d=d,c=c,name=%r}
rcon.print(helpers.table_to_json({drill=d.valid,chest=c.valid,acc=a and a.valid,pole=pole and pole.valid,out=d.drop_position}))""" % (
        x0, y0, x0 - 2, x0 + 2, y0 - 2, y0 + 2, amount, x0 + 0.5, y0 + 0.5, x0 + 3.5, y0 + 0.5, x0 + 2.5, y0 + 3.5, mods, mods, i + 1, name)))
print("built", len(VARIANTS), "drills")
res = {}
for secs in range(1, 5):
    step_ticks(r, 60)
rows = luaj(r, """local o={} for i,t in ipairs(storage.dt) do t.c.get_inventory(defines.inventory.chest).clear() o[i]=1 end rcon.print(helpers.table_to_json(o))""")
lua(r, "storage.dt_n={}")
SECS = 60
for s_ in range(SECS):
    step_ticks(r, 60)
    lua(r, """for i,t in ipairs(storage.dt) do storage.dt_n[i]=(storage.dt_n[i] or 0)+t.c.get_inventory(defines.inventory.chest).get_item_count('coal') t.c.get_inventory(defines.inventory.chest).clear() end""")
final = luaj(r, """local o={} for i,t in ipairs(storage.dt) do local d=t.d o[#o+1]={name=t.name,coal_in_%d_s=storage.dt_n[i] or 0,status=tostring(d.status),
 speed_bonus=d.speed_bonus,effects=d.effects,mining_target=d.mining_target and d.mining_target.name,target_amount=d.mining_target and d.mining_target.amount,
 modules=d.get_module_inventory().get_item_count('ee-super-speed-module')} end rcon.print(helpers.table_to_json(o))""".replace("%d_s", "60_s"))
for f in final:
    f["items_per_s"] = round(f.get("coal_in_60_s", 0) / SECS, 2)
    print(f)
dump("drill_test.json", {"prototypes": info, "results": final})
lua(r, """for _,t in ipairs(storage.dt) do local s=t.d.surface local a=t.d.position for _,e in pairs(s.find_entities{{a.x-6,a.y-6},{a.x+6,a.y+6}}) do if e.type~='character' then e.destroy() end end end storage.dt=nil storage.dt_n=nil""")
print("test entities removed")
