"""Retest of lane packer 5 (4 + 4 fast inserters): import the harness, check fidelity, warm up 60 s,
count both lanes of the packed belt for ten 60 s windows. Writes pack5_retest.json."""
import collections, time
from common import *

HARNESS["pack5"] = ("handover/pack5_harness", (570, 412))
r = conn()
bp = bp_json("pack5")
E = bp["entities"]
area = area_lua("pack5")


def built():
    return json.loads(lua(r, '''local s=game.surfaces.nauvis local o={}
for _,e in pairs(s.find_entities_filtered{area=%s}) do if e.name~="bob-substation-4" and e.type~="character" and e.name~="arithmetic-combinator" then
 local d={n=e.name,x=e.position.x,y=e.position.y,d=e.direction,t=e.type,u=e.unit_number}
 if e.type=="inserter" then d.pk={e.pickup_position.x-e.position.x,e.pickup_position.y-e.position.y} d.dp={e.drop_position.x-e.position.x,e.drop_position.y-e.position.y} end
 if e.type=="loader" or e.type=="loader-1x1" then d.lt=e.loader_type local f=e.get_filter(1) d.f1=type(f)=="table" and f.name or f local g=e.get_filter(2) d.f2=type(g)=="table" and g.name or g end
 if e.type=="electric-pole" then local c=e.get_wire_connector(defines.wire_connector_id.pole_copper,false) d.w={} if c then for _,k in pairs(c.connections) do d.w[#d.w+1]=k.target.owner.unit_number end end end
 o[#o+1]=d end end
rcon.print(helpers.table_to_json(o))''' % area))


if not built():
    print("import:", import_blueprint(r, "pack5"))
B = [e for e in built()]

# fidelity
el = [e["position"] for e in E if e["name"] == "mdrn-ultimate-loader"][0]
bl = [e for e in B if e["n"] == "mdrn-ultimate-loader"][0]
ox, oy = bl["x"] - el["x"], bl["y"] - el["y"]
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
        for key, got, default in (("pickup_position", e["pk"], (dx, dy)), ("drop_position", e["dp"], None)):
            want = b.get(key)
            want = (want["x"], want["y"]) if isinstance(want, dict) else (want or default)
            if want and (abs(got[0] - want[0]) > .02 or abs(got[1] - want[1]) > .02):
                diffs.append("%s %s: %s != %s" % (key, k, got, want))
    if b["name"] == "ee-infinity-loader":
        want = {f["index"]: f["name"] for f in b.get("filters", [])}
        if e.get("f1") != want.get(1) or e.get("f2") != want.get(2):
            diffs.append("filters %s: %s,%s != %s" % (k, e.get("f1"), e.get("f2"), want))
        if e.get("lt") != b.get("type", e.get("lt")):
            diffs.append("loader type %s" % (k,))
missing_wires = sum(1 for a, _, b, _ in bp.get("wires", []) if unit[b]["u"] not in (unit[a].get("w") or []))
extra = collections.Counter(e["n"] for e in B if (round(e["x"], 2), round(e["y"], 2), e["n"]) not in used)
inserters = [(b["position"]["x"], b["position"]["y"]) for b in E if b["name"] == "fast-inserter"]
fid = {"offset": [ox, oy], "blueprint_entities": len(E), "matched": len(used), "differences": diffs,
       "wires_missing": missing_wires, "built_not_in_blueprint": dict(extra),
       "inserters": [{"x": b["position"]["x"], "y": b["position"]["y"], "direction": b.get("direction", 0),
                      "built_pickup": unit[b["entity_number"]]["pk"], "built_drop": unit[b["entity_number"]]["dp"]}
                     for b in E if b["name"] == "fast-inserter"]}
print("fidelity: matched", len(used), "of", len(E), "diffs", diffs, "wires missing", missing_wires, "extra", dict(extra))
assert len(used) == 29 and not diffs and not missing_wires

# power: wire one harness pole to the nearest substation of the plant's network
power = lua(r, '''local s=game.surfaces.nauvis local I=defines.wire_connector_id.pole_copper
local main=s.find_entities_filtered{name="bob-substation-4",position={93,23},radius=12}[1]
local poles=s.find_entities_filtered{area=%s,name="bob-medium-electric-pole-4"}
if poles[1].electric_network_id~=main.electric_network_id then
 local pole,sub,bd for _,p in pairs(poles) do for _,q in pairs(s.find_entities_filtered{name="bob-substation-4",position=p.position,radius=60}) do
  if q.electric_network_id==main.electric_network_id then local d=(p.position.x-q.position.x)^2+(p.position.y-q.position.y)^2 if not bd or d<bd then pole,sub,bd=p,q,d end end end end
 if not pole.get_wire_connector(I,true).connect_to(sub.get_wire_connector(I,true),true) and pole.electric_network_id~=main.electric_network_id then
  local e=s.create_entity{name="bob-substation-4",position={567,411},force=game.forces.player,raise_built=true}
  e.get_wire_connector(I,true).connect_to(sub.get_wire_connector(I,true),true)
  pole.get_wire_connector(I,true).connect_to(e.get_wire_connector(I,true),true)
 end
end
local same=true for _,p in pairs(poles) do same=same and p.electric_network_id==main.electric_network_id end
rcon.print(tostring(same))''' % area).strip()
print("on plant network:", power)
assert power == "true"

# counter on the last tile of the packed belt (as lane_counters.py), removed at the end
lua(r, '''local s=game.surfaces.nauvis local I=defines.wire_connector_id
local lo=s.find_entities_filtered{area=%s,name="mdrn-ultimate-loader"}[1]
local b=s.find_entities_filtered{type="transport-belt",position={lo.position.x,lo.position.y-1},radius=0.3}[1]
local c=s.create_entity{name="arithmetic-combinator",position={lo.position.x,lo.position.y+3.5},direction=defines.direction.south,force=game.forces.player,raise_built=true}
local cb=b.get_or_create_control_behavior() cb.read_contents=true cb.read_contents_mode=defines.control_behavior.transport_belt.content_read_mode.pulse
c.get_or_create_control_behavior().parameters={first_signal={type="virtual",name="signal-each"},operation="+",second_constant=0,output_signal={type="virtual",name="signal-each"}}
b.get_wire_connector(I.circuit_red,true).connect_to(c.get_wire_connector(I.combinator_input_red,true))
c.get_wire_connector(I.combinator_output_red,true).connect_to(c.get_wire_connector(I.combinator_input_red,true))
storage.tesi_counter5={c=c,b=b}''' % area)

status = json.loads(lua(r, "local t={} for k,v in pairs(defines.entity_status) do t[tostring(v)]=k end rcon.print(helpers.table_to_json(t))"))
SAMPLE = '''local k=storage.tesi_counter5 local v={} for _,g in pairs(k.c.get_signals(defines.wire_connector_id.combinator_output_red) or {}) do v[g.signal.name]=g.count end
local i={} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{area=%s,type="inserter"}) do i[#i+1]={e.position.x-(%f),e.position.y-(%f),e.status} end
rcon.print(helpers.table_to_json({tick=game.tick,speed=game.speed,lanes=v,ins=i}))''' % (area, ox, oy)

WIN, NWIN = 3600, 10
T0 = json.loads(lua(r, SAMPLE))["tick"] + 3600
S = []
while True:
    s = json.loads(lua(r, SAMPLE))
    if s["tick"] >= T0:
        if not S or (s["tick"] - S[0]["tick"]) // WIN > (S[-1]["tick"] - S[0]["tick"]) // WIN:
            print("tick", s["tick"], "window", (s["tick"] - T0) // WIN, flush=True)
        S.append(s)
        if s["tick"] >= T0 + WIN * NWIN:
            break
    time.sleep(0.2)

lua(r, '''local k=storage.tesi_counter5 local cb=k.b.get_control_behavior() if cb then cb.read_contents=false end k.c.destroy{raise_destroy=true} storage.tesi_counter5=nil''')

bound = [next(i for i, s in enumerate(S) if s["tick"] >= S[0]["tick"] + w * WIN) for w in range(NWIN)] + [len(S) - 1]


def rate(a, b, item):
    return (S[b]["lanes"].get(item, 0) - S[a]["lanes"].get(item, 0)) / ((S[b]["tick"] - S[a]["tick"]) / 60)


NEED = 28.17
lanes = {}
for side, item in (("P", "bob-basic-electronic-components"), ("Q", "bob-electronic-components")):
    win = [rate(bound[w], bound[w + 1], item) for w in range(NWIN)]
    mean = rate(bound[0], bound[-1], item)
    lanes[side] = {"item": item, "need": NEED, "mean": round(mean, 3), "min_window": round(min(win), 3),
                   "per_window": [round(v, 3) for v in win], "pass": mean >= NEED and min(win) >= 0.98 * NEED}

counts = collections.defaultdict(collections.Counter)
for s in S:
    for x, y, st in s["ins"]:
        counts[(x, y)][status[str(st)]] += 1
ins = [{"side": "P" if x < 2.5 else "Q", "x": x, "y": y, "samples": sum(c.values()), "status": dict(c),
        "waiting_for_room_percent": round(100 * c["waiting_for_space_in_destination"] / sum(c.values()), 1)}
       for (x, y), c in sorted(counts.items(), key=lambda kv: (kv[0][0], kv[0][1]))]
out = {"window_ticks": [S[i]["tick"] for i in bound], "samples": len(S), "game_speed_values": sorted({s["speed"] for s in S}),
       "fidelity": fid, "lanes": lanes, "inserters": ins, "pass": all(l["pass"] for l in lanes.values())}
json.dump(out, open(os.path.join(HERE, "pack5_retest.json"), "w"), indent=1)
print(json.dumps({"lanes": lanes, "inserters": ins, "pass": out["pass"]}, indent=1))
