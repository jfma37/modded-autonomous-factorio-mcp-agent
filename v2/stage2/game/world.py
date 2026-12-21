"""Steps 1-5 of stage2-setup.md: verified backup, chunks, terrain preflight, clear the stage 2 area, paint ore, crude oil and water.
Nothing is cleared unless the server is identified as the v2 test world (common.connect), a new backup save was written and read back, and the
area has no water, cliffs or trees. Only entities inside common.AREA are cleared; --wipe-surface clears all of Nauvis."""
import argparse
from common import *

ap = argparse.ArgumentParser(description="Prepare the v2 world for stage 2")
ap.add_argument("--wipe-surface", action="store_true", help="clear every entity on Nauvis, not only those inside the stage 2 area")
args = ap.parse_args()

r = connect()
setup = load("final_s2_setup.json")
rec = {"started": time.strftime("%Y-%m-%d %H:%M:%S"), "wipe_surface": args.wipe_surface}
(x0, y0), (x1, y1) = AREA
rec["backup"] = str(backup_world(r))  # before anything changes (and before pausing, so the save is written)
print("backup:", rec["backup"])
lua(r, "game.tick_paused=true game.speed=1")
rec["before"] = luaj(r, COUNT)

lua(r, """local s=game.surfaces.nauvis for cx=%d,%d do for cy=%d,%d do s.request_to_generate_chunks({cx*32+16,cy*32+16},0) end end
s.force_generate_chunk_requests()""" % (x0 // 32, x1 // 32, y0 // 32, y1 // 32))
# clearing cannot remove water, and cliffs or trees mean this is not the flat empty scenario: check all three while nothing is destroyed yet
rec["preflight"] = luaj(r, """local s=game.surfaces.nauvis local a={{%d,%d},{%d,%d}}
rcon.print(helpers.table_to_json({water=s.count_tiles_filtered{area=a,collision_mask="water_tile"},
 cliffs=#s.find_entities_filtered{area=a,type="cliff"},trees=#s.find_entities_filtered{area=a,type="tree"}}))""" % (x0, y0, x1, y1))
if any(rec["preflight"].values()):
    sys.exit("terrain preflight failed, nothing was cleared: %s" % rec["preflight"])

inside = "p.x>=%d and p.x<%d and p.y>=%d and p.y<%d" % (x0, x1, y0, y1)
if not args.wipe_surface:
    rec["left_outside_area"] = int(lua(r, """local n=0 for _,e in pairs(game.surfaces.nauvis.find_entities()) do local p=e.position
if e.type~="character" and e.type~="resource" and not (%s) then n=n+1 end end rcon.print(n)""" % inside))
    if rec["left_outside_area"]:
        print("WARNING:", rec["left_outside_area"], "entities outside the stage 2 area are left alone (--wipe-surface removes them)")

CLEAR = """local s=game.surfaces.nauvis local failed={}
local function inside(p) return %s end
for pass=1,3 do for _,e in pairs(s.find_entities()) do if e.valid and e.type~="character" and e.type~="resource" and inside(e.position) then
 local n,p=e.name,e.position local ok=e.destroy{raise_destroy=true} if pass==3 and not ok then failed[#failed+1]={name=n,x=p.x,y=p.y} end end end end
local c={} for _,e in pairs(s.find_entities()) do if e.type~="character" and inside(e.position) then c[e.name]=(c[e.name] or 0)+1 end end
rcon.print(helpers.table_to_json({left=c,failed=failed}))"""
rec["clear"] = luaj(r, CLEAR % ("true" if args.wipe_surface else inside))
# leftovers of an earlier stage 2 paint: remove infinite ore and crude oil in the area (water tiles must come from a clean save)
lua(r, """local s=game.surfaces.nauvis for _,e in pairs(s.find_entities_filtered{area={{%d,%d},{%d,%d}},type='resource'}) do e.destroy() end""" % (x0, y0, x1, y1))
print("clear:", json.dumps(rec["clear"])[:400])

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
