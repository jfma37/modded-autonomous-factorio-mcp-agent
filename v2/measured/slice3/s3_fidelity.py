"""Step 4: compare what stands in the harness area with wafer_slice_harness.json (offset 101,-17)."""
import os, sys, json, collections
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from rc import conn, lua
OX, OY = 101.0, -17.0
r = conn()
out = lua(r, '''local s=game.surfaces.nauvis local o={}
for _,e in pairs(s.find_entities_filtered{area={{98,-25},{190,25}}}) do
 local d={n=e.name,x=e.position.x,y=e.position.y,d=e.direction}
 if e.type=="assembling-machine" then local rc=e.get_recipe() d.rec=rc and rc.name end
 if e.type=="inserter" then d.pk={e.pickup_position.x-e.position.x,e.pickup_position.y-e.position.y} d.dp={e.drop_position.x-e.position.x,e.drop_position.y-e.position.y} end
 if e.type=="loader" or e.type=="loader-1x1" then d.lt=e.loader_type d.f1=e.get_filter(1) d.f2=e.get_filter(2) end
 if e.name=="ee-infinity-loader" then d.f1=e.get_filter(1) d.f2=e.get_filter(2) d.lt=e.loader_type end
 o[#o+1]=d end
rcon.print(helpers.table_to_json(o))''')
built = json.loads(out)
json.dump(built, open(os.path.join(HERE, "built_entities.json"), "w"))
bp = json.load(open(os.path.join(HERE, "..", "..", "gen", "wafer_slice_harness.json")))["blueprint"]["entities"]
print("built counts:", dict(collections.Counter(e["n"] for e in built)))
print("bp counts   :", dict(collections.Counter(e["name"] for e in bp)))
idx = collections.defaultdict(list)
for e in built: idx[(round(e["x"], 2), round(e["y"], 2))].append(e)
diffs, matched = [], 0
fil = lambda v: v if v is not None else None
for b in bp:
    key = (round(b["position"]["x"] + OX, 2), round(b["position"]["y"] + OY, 2))
    cand = [e for e in idx.get(key, []) if e["n"] == b["name"]]
    if not cand: diffs.append(f"MISSING {b['name']} at {key}"); continue
    e = cand[0]; matched += 1
    if "recipe" in b and e.get("rec") != b["recipe"]: diffs.append(f"recipe {key}: {e.get('rec')} != {b['recipe']}")
    if b["name"] not in ("bob-medium-electric-pole-4", "void-chest", "bob-assembling-machine-6") and "direction" in b and e["d"] != b["direction"]:
        diffs.append(f"direction {b['name']} {key}: {e['d']} != {b['direction']}")
    if b["name"] == "fast-inserter":
        pk = b.get("pickup_position"); dp = b.get("drop_position")
        if pk and (abs(e["pk"][0]-pk[0]) > .01 or abs(e["pk"][1]-pk[1]) > .01): diffs.append(f"pickup {key}: {e['pk']} != {pk}")
        if dp and (abs(e["dp"][0]-dp[0]) > .01 or abs(e["dp"][1]-dp[1]) > .01): diffs.append(f"drop {key}: {e['dp']} != {dp}")
    if b["name"] in ("mdrn-ultimate-loader", "ee-infinity-loader") and b.get("type") and e.get("lt") != b["type"]:
        diffs.append(f"loader type {key}: {e.get('lt')} != {b['type']}")
    if b["name"] == "ee-infinity-loader":
        want = {f["index"]: f["name"] for f in b["filters"]}
        if (e.get("f1") or {}).get("name") != want.get(1) or (e.get("f2") or {}).get("name") != want.get(2): diffs.append(f"filters {key}: {e.get('f1')},{e.get('f2')} != {want}")
extra = len(built) - matched
res = {"blueprint_entities": len(bp), "matched": matched, "diffs": diffs, "built_total_in_area": len(built),
       "built_not_in_blueprint": dict(collections.Counter(e["n"] for e in built if True)) if False else None}
bpkeys = {(round(b["position"]["x"]+OX,2), round(b["position"]["y"]+OY,2), b["name"]) for b in bp}
unexp = collections.Counter(e["n"] for e in built if (round(e["x"],2), round(e["y"],2), e["n"]) not in bpkeys)
res["built_not_in_blueprint"] = dict(unexp)
print(json.dumps(res, indent=1)[:3000])
json.dump(res, open(os.path.join(HERE, "fidelity.json"), "w"), indent=1)
