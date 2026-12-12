"""Four variants of lane packer 5 side by side: import the harness, check fidelity, warm up 60 s, count both
lanes of each packed belt for five 60 s windows, record inserter status. Writes pack5_variants.json."""
import base64, collections, time, zlib
from common import *

CORNER = (570, 431)          # free ground below the packer 5 harness at (570, 412)
HARNESS["pack5v"] = ("handover/pack5_variants_harness", CORNER)
STEM = os.path.join(V2, "handover", "pack5_variants_harness")
bp = json.loads(zlib.decompress(base64.b64decode(bp_string("pack5v")[1:])))
json.dump(bp, open(STEM + ".json", "w"), indent=1)
bp = bp["blueprint"]
E = bp["entities"]
area = area_lua("pack5v", pad=2)
r = conn()


def built():
    out = lua(r, '''local s=game.surfaces.nauvis local o={}
for _,e in pairs(s.find_entities_filtered{area=%s}) do if e.type~="character" and e.name~="arithmetic-combinator" and e.name~="bob-substation-4" then
 local d={n=e.name,x=e.position.x,y=e.position.y,d=e.direction,t=e.type,u=e.unit_number}
 if e.type=="inserter" then d.pk={e.pickup_position.x-e.position.x,e.pickup_position.y-e.position.y} d.dp={e.drop_position.x-e.position.x,e.drop_position.y-e.position.y} end
 if e.type=="loader" or e.type=="loader-1x1" then d.lt=e.loader_type local f=e.get_filter(1) d.f1=type(f)=="table" and f.name or f local g=e.get_filter(2) d.f2=type(g)=="table" and g.name or g end
 if e.type=="electric-pole" then local c=e.get_wire_connector(defines.wire_connector_id.pole_copper,false) d.w={} if c then for _,k in pairs(c.connections) do d.w[#d.w+1]=k.target.owner.unit_number end end end
 o[#o+1]=d end end
rcon.print(helpers.table_to_json(o))''' % area)
    return json.loads(out) or []


if not built():
    print("import:", import_blueprint(r, "pack5v"))
B = list(built())

# fidelity
first = min((e for e in E if e["name"] == "mdrn-ultimate-loader"), key=lambda e: e["position"]["x"])["position"]
got = min((e for e in B if e["n"] == "mdrn-ultimate-loader"), key=lambda e: e["x"])
ox, oy = got["x"] - first["x"], got["y"] - first["y"]
DIR = {0: (0, -1), 4: (1, 0), 8: (0, 1), 12: (-1, 0)}
idx = {(round(e["x"], 2), round(e["y"], 2), e["n"]): e for e in B}
diffs, unit, used = [], {}, set()
for b in E:
    k = (round(b["position"]["x"] + ox, 2), round(b["position"]["y"] + oy, 2), b["name"])
    e = idx.get(k)
    if not e:
        diffs.append("MISSING %s at %s" % (b["name"], k[:2])); continue
    used.add(k); unit[b["entity_number"]] = e
    if b["name"] not in ("bob-medium-electric-pole-4", "void-chest") and e["d"] != b.get("direction", 0):
        diffs.append("direction %s: %s != %s" % (k, e["d"], b.get("direction", 0)))
    if e["t"] == "inserter":
        dx, dy = DIR[b.get("direction", 0)]
        for key, have, default in (("pickup_position", e["pk"], (dx, dy)), ("drop_position", e["dp"], (-1.2 * dx, -1.2 * dy))):
            want = b.get(key)
            want = (want["x"], want["y"]) if isinstance(want, dict) else (want or default)
            if abs(have[0] - want[0]) > .02 or abs(have[1] - want[1]) > .02:
                diffs.append("%s %s: %s != %s" % (key, k, have, want))
    if b["name"] == "ee-infinity-loader":
        want = {f["index"]: f["name"] for f in b.get("filters", [])}
        if e.get("f1") != want.get(1) or e.get("f2") != want.get(2):
            diffs.append("filters %s: %s,%s != %s" % (k, e.get("f1"), e.get("f2"), want))
    if "type" in b and e.get("lt") not in (None, b["type"]):
        diffs.append("loader type %s: %s != %s" % (k, e.get("lt"), b["type"]))
missing_wires = sum(1 for a, _, b, _ in bp.get("wires", []) if unit[b]["u"] not in (unit[a].get("w") or []))
extra = collections.Counter(e["n"] for e in B if (round(e["x"], 2), round(e["y"], 2), e["n"]) not in used)
inserters = [{"x": b["position"]["x"], "y": b["position"]["y"], "name": b["name"], "direction": b.get("direction", 0),
              "built_pickup": unit[b["entity_number"]]["pk"], "built_drop": unit[b["entity_number"]]["dp"]}
             for b in E if "inserter" in b["name"]]
fid = {"offset": [ox, oy], "blueprint_entities": len(E), "built_counts": dict(collections.Counter(b["name"] for b in E)),
       "matched": len(used), "differences": diffs, "wires_missing": missing_wires, "built_not_in_blueprint": dict(extra),
       "inserters": inserters}
print("fidelity: matched", len(used), "of", len(E), "diffs", diffs, "wires missing", missing_wires, "extra", dict(extra))
assert len(E) == 100 and len(used) == 100 and not diffs and not missing_wires

# power: every harness pole on the plant's network, wiring the nearest pole pair if needed
power = lua(r, '''local s=game.surfaces.nauvis local I=defines.wire_connector_id.pole_copper
local main=s.find_entities_filtered{name="bob-substation-4",position={93,23},radius=12}[1]
local poles=s.find_entities_filtered{area=%s,name="bob-medium-electric-pole-4"}
local out={}
for _,p in pairs(poles) do if p.electric_network_id~=main.electric_network_id then
 local subs={} for _,q in pairs(s.find_entities_filtered{name="bob-substation-4",position=p.position,radius=80}) do if q.electric_network_id==main.electric_network_id then subs[#subs+1]=q end end
 table.sort(subs,function(a,b) return (p.position.x-a.position.x)^2+(p.position.y-a.position.y)^2 < (p.position.x-b.position.x)^2+(p.position.y-b.position.y)^2 end)
 for _,q in pairs(subs) do p.get_wire_connector(I,true).connect_to(q.get_wire_connector(I,true),true)
  if p.electric_network_id==main.electric_network_id then out[#out+1]="wired "..p.position.x..","..p.position.y.." to "..q.position.x..","..q.position.y break end end
end end
local off=0 for _,p in pairs(poles) do if p.electric_network_id~=main.electric_network_id then off=off+1 end end
rcon.print(helpers.table_to_json({poles=#poles,off_network=off,added=out}))''' % area)
power = json.loads(power)
print("power:", power)
assert power["off_network"] == 0

VARIANTS = [("V1", "swap lanes (near-lane drops), 3 P + 3 Q fast"), ("V2", "spaced Q: 3 Q fast on every second row"),
            ("V3", "express Q: 2 express on Q, 3 fast on P"), ("V4", "Q edge: Q drop [-1.3, 0], 3 + 3 fast")]
loaders = sorted((b["position"] for b in E if b["name"] == "mdrn-ultimate-loader"), key=lambda p: p["x"])

# one pulse counter per packed belt (as lane_counters.py), removed at the end
for i, p in enumerate(loaders):
    lua(r, '''local s=game.surfaces.nauvis local I=defines.wire_connector_id
storage.tesi_counters5v=storage.tesi_counters5v or {}
local b=s.find_entities_filtered{type="transport-belt",position={%f,%f},radius=0.3}[1]
local c=s.create_entity{name="arithmetic-combinator",position={%f,%f},direction=defines.direction.south,force=game.forces.player,raise_built=true}
local cb=b.get_or_create_control_behavior() cb.read_contents=true cb.read_contents_mode=defines.control_behavior.transport_belt.content_read_mode.pulse
c.get_or_create_control_behavior().parameters={first_signal={type="virtual",name="signal-each"},operation="+",second_constant=0,output_signal={type="virtual",name="signal-each"}}
b.get_wire_connector(I.circuit_red,true).connect_to(c.get_wire_connector(I.combinator_input_red,true))
c.get_wire_connector(I.combinator_output_red,true).connect_to(c.get_wire_connector(I.combinator_input_red,true))
storage.tesi_counters5v[%d]={c=c,b=b}''' % (p["x"] + ox, p["y"] + oy - 1, p["x"] + ox, p["y"] + oy + 3.5, i + 1))

status = json.loads(lua(r, "local t={} for k,v in pairs(defines.entity_status) do t[tostring(v)]=k end rcon.print(helpers.table_to_json(t))"))
SAMPLE = '''local out={tick=game.tick,speed=game.speed,lanes={},lane_items={},ins={}}
for i,k in ipairs(storage.tesi_counters5v) do local v={} for _,g in pairs(k.c.get_signals(defines.wire_connector_id.combinator_output_red) or {}) do v[g.signal.name]=g.count end
 out.lanes[i]=v local li={} for n=1,2 do local t={} for _,it in pairs(k.b.get_transport_line(n).get_contents()) do t[#t+1]=it.name end li[n]=table.concat(t,",") end out.lane_items[i]=li end
for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{area=%s,type="inserter"}) do out.ins[#out.ins+1]={e.position.x-(%f),e.position.y-(%f),e.status} end
rcon.print(helpers.table_to_json(out))''' % (area, ox, oy)

WIN, NWIN = 3600, 5
T0 = json.loads(lua(r, SAMPLE))["tick"] + 3600
S = []
while True:
    s = json.loads(lua(r, SAMPLE))
    if s["tick"] >= T0:
        if not S or (s["tick"] - S[0]["tick"]) // WIN > (S[-1]["tick"] - S[0]["tick"]) // WIN:
            print("tick", s["tick"], "window", (s["tick"] - T0) // WIN, flush=True)
        S.append(s)
        if s["tick"] >= S[0]["tick"] + WIN * NWIN:
            break
    time.sleep(0.2)

lua(r, '''for _,k in pairs(storage.tesi_counters5v) do local cb=k.b.get_control_behavior() if cb then cb.read_contents=false end k.c.destroy{raise_destroy=true} end storage.tesi_counters5v=nil''')

bound = [next(i for i, s in enumerate(S) if s["tick"] >= S[0]["tick"] + w * WIN) for w in range(NWIN)] + [len(S) - 1]
NEED = 28.17
# belts flow south: transport line 1 (left of travel) is the east lane, line 2 the west lane
LANE = {0: "east", 1: "west"}
status_count = collections.defaultdict(collections.Counter)
for s in S:
    for x, y, st in s["ins"]:
        status_count[(x, y)][status[str(st)]] += 1

out_variants = []
for i, (vid, what) in enumerate(VARIANTS):
    px = loaders[i]["x"]
    lanes = {}
    for side, item in (("P", "bob-basic-electronic-components"), ("Q", "bob-electronic-components")):
        def rate(a, b):
            return (S[b]["lanes"][i].get(item, 0) - S[a]["lanes"][i].get(item, 0)) / ((S[b]["tick"] - S[a]["tick"]) / 60)
        win = [rate(bound[w], bound[w + 1]) for w in range(NWIN)]
        mean = rate(bound[0], bound[-1])
        where = sorted({LANE[n] for s in S for n in (0, 1) if item in s["lane_items"][i][n].split(",")})
        lanes[side] = {"item": item, "belt_lane": where, "need": NEED, "mean": round(mean, 3), "min_window": round(min(win), 3),
                       "per_window": [round(v, 3) for v in win], "pass": mean >= NEED}
    ins = [{"side": "P" if x < px else "Q", "x": x, "y": y, "samples": sum(c.values()), "status": dict(c),
            "waiting_for_room_percent": round(100 * c["waiting_for_space_in_destination"] / sum(c.values()), 1)}
           for (x, y), c in sorted(status_count.items()) if abs(x - px) < 2]
    out_variants.append({"variant": vid, "change": what, "packed_belt_x": px, "lanes": lanes, "inserters": ins,
                         "pass": all(l["pass"] for l in lanes.values())})

out = {"window_ticks": [S[i]["tick"] for i in bound], "samples": len(S), "game_speed_values": sorted({s["speed"] for s in S}),
       "fidelity": fid, "power": power, "variants": out_variants}
json.dump(out, open(os.path.join(HERE, "pack5_variants.json"), "w"), indent=1)
for v in out_variants:
    print(v["variant"], v["pass"], {k: (l["mean"], l["min_window"], l["belt_lane"]) for k, l in v["lanes"].items()},
          [(q["side"], q["y"], q["waiting_for_room_percent"], {k: n for k, n in q["status"].items() if k not in ("working", "waiting_for_space_in_destination")}) for q in v["inserters"]])
