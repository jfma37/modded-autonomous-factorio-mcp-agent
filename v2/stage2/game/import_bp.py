"""Import final_s2.txt at blueprint = world coordinates, revive ghosts, fill modules, check wires and drill coverage."""
from common import *
from mcp_server.rcon import lua_str
from tesi.provenance import blueprint_digest, git_commit

r = connect()
rec = {"started": time.strftime("%Y-%m-%d %H:%M:%S"), "blueprint": "v2/stage2/final_s2.txt"}
lua(r, "game.tick_paused=true game.speed=1 storage.tesi_provenance=nil")
rec["tick_start"] = int(lua(r, "rcon.print(game.tick)"))
bp = open(os.path.join(S2, "final_s2.txt")).read().strip()
lua(r, "storage.tmp_bp={}")
for i in range(0, len(bp), 3500):
    lua(r, "storage.tmp_bp[#storage.tmp_bp+1]=%s" % lua_str(bp[i:i + 3500]))
assert int(lua(r, "rcon.print(#table.concat(storage.tmp_bp))")) == len(bp)

E = blueprint()["entities"]
min_x = min(e["position"]["x"] for e in E)
min_y = min(e["position"]["y"] for e in E)
BUILD = """local s=game.surfaces.nauvis local inv=game.create_inventory(1) local st=inv[1] st.set_stack{name="blueprint"}
local rc=st.import_stack(table.concat(storage.tmp_bp)) if rc~=0 then rcon.print('{"code":'..rc..'}') return end
local gh=st.build_blueprint{surface=s,force=game.forces.player,position={%f,%f},build_mode=defines.build_mode.forced,raise_built=true}
storage.tmp_gh=gh inv.destroy()
local x,y=1e9,1e9 for _,g in pairs(gh) do if g.valid and g.type=="entity-ghost" then x=math.min(x,g.position.x) y=math.min(y,g.position.y) end end
rcon.print(helpers.table_to_json({code=0,ghosts=#gh,min_x=x,min_y=y}))"""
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
    dump("import.json", rec)
    sys.exit("import failed: %d of %d entities revived, %d ghost revivals failed (listed in %s). Setup aborted: load the save from before the import, fix the cause and import again."
             % (revived, len(E), len(failed), os.path.join(OUT, "import.json")))
# what was built, kept inside the world so that it travels with the save; run.py copies it into run.json and the export checks it
rec["provenance"] = {"blueprint": rec["blueprint"], "blueprint_sha256": blueprint_digest(os.path.join(S2, "final_s2.txt")), "git_commit": git_commit(ROOT),
                     "mod_manifest": luaj(r, "rcon.print(helpers.table_to_json(script.active_mods))"), "recorded": "at import, " + rec["started"]}
lua(r, "storage.tesi_provenance=helpers.json_to_table(%s)" % lua_str(json.dumps(rec["provenance"])))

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
