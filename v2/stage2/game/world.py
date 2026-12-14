"""Steps 1-5 of stage2-setup.md: chunks, terrain check, clear the surface, paint ore, crude oil and water.
Run only after the save `factorio-testworld-v2-before-stage2` exists (the script asks the server for nothing about saves; check by hand)."""
from common import *

r = connect()
setup = load("final_s2_setup.json")
rec = {"started": time.strftime("%Y-%m-%d %H:%M:%S")}
(x0, y0), (x1, y1) = AREA
lua(r, "game.tick_paused=true game.speed=1")
rec["before"] = luaj(r, COUNT)

CLEAR = """local s=game.surfaces.nauvis local failed={}
for pass=1,3 do for _,e in pairs(s.find_entities()) do if e.valid and e.type~="character" and e.type~="resource" then
 local n,p=e.name,e.position local ok=e.destroy{raise_destroy=true} if pass==3 and not ok then failed[#failed+1]={name=n,x=p.x,y=p.y} end end end end
local c={} for _,e in pairs(s.find_entities()) do if e.type~="character" then c[e.name]=(c[e.name] or 0)+1 end end
rcon.print(helpers.table_to_json({left=c,failed=failed}))"""
rec["clear"] = luaj(r, CLEAR)
# leftovers of an earlier stage 2 paint: remove infinite ore and crude oil in the area (water tiles must come from a clean save)
lua(r, """local s=game.surfaces.nauvis for _,e in pairs(s.find_entities_filtered{area={{%d,%d},{%d,%d}},type='resource'}) do e.destroy() end""" % (x0, y0, x1, y1))
print("clear:", json.dumps(rec["clear"])[:400])

lua(r, """local s=game.surfaces.nauvis for cx=%d,%d do for cy=%d,%d do s.request_to_generate_chunks({cx*32+16,cy*32+16},0) end end
s.force_generate_chunk_requests()""" % (x0 // 32, x1 // 32, y0 // 32, y1 // 32))
rec["ground"] = luaj(r, """local s=game.surfaces.nauvis local a={{%d,%d},{%d,%d}}
rcon.print(helpers.table_to_json({water=s.count_tiles_filtered{area=a,collision_mask="water_tile"},
 cliffs=#s.find_entities_filtered{area=a,type="cliff"},trees=#s.find_entities_filtered{area=a,type="tree"},
 resources=#s.find_entities_filtered{area=a,type="resource"},entities=#s.find_entities_filtered{area=a}}))""" % (x0, y0, x1, y1))
print("ground:", rec["ground"])
bad = {k: v for k, v in rec["ground"].items() if k != "entities" and v}
if bad:
    sys.exit("terrain is not clean (the scenario is expected to be flat and empty): %s" % bad)

# areas are half-open [x0, y0, x1, y1): tiles x0..x1-1, y0..y1-1
lua(r, "storage.paint=0")
for res in setup["resources"]:
    a = res["area"]
    # prototype name check, then one entity per tile
    n = luaj(r, """if not prototypes.entity[%r] then rcon.print('{"n":-1}') return end local s=game.surfaces.nauvis local n=0
for x=%d,%d do for y=%d,%d do if s.create_entity{name=%r,position={x+0.5,y+0.5},amount=%d,force='neutral'} then n=n+1 end end end
rcon.print(helpers.table_to_json({n=n}))""" % (res["name"], a[0], a[2] - 1, a[1], a[3] - 1, res["name"], res["amount"]))["n"]
    assert n == (a[2] - a[0]) * (a[3] - a[1]), (res["name"], n)
    print("ore", res["name"], n, "tiles")
rec["ore_tiles"] = {r_["name"]: (r_["area"][2] - r_["area"][0]) * (r_["area"][3] - r_["area"][1]) for r_ in setup["resources"]}
for c in setup["crude_oil"]:
    p = c["position"]
    ok = luaj(r, "local e=game.surfaces.nauvis.create_entity{name='crude-oil',position={%f,%f},amount=%d,force='neutral'} rcon.print(helpers.table_to_json({ok=e~=nil}))" % (p[0], p[1], c["amount"]))["ok"]
    assert ok, c
for w in setup["water"]:
    a = w["area"]
    lua(r, """local t={} for x=%d,%d do for y=%d,%d do t[#t+1]={name='water',position={x,y}} end end game.surfaces.nauvis.set_tiles(t)""" % (a[0], a[2] - 1, a[1], a[3] - 1))
rec["water_tiles"] = luaj(r, """local s=game.surfaces.nauvis rcon.print(helpers.table_to_json({n=s.count_tiles_filtered{area={{%d,%d},{%d,%d}},collision_mask="water_tile"}}))""" % (x0, y0, x1, y1))
rec["expected_water_tiles"] = sum((w["area"][2] - w["area"][0]) * (w["area"][3] - w["area"][1]) for w in setup["water"])
rec["after"] = luaj(r, COUNT)
dump("world.json", rec)
print("water tiles", rec["water_tiles"], "expected", rec["expected_water_tiles"], "| surface cleared and painted")
