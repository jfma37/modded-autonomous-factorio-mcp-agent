"""Shared helpers: harness list, blueprint loading, game queries."""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from rc import conn, lua

V2 = os.path.join(HERE, "..", "..")
# key -> (file stem relative to v2, top-left corner in the world)
HARNESS = {
    "8": ("gen/slice8_harness", (400, 400)),
    "pack": ("handover/pack_harness", (460, 400)),
    "1b": ("gen/cable_slice_1b_harness", (600, 400)),
    "1a": ("gen/cable_slice_slice_harness", (680, 400)),
    "2": ("gen/solder_slice_harness", (400, 460)),
    "4": ("gen/slice4_harness", (500, 460)),
    "7": ("gen/slice7_harness", (690, 460)),
    "5": ("gen/slice5_harness", (400, 520)),
    "6": ("gen/slice6_harness", (400, 580)),
}


def bp_string(key):
    return open(os.path.join(V2, HARNESS[key][0] + ".txt")).read().strip()


def bp_json(key):
    j = json.load(open(os.path.join(V2, HARNESS[key][0] + ".json")))
    return j.get("blueprint", j)


def extent(key):
    E = bp_json(key)["entities"]
    xs = [e["position"]["x"] for e in E]; ys = [e["position"]["y"] for e in E]
    return min(xs), min(ys), max(xs), max(ys)


def area_lua(key, corner=None, pad=3):
    x0, y0, x1, y1 = extent(key)
    cx, cy = corner or HARNESS[key][1]
    return "{{%f,%f},{%f,%f}}" % (cx - pad, cy - pad, cx + (x1 - x0) + pad, cy + (y1 - y0) + pad)


def centre(key, corner=None):
    x0, y0, x1, y1 = extent(key)
    cx, cy = corner or HARNESS[key][1]
    return cx + (x1 - x0) / 2, cy + (y1 - y0) / 2


def import_blueprint(r, key, corner=None, method="revive"):
    """method 'revive' = as slice 3 (build_blueprint raise_built + revive raise_revive);
    method 'bridge' = the tesi-bridge import_blueprint action."""
    x, y = centre(key, corner)
    bp = bp_string(key)
    if method == "bridge":
        return r.call("import_blueprint", bp, x, y)
    code = '''
local s=game.surfaces.nauvis
s.request_to_generate_chunks({%f,%f},10) s.force_generate_chunk_requests()
local inv=game.create_inventory(1) local st=inv[1] st.set_stack{name="blueprint"}
local rc=st.import_stack("%s")
if rc~=0 then rcon.print("import code "..rc) return end
local gh=st.build_blueprint{surface=s,force=game.forces.player,position={%f,%f},build_mode=defines.build_mode.forced,raise_built=true}
local n,rev=#gh,0
for _,g in pairs(gh) do if g.valid and g.type=="entity-ghost" then local _,e=g.revive{raise_revive=true} if e then rev=rev+1 end end end
inv.destroy()
rcon.print("ghosts "..n.." revived "..rev)
''' % (x, y, bp, x, y)
    return lua(r, code)


def pole_report(r, area):
    return json.loads(lua(r, '''local s=game.surfaces.nauvis local n,w,p={},0,0
for _,e in pairs(s.find_entities_filtered{area=%s,type="electric-pole"}) do p=p+1
 n[e.electric_network_id]=(n[e.electric_network_id] or 0)+1
 local c=e.get_wire_connector(defines.wire_connector_id.pole_copper,false)
 if c then w=w+c.connection_count end end
local k=0 local sizes={} for _,v in pairs(n) do k=k+1 sizes[#sizes+1]=v end
local lo=0 local hid=#s.find_entities_filtered{area=%s,name="ee-infinity-loader-chest"}
local ld=#s.find_entities_filtered{area=%s,name="ee-infinity-loader"}
rcon.print(helpers.table_to_json({poles=p,networks=k,sizes=sizes,wires=w/2,infinity_loaders=ld,hidden_chests=hid}))''' % (area, area, area)))
