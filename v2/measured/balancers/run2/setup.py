"""Steps 2-4: clear the v2 surface, generate chunks, import final.txt at blueprint = world coordinates."""
raise SystemExit("record of a past run: this script clears all of Nauvis without checking the world. Use v2/assembly/game/ (factory) or v2/stage2/game/ (stage 2).")
from common import *

r = connect()
rec = {"started": time.strftime("%Y-%m-%d %H:%M:%S"), "blueprint": "v2/assembly/final.txt as committed (a55cdaa, md5 bba604b39f80ea5a08c49de2aa529430)",
       "backup": "factorio-testworld-v2-before-run-balancers-2 + backup-2026-12-18-before-run-balancers-2.zip"}

lua(r, "game.tick_paused=true game.speed=1")
COUNT = """local t={} for _,s in pairs(game.surfaces) do local c={} for _,e in pairs(s.find_entities()) do c[e.name]=(c[e.name] or 0)+1 end t[s.name]=c end
rcon.print(helpers.table_to_json(t))"""
rec["before"] = luaj(r, COUNT)
rec["tick_start"] = int(lua(r, "rcon.print(game.tick)"))

CLEAR = """local s=game.surfaces.nauvis local failed={}
for pass=1,3 do for _,e in pairs(s.find_entities()) do if e.valid and e.type~="character" then
 local n,p=e.name,e.position local ok=e.destroy{raise_destroy=true} if pass==3 and not ok then failed[#failed+1]={name=n,x=p.x,y=p.y} end end end end
local c={} for _,e in pairs(s.find_entities()) do c[e.name]=(c[e.name] or 0)+1 end
rcon.print(helpers.table_to_json({left=c,failed=failed}))"""
rec["clear"] = luaj(r, CLEAR)
print("clear:", json.dumps(rec["clear"])[:500])

# chunks x -100..370, y -30..480
lua(r, """local s=game.surfaces.nauvis for cx=-4,11 do for cy=-1,15 do s.request_to_generate_chunks({cx*32+16,cy*32+16},0) end end
s.force_generate_chunk_requests()""")
AREA = "{{-100,-30},{370,480}}"
rec["after_chunkgen"] = luaj(r, CLEAR)
# stage 2 left 60 water tiles (offshore pump ponds) at (4..23, 241..242) and (22..74, 460..461): back to the world's floor tile
rec["water_tiles_replaced"] = int(lua(r, """local s=game.surfaces.nauvis local w=s.find_tiles_filtered{area=%s,name='water'} local t={}
for _,k in pairs(w) do t[#t+1]={name='lab-dark-1',position=k.position} end s.set_tiles(t) rcon.print(#t)""" % "{{-100,-30},{370,480}}"))
rec["ground"] = luaj(r, """local s=game.surfaces.nauvis local a=%s local t={}
for _,n in pairs(s.find_tiles_filtered{area=a}) do t[n.name]=(t[n.name] or 0)+1 end
rcon.print(helpers.table_to_json({tiles=t,water=s.count_tiles_filtered{area=a,collision_mask="water_tile"},
 cliffs=#s.find_entities_filtered{area=a,type="cliff"},resources=#s.find_entities_filtered{area=a,type="resource"},
 entities=#s.find_entities_filtered{area=a}}))""" % AREA)
print("ground:", rec["ground"])
assert rec["ground"]["water"] == 0 and rec["ground"]["cliffs"] == 0 and rec["ground"]["resources"] == 0, "area not buildable"

# blueprint string in pieces (RCON packets)
bp = open(os.path.join(V2, "assembly", "final.txt")).read().strip()  # as committed, no corrected copy
lua(r, "storage.tmp_bp={}")
for i in range(0, len(bp), 3500):
    lua(r, "storage.tmp_bp[#storage.tmp_bp+1]='%s'" % bp[i:i + 3500])
assert int(lua(r, "rcon.print(#table.concat(storage.tmp_bp))")) == len(bp)

E = blueprint()["entities"]
min_x = min(e["position"]["x"] for e in E)
min_y = min(e["position"]["y"] for e in E)
BUILD = """local s=game.surfaces.nauvis local inv=game.create_inventory(1) local st=inv[1] st.set_stack{name="blueprint"}
local rc=st.import_stack(table.concat(storage.tmp_bp)) if rc~=0 then rcon.print('{"code":'..rc..'}') return end
local n_bp=st.get_blueprint_entity_count() local gh=st.build_blueprint{surface=s,force=game.forces.player,position={%f,%f},build_mode=defines.build_mode.forced,raise_built=true}
storage.tmp_gh=gh inv.destroy()
local x,y=1e9,1e9 for _,g in pairs(gh) do if g.valid and g.type=="entity-ghost" then x=math.min(x,g.position.x) y=math.min(y,g.position.y) end end
rcon.print(helpers.table_to_json({code=0,ghosts=#gh,min_x=x,min_y=y}))"""
pos = [round((min(e['position']['x'] for e in E)+max(e['position']['x'] for e in E))/2), round((min(e['position']['y'] for e in E)+max(e['position']['y'] for e in E))/2)]
pos=[float(pos[0]),float(pos[1])]
for attempt in range(3):
    b = luaj(r, BUILD % tuple(pos))
    assert b["code"] == 0 and b["ghosts"] == len(E), b
    shift = [b["min_x"] - min_x, b["min_y"] - min_y]
    print("build at", pos, b, "shift", shift)
    rec.setdefault("build_attempts", []).append({"position": list(pos), "ghosts": b["ghosts"], "shift": shift})
    if shift == [0, 0]:
        break
    lua(r, "for _,g in pairs(storage.tmp_gh) do if g.valid then g.destroy() end end")
    pos = [pos[0] - shift[0], pos[1] - shift[1]]
assert shift == [0, 0], "could not place without shift"

revived, failed, i = 0, [], 1
while i <= b["ghosts"]:
    o = luaj(r, """local n,f=0,{} for i=%d,math.min(%d,#storage.tmp_gh) do local g=storage.tmp_gh[i]
 if g and g.valid and g.type=="entity-ghost" then local name,p=g.ghost_name,g.position local _,e=g.revive{raise_revive=true}
 if e then n=n+1 else f[#f+1]={name=name,x=p.x,y=p.y} end end end rcon.print(helpers.table_to_json({n=n,f=f}))""" % (i, i + 1999))
    revived += o["n"]
    failed += list(o["f"]) if isinstance(o["f"], list) else []
    i += 2000
    print("revived", revived, "failed", len(failed), flush=True)
lua(r, "storage.tmp_gh=nil storage.tmp_bp=nil")
rec["import"] = {"method": "build_blueprint(forced, raise_built) + revive(raise_revive)", "position": pos, "shift": [0, 0],
                 "ghosts": b["ghosts"], "revived": revived, "failed": failed}
rec["after"] = luaj(r, COUNT)
rec["tick_end"] = int(lua(r, "rcon.print(game.tick)"))
dump("setup.json", rec)
print("total after:", sum(rec["after"]["nauvis"].values()))
