"""Step 4: built against blueprint, per harness. Writes fidelity.json and offsets.json."""
import collections
from common import *

r = conn()
DIR = {0: (0, -1), 4: (1, 0), 8: (0, 1), 12: (-1, 0)}
NO_DIR = {"bob-medium-electric-pole-4", "void-chest", "infinity-pipe"}


def built_in(key):
    out = lua(r, '''local s=game.surfaces.nauvis local o={}
for _,e in pairs(s.find_entities_filtered{area=%s}) do if e.name~="bob-substation-4" and e.type~="character" then
 local d={n=e.name,x=e.position.x,y=e.position.y,d=e.direction,t=e.type,u=e.unit_number}
 if e.type=="assembling-machine" or e.type=="furnace" then local rc=e.get_recipe() d.rec=rc and rc.name end
 if e.type=="inserter" then d.pk={e.pickup_position.x-e.position.x,e.pickup_position.y-e.position.y} d.dp={e.drop_position.x-e.position.x,e.drop_position.y-e.position.y} end
 if e.type=="loader" or e.type=="loader-1x1" then d.lt=e.loader_type d.f1=e.get_filter(1) d.f2=e.get_filter(2) end
 if e.name=="infinity-pipe" then local f=e.get_infinity_pipe_filter() d.fl=f and f.name d.mode=f and f.mode d.pct=f and f.percentage end
 if e.type=="electric-pole" then local c=e.get_wire_connector(defines.wire_connector_id.pole_copper,false) d.w={} if c then for _,k in pairs(c.connections) do d.w[#d.w+1]=k.target.owner.unit_number end end end
 o[#o+1]=d end end
rcon.print(helpers.table_to_json(o))''' % area_lua(key))
    return json.loads(out)


def fname(f):
    if isinstance(f, dict):
        f = f.get("name")
        if isinstance(f, dict):
            f = f.get("name")
    return f


def vec(v):
    return (v["x"], v["y"]) if isinstance(v, dict) else (v[0], v[1])


result, offsets = {}, {}
for key in HARNESS:
    E = bp_json(key)["entities"]
    B = built_in(key)
    ref = "mdrn-ultimate-loader"
    bl = [e for e in B if e["n"] == ref]
    el = [e["position"] for e in E if e["name"] == ref]
    ox = min(e["x"] for e in bl) - min(p["x"] for p in el)
    oy = min(e["y"] for e in bl) - min(p["y"] for p in el)
    offsets[key] = (ox, oy)
    idx = {(round(e["x"], 2), round(e["y"], 2), e["n"]): e for e in B}
    diffs, matched, used, unit = [], 0, set(), {}
    custom = 0
    for b in E:
        k = (round(b["position"]["x"] + ox, 2), round(b["position"]["y"] + oy, 2), b["name"])
        e = idx.get(k)
        if not e:
            diffs.append(f"MISSING {b['name']} at {k[:2]}")
            continue
        matched += 1; used.add(k); unit[b["entity_number"]] = e
        if "recipe" in b and e.get("rec") != b["recipe"]:
            diffs.append(f"recipe {k}: {e.get('rec')} != {b['recipe']}")
        is_machine = e["t"] in ("assembling-machine", "furnace")
        if b["name"] not in NO_DIR and not is_machine and e["d"] != b.get("direction", 0):
            diffs.append(f"direction {k}: {e['d']} != {b.get('direction', 0)}")
        if e["t"] == "inserter":
            reach = 2 if b["name"].startswith("long") else 1
            dx, dy = DIR[b.get("direction", 0)]
            if "pickup_position" in b or "drop_position" in b:
                custom += 1
            want = vec(b["pickup_position"]) if "pickup_position" in b else (dx * reach, dy * reach)
            if abs(e["pk"][0] - want[0]) > .02 or abs(e["pk"][1] - want[1]) > .02:
                diffs.append(f"pickup {k}: {e['pk']} != {want}")
            if "drop_position" in b:
                w = vec(b["drop_position"])
                if abs(e["dp"][0] - w[0]) > .02 or abs(e["dp"][1] - w[1]) > .02:
                    diffs.append(f"drop {k}: {e['dp']} != {w}")
        if b["name"] in ("mdrn-ultimate-loader", "ee-infinity-loader") and b.get("type") and e.get("lt") != b["type"]:
            diffs.append(f"loader type {k}: {e.get('lt')} != {b['type']}")
        if b["name"] == "ee-infinity-loader":
            want = {f["index"]: f["name"] for f in b.get("filters", [])}
            got = {1: fname(e.get("f1")), 2: fname(e.get("f2"))}
            if got[1] != want.get(1) or got[2] != want.get(2):
                diffs.append(f"filters {k}: {got} != {want}")
        if b["name"] == "infinity-pipe":
            s = b["infinity_settings"]
            if (e.get("fl"), e.get("mode"), e.get("pct")) != (s["name"], s["mode"], s["percentage"]):
                diffs.append(f"infinity pipe {k}: {e.get('fl')},{e.get('mode')},{e.get('pct')} != {s}")
    missing_wires = 0
    for a, _, b, _ in bp_json(key).get("wires", []):
        if a not in unit or b not in unit or unit[b]["u"] not in (unit[a].get("w") or []):
            missing_wires += 1
    extra = collections.Counter(e["n"] for e in B if (round(e["x"], 2), round(e["y"], 2), e["n"]) not in used)
    result[key] = {
        "offset": [ox, oy], "blueprint_entities": len(E), "matched": matched, "differences": diffs,
        "built_not_in_blueprint": dict(extra), "custom_vector_inserters_checked": custom,
        "blueprint_wires": len(bp_json(key).get("wires", [])), "wires_missing": missing_wires,
        "counts_blueprint": dict(collections.Counter(e["name"] for e in E)),
    }
    print(key, len(E), matched, len(diffs), dict(extra), "wires missing", missing_wires, diffs[:5])
json.dump(result, open(os.path.join(HERE, "fidelity.json"), "w"), indent=1)
json.dump(offsets, open(os.path.join(HERE, "offsets.json"), "w"))
