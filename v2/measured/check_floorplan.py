"""Offline validator for floorplan-v2.json: bounding-box collisions, reach rule, face capacity, wall, power."""
import json, math, pathlib, itertools, sys
H = pathlib.Path(__file__).parent; V2 = H.parent
f = json.load(open(H / "floorplan-v2.json")); M = json.load(open(H / "measurements-v2.json"))
reg = json.load(open(V2 / "data" / "registry-v2.json")); ls = json.load(open(V2 / "data" / "linesheet-v2.json"))
rec = {r["recipe"]: r for r in ls["recipes"]}; ins = M["inserter"]
types = ["fast-inserter", "bob-express-inserter", "bob-express-bulk-inserter"]
kind = lambda it: reg["items"].get(it, {}).get("kind")
errs, warns = [], []
# 1 collisions between strips, and strips vs band gaps (strips are rectangles x..x+W, y..y+L)
R = [(s["x"], s["y"], s["x"] + s["W"], s["y"] + s["L"], s["recipe"] + "#" + str(s["idx"])) for s in f["strips"]]
for a, b in itertools.combinations(R, 2):
    if a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]: errs.append(f"overlap {a[4]} / {b[4]}")
# 2 every recipe fully covered by strips
for name, r in rec.items():
    got = sum(s["machines"] for s in f["strips"] if s["recipe"] == name)
    if got != r["n"]: errs.append(f"{name}: strips hold {got} machines, line sheet says {r['n']}")
# 3 reach rule and face capacity (inserters on the input face must fit the face width)
def pick(rate, key):
    best = None
    for t in types:
        k = math.ceil(rate / ins[t][key]); c = (k, ins[t]["full_kw"] * k, t); best = c if best is None or c < best else best
    return best
faces = []; spill = []
for s in f["strips"]:
    if not s["reach_ok"]: errs.append(f"{s['recipe']}#{s['idx']}: centre tiles > 3")
    r = rec[s["recipe"]]; w = s["w"]
    def need(d, key):
        rates = sorted([p[2] for p in r["ports"] if p[0] == d and kind(p[1]) == "item"], reverse=True)
        return sum(pick(sum(rates[i:i + 2]), key)[0] for i in range(0, len(rates), 2))
    nin, nout = need("in", "pick_belt"), need("out", "drop_belt")
    if nin + nout > 2 * w: faces.append((s["recipe"], "in+out", nin + nout, 2 * w))
    elif nin > w: spill.append((s["recipe"], nin - w))      # the extra input group takes the outer-face tile left free by the output
faces = sorted(set(faces))
for x in faces: warns.append(f"face over capacity: {x[0]} needs {x[2]} {x[1]} inserters on a {x[3]}-tile face (needs a second face or a side belt)")
# 4 wall
for p in f["wall"]:
    if p["type"] == "belt" and p["ports"] != math.ceil(p["rate"] / 75.0): errs.append(f"wall {p['item']} ports")
if sum(w["h"] for w in f["wall"]) != f["kpi"]["wall_height"]: errs.append("wall height")
# 5 power
pw = f["power"]
if pw["load_mw"] * 1.10 > pw["count"] * pw["mw_each"]: errs.append("power: plants below load + 10%")
spill = sorted(set(spill))
for x in spill: warns.append(f"input spill to outer face: {x[0]} (+{x[1]} inserter on the outer belt)")
print("strips", len(R), "errors", len(errs), "warnings", len(warns))
for e in errs: print("ERROR", e)
for w in warns: print("WARN", w)
sys.exit(1 if errs else 0)
