"""Step 1: verified backup, chunks, terrain check, clear the factory's area.
Nothing is changed unless the server is identified as the v2 test world (common.connect) and a new backup save was written and read back, and nothing
is cleared if the area holds cliffs or water. Everything on the surface is measured, so entities or ore outside the area stop the script as well:
--wipe-surface clears all of Nauvis. --replace-water turns water left by a stage 2 test back into the world's floor tile."""
import argparse
from common import *
from placing import CLEAR

ap = argparse.ArgumentParser(description="Prepare the v2 world for the factory-only test")
ap.add_argument("--wipe-surface", action="store_true", help="clear every entity and ore on Nauvis, not only those inside the factory area")
ap.add_argument("--replace-water", action="store_true", help="replace water tiles inside the area with lab-dark-1")
args = ap.parse_args()

r = connect()
rec = {"started": time.strftime("%Y-%m-%d %H:%M:%S"), "wipe_surface": args.wipe_surface, "replace_water": args.replace_water}
(x0, y0), (x1, y1) = AREA
box = "{{%d,%d},{%d,%d}}" % (x0, y0, x1, y1)
rec["backup"] = str(backup_world(r))  # before anything changes
print("backup:", rec["backup"])
lua(r, "game.tick_paused=true game.speed=1")
rec["before"] = luaj(r, COUNT)
lua(r, """local s=game.surfaces.nauvis for cx=%d,%d do for cy=%d,%d do s.request_to_generate_chunks({cx*32+16,cy*32+16},0) end end
s.force_generate_chunk_requests()""" % (x0 // 32, x1 // 32, y0 // 32, y1 // 32))

TERRAIN = """local s=game.surfaces.nauvis local a=%s
rcon.print(helpers.table_to_json({water=s.count_tiles_filtered{area=a,collision_mask="water_tile"},cliffs=#s.find_entities_filtered{area=a,type="cliff"}}))""" % box
rec["preflight"] = luaj(r, TERRAIN)
if rec["preflight"]["cliffs"] or (rec["preflight"]["water"] and not args.replace_water):
    sys.exit("terrain preflight failed, nothing was cleared: %s" % rec["preflight"])
inside = "p.x>=%d and p.x<%d and p.y>=%d and p.y<%d" % (x0, x1, y0, y1)
if not args.wipe_surface:
    left = int(lua(r, """local n=0 for _,e in pairs(game.surfaces.nauvis.find_entities()) do local p=e.position
if e.type~="character" and not (%s) then n=n+1 end end rcon.print(n)""" % inside))
    if left:
        sys.exit("%d entities outside the factory area would be measured too, nothing was cleared: load a clean save or use --wipe-surface" % left)

accept = "true" if args.wipe_surface else inside
rec["clear"] = luaj(r, CLEAR % accept)
lua(r, """local function inside(p) return %s end for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{type='resource'}) do if inside(e.position) then e.destroy() end end""" % accept)
if rec["preflight"]["water"]:
    rec["water_tiles_replaced"] = int(lua(r, """local s=game.surfaces.nauvis local t={}
for _,k in pairs(s.find_tiles_filtered{area=%s,collision_mask='water_tile'}) do t[#t+1]={name='lab-dark-1',position=k.position} end s.set_tiles(t) rcon.print(#t)""" % box))
rec["ground"] = luaj(r, TERRAIN)
rec["after"] = luaj(r, COUNT)
dump("world.json", rec)
if any(rec["ground"].values()) or rec["clear"]["failed"]:
    sys.exit("the area is not buildable: %s, not removed: %s" % (rec["ground"], rec["clear"]["failed"]))
print("factory area cleared:", rec["after"])
