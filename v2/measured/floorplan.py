"""Block-level floorplan and boundary wall for 1.0 bob-robot-brain-4/s, built only from
linesheet-v2.json, budget-v2.json, registry-v2.json and measured/measurements-v2.json.
Nothing here is placed in the game. Output: floorplan-v2.json, then checked by check_floorplan.py."""
import json, math, pathlib
H = pathlib.Path(__file__).parent; V2 = H.parent
M = json.load(open(H / "measurements-v2.json")); ls = json.load(open(V2 / "data" / "linesheet-v2.json"))
reg = json.load(open(V2 / "data" / "registry-v2.json")); bud = json.load(open(V2 / "data" / "budget-v2.json"))
LANE = 37.5; BELT = 75.0; MAXLEN = 60; GAP = 4; BAND_GAP_MIN = 6
ins = M["inserter"]; types = ["fast-inserter", "bob-express-inserter", "bob-express-bulk-inserter"]

def pick(rate, key):
    best = None
    for t in types:
        k = math.ceil(rate / ins[t][key]); c = (k, ins[t]["full_kw"] * k, t)
        best = c if best is None or c < best else best
    return best[2], best[0]

kind = lambda it: reg["items"].get(it, {}).get("kind")
rec = {r["recipe"]: r for r in ls["recipes"]}
producer = {}
for r in ls["recipes"]:
    for p in r["ports"]:
        if p[0] == "out": producer.setdefault(p[1], r["recipe"])
cons = {}
for r in ls["recipes"]:
    for p in r["ports"]:
        if p[0] == "in" and p[1] in producer: cons.setdefault(producer[p[1]], set()).add(r["recipe"])
depth = {}
def d(n):
    if n in depth: return depth[n]
    depth[n] = 0
    depth[n] = max([d(c) + 1 for c in cons.get(n, [])], default=0)
    return depth[n]
for n in rec: d(n)

strips = []
for name, r in rec.items():
    m = reg["machines"][r["machine"]]; w = m["size"][0]; n = r["n"]
    solids = [p for p in r["ports"] if p[0] == "in" and kind(p[1]) == "item"]
    fluids = [x for x in reg["recipes"][name]["in"] if x["type"] == "fluid"]
    outs = [p for p in r["ports"] if p[0] == "out" and kind(p[1]) == "item"]
    S = max(1, math.ceil(math.ceil(n / 2) * w / MAXLEN))
    def cross(nm):
        lanes = sum(math.ceil(p[2] * nm / LANE) for p in solids)
        return math.ceil(lanes / 2), len(fluids)
    while S < n:
        nm_max = n // S + (1 if n % S else 0); k_in, k_f = cross(nm_max)
        if k_in + k_f <= 3: break          # adjustable inserters reach 3 tiles: all inputs within 3 centre tiles
        S += 1
    for si in range(S):
        nm = n // S + (1 if si < n % S else 0)
        a = math.ceil(nm / 2); side = max(a, 1); L = side * w
        k_in, k_f = cross(nm)
        out_lanes_side = sum(math.ceil(p[2] * side / LANE) for p in outs); ko = max(1, math.ceil(out_lanes_side / 2))
        W = 2 * (ko + 2 + w) + k_in + k_f
        strips.append(dict(recipe=name, idx=si, machine=r["machine"], machines=nm, w=w, L=L, W=W, depth=depth[name],
                           center_belts=k_in, center_pipes=k_f, out_belts_per_side=ko, reach_ok=(k_in + k_f) <= 3))
bands = {}
for s in strips: bands.setdefault(s["depth"], []).append(s)
order = sorted(bands, reverse=True)                  # deepest dependency = furthest west
# trunk belts leaving each band toward later bands
belts_of = {it: v.get("belts_dedicated", 0) for it, v in bud["items"].items()}
def trunk_belts(dep):
    tot = 0
    for it, p in producer.items():
        if depth[p] == dep and any(depth[c] < dep for c in cons.get(p, [])): tot += belts_of.get(it, 1)
    return tot
x = 0; placed = []; band_info = []
for dep in order:
    ss = sorted(bands[dep], key=lambda s: -s["L"]); y = 0; bw = max(s["W"] for s in ss)
    for s in ss:
        s.update(x=x, y=y); placed.append(s); y += s["L"] + GAP
    nt = trunk_belts(dep)
    gap = max(BAND_GAP_MIN, nt + 3)
    band_info.append(dict(depth=dep, x=x, width=bw, height=y - GAP, trunk_belts=nt, gap_after=gap,
                          recipes=sorted({s["recipe"] for s in ss}), strips=len(ss)))
    x += bw + gap
W_total = x - band_info[-1]["gap_after"]; H_total = max(b["height"] for b in band_info)
machine_tiles = sum(s["machines"] * s["w"] ** 2 for s in strips)
strip_tiles = sum(s["W"] * s["L"] for s in strips)
# belt length estimate: strip internal belts + trunk belts across their band distances
internal_belts = sum((s["center_belts"] + 2 * s["out_belts_per_side"]) * s["L"] for s in strips)
internal_pipes = sum(s["center_pipes"] * s["L"] for s in strips)
trunk_len = 0
for it, p in producer.items():
    for c in cons.get(p, []):
        bp = next(b for b in band_info if b["depth"] == depth[p]); bc = next(b for b in band_info if b["depth"] == depth[c])
        trunk_len += belts_of.get(it, 1) * abs((bc["x"] + bc["width"] / 2) - (bp["x"] + bp["width"] / 2))
# boundary wall (west edge, x = -WALL_D .. 0)
wall = []; yy = 0
for it, rate in sorted(reg["boundary_flows_per_s"].items(), key=lambda kv: -kv[1]):
    if kind(it) == "fluid": wall.append(dict(item=it, rate=rate, type="pipe", ports=1, y=yy, h=2)); yy += 2
    else:
        nb = math.ceil(rate / BELT); wall.append(dict(item=it, rate=rate, type="belt", ports=nb, y=yy, h=2 * nb)); yy += 2 * nb
# coal for power
pn = json.load(open(H / "plan_numbers.json"))
coal_total = round(pn["coal_per_s_exact"] + reg["boundary_flows_per_s"].get("coal", 0), 1)
coal_belts = math.ceil(coal_total / BELT)
plant = dict(count=pn["plants_for_exact_load"], size=[67, 54], mw_each=810, load_mw=pn["total_mw_exact_load"],
             worst_case_mw=pn["total_mw_worst_case"], coal_per_s_plant=pn["coal_per_s_exact"], coal_belts_total=coal_belts,
             water_per_s_note="2 inlets, 2700 water/s each at full load (blueprint changelog); the wall water pipe is 1 pipe (flow not length-limited, measured)")
out = dict(assumptions=dict(lane_items_per_s=LANE, belt_items_per_s=BELT, max_strip_len=MAXLEN, strip_gap=GAP,
                            pipes="not length-limited up to 300 tiles in this game version (measured), so one pipe per boundary fluid",
                            inserters="measured belt-side rates in measured/measurements-v2.json"),
           strips=placed, bands=band_info, wall=wall, power=plant,
           kpi=dict(bbox_tiles=[W_total, H_total], bbox_area=W_total * H_total, strip_area=strip_tiles, machine_tiles=machine_tiles,
                    internal_belt_tiles=internal_belts, internal_pipe_tiles=internal_pipes, trunk_belt_tiles_est=round(trunk_len),
                    strips=len(strips), machines=sum(s["machines"] for s in strips), wall_height=yy,
                    inserters=pn["inserters"], total_mw=pn["total_mw_exact_load"], plants=plant["count"]))
json.dump(out, open(H / "floorplan-v2.json", "w"), indent=1)
print(json.dumps(out["kpi"], indent=1)); print(len(band_info), "bands"); [print(b["depth"], b["x"], b["width"], b["height"], b["trunk_belts"], b["gap_after"], len(b["recipes"])) for b in band_info]
