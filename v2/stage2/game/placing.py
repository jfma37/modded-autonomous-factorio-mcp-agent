"""Import a blueprint string at blueprint = world coordinates and revive it; shared by the stage 2 and the factory game scripts."""
import json, os, sys, time

from mcp_server.rcon import lua_str
from tesi.provenance import blueprint_digest, git_commit

# destroy everything on Nauvis that INSIDE accepts, three passes; reports what is left there
CLEAR = """local s=game.surfaces.nauvis local failed={}
local function inside(p) return %s end
for pass=1,3 do for _,e in pairs(s.find_entities()) do if e.valid and e.type~="character" and e.type~="resource" and inside(e.position) then
 local n,p=e.name,e.position local ok=e.destroy{raise_destroy=true} if pass==3 and not ok then failed[#failed+1]={name=n,x=p.x,y=p.y} end end end end
local c={} for _,e in pairs(s.find_entities()) do if e.type~="character" and inside(e.position) then c[e.name]=(c[e.name] or 0)+1 end end
rcon.print(helpers.table_to_json({left=c,failed=failed}))"""

BUILD = """local s=game.surfaces.nauvis local inv=game.create_inventory(1) local st=inv[1] st.set_stack{name="blueprint"}
local rc=st.import_stack(table.concat(storage.tmp_bp)) if rc~=0 then rcon.print('{"code":'..rc..'}') return end
local gh=st.build_blueprint{surface=s,force=game.forces.player,position={%f,%f},build_mode=defines.build_mode.forced,raise_built=true}
storage.tmp_gh=gh inv.destroy()
local x,y=1e9,1e9 for _,g in pairs(gh) do if g.valid and g.type=="entity-ghost" then x=math.min(x,g.position.x) y=math.min(y,g.position.y) end end
rcon.print(helpers.table_to_json({code=0,ghosts=#gh,min_x=x,min_y=y}))"""


def place(r, rel, E, g):
    """Import the blueprint string file `rel` (repository path), whose entities are E, into the paused world. g = the game scripts' common module
    (lua, luaj, dump, V2, OUT). Returns the import record with the origin of what was built. A partial build ends the script: it is not set up or measured."""
    lua, luaj = g.lua, g.luaj
    code = os.path.dirname(g.V2)  # the checkout these scripts run from; g.ROOT may be another one (server, saves, password)
    txt = os.path.join(code, *rel.split("/"))
    rec = {"started": time.strftime("%Y-%m-%d %H:%M:%S"), "blueprint": rel}
    lua(r, "game.tick_paused=true game.speed=1 storage.tesi_provenance=nil")
    rec["tick_start"] = int(lua(r, "rcon.print(game.tick)"))
    bp = open(txt).read().strip()
    lua(r, "storage.tmp_bp={}")
    for i in range(0, len(bp), 3500):
        lua(r, "storage.tmp_bp[#storage.tmp_bp+1]=%s" % lua_str(bp[i:i + 3500]))
    assert int(lua(r, "rcon.print(#table.concat(storage.tmp_bp))")) == len(bp)

    min_x = min(e["position"]["x"] for e in E)
    min_y = min(e["position"]["y"] for e in E)
    # the string is anchored on its bounding box centre; start with the centre of the design and correct by the measured shift
    pos = [(min(e["position"]["x"] for e in E) + max(e["position"]["x"] for e in E)) / 2, (min(e["position"]["y"] for e in E) + max(e["position"]["y"] for e in E)) / 2]
    pos = [round(pos[0]), round(pos[1])]
    for attempt in range(3):
        b = luaj(r, BUILD % tuple(pos))
        assert b["code"] == 0, b
        shift = [b["min_x"] - min_x, b["min_y"] - min_y]
        print("build at", pos, b, "shift", shift, flush=True)
        rec.setdefault("build_attempts", []).append({"position": list(pos), "ghosts": b["ghosts"], "shift": shift})
        if shift == [0, 0]:
            break
        lua(r, "for _,g in pairs(storage.tmp_gh) do if g.valid then g.destroy() end end")
        pos = [pos[0] - shift[0], pos[1] - shift[1]]
    assert shift == [0, 0], "could not place without shift"
    assert b["ghosts"] == len(E), b  # checked after the shift correction: a shifted build loses the pumps off their water/oil

    revived, failed, i = 0, [], 1
    t0 = time.time()
    while i <= b["ghosts"]:
        o = luaj(r, """local n,f=0,{} for i=%d,math.min(%d,#storage.tmp_gh) do local g=storage.tmp_gh[i]
 if g and g.valid and g.type=="entity-ghost" then local name,p=g.ghost_name,g.position local _,e=g.revive{raise_revive=true}
 if e then n=n+1 else f[#f+1]={name=name,x=p.x,y=p.y} end end end rcon.print(helpers.table_to_json({n=n,f=f}))""" % (i, i + 1999))
        revived += o["n"]
        failed += list(o["f"]) if isinstance(o["f"], list) else []
        i += 2000
        print("revived", revived, "failed", len(failed), "%.0f s" % (time.time() - t0), flush=True)
    lua(r, "storage.tmp_gh=nil storage.tmp_bp=nil")
    rec["import"] = {"ghosts": b["ghosts"], "revived": revived, "failed": failed, "seconds": round(time.time() - t0)}
    if failed or revived != len(E):  # a partial build is not set up or measured
        g.dump("import.json", rec)
        sys.exit("import failed: %d of %d entities revived, %d ghost revivals failed (listed in %s). Setup aborted: load the save from before the import, fix the cause and import again."
                 % (revived, len(E), len(failed), os.path.join(g.OUT, "import.json")))
    # what was built, kept inside the world so that it travels with the save; run.py copies it into run.json and the export checks it
    rec["provenance"] = {"blueprint": rec["blueprint"], "blueprint_sha256": blueprint_digest(txt), "git_commit": git_commit(code),
                         "mod_manifest": luaj(r, "rcon.print(helpers.table_to_json(script.active_mods))"), "recorded": "at import, " + rec["started"]}
    lua(r, "storage.tesi_provenance=helpers.json_to_table(%s)" % lua_str(json.dumps(rec["provenance"])))
    return rec
