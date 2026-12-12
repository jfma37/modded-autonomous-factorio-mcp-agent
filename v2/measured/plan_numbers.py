"""Floorplan numbers from MEASURED data only (see measured/measurements-v2.json).
Reads v2/linesheet-v2.json (ports per machine) and v2/registry-v2.json (machine kW, tiles)."""
import json, math, pathlib
H = pathlib.Path(__file__).parent
M = json.load(open(H / "measurements-v2.json"))
ls = json.load(open(H.parent / "data" / "linesheet-v2.json"))
reg = json.load(open(H.parent / "data" / "registry-v2.json"))
ins = M["inserter"]            # per type: pick_belt, drop_belt, full_kw
types = ["fast-inserter", "bob-express-inserter", "bob-express-bulk-inserter"]
count = {t: 0 for t in types}; ins_kw = 0.0; port_rows = []; perimeter_fail = []
mach_kw_avg = 0.0; mach_kw_max = 0.0
for r in ls["recipes"]:
    m = reg["machines"][r["machine"]]; n = r["n"]; util = r["util"]
    kw = m["power_kw"]; mach_kw_max += n * kw; mach_kw_avg += r["exact"] * kw   # exact = machine-equivalents busy
    per_machine = 0
    for d, key in (("in", "pick_belt"), ("out", "drop_belt")):
        rates = sorted([p[2] for p in r["ports"] if p[0] == d and reg["items"].get(p[1], {}).get("kind") == "item"], reverse=True)
        groups = [rates[i:i + 2] for i in range(0, len(rates), 2)]       # two items share one belt, one per lane
        for g in groups:
            rate = sum(g); best = None
            for t in types:
                cap = ins[t][key]; k = math.ceil(rate / cap); cand = (k, ins[t]["full_kw"] * k, t)
                if best is None or cand < best: best = cand
            k, _, t = best
            count[t] += k * n; per_machine += k
            ins_kw += n * (rate / ins[t][key]) * ins[t]["full_kw"]
    w, h = m["size"]; per = 2 * (w + h)
    if per_machine > per: perimeter_fail.append((r["recipe"], per_machine, per))
    port_rows.append((r["recipe"], r["machine"], n, per_machine, per))
out = dict(inserters=count, inserters_total=sum(count.values()), inserter_kw_duty_scaled=round(ins_kw),
           machines_kw_max=round(mach_kw_max), machines_kw_exact=round(mach_kw_avg),
           perimeter_fail=perimeter_fail)
tot_mw = (mach_kw_avg + ins_kw) / 1000
out["total_mw_exact_load"] = round(tot_mw, 1)
out["total_mw_worst_case"] = round((mach_kw_max + sum(count[t] * ins[t]["full_kw"] for t in types)) / 1000, 1)
plant = M["power_plant"]["capacity_mw"]
out["plants_for_exact_load"] = math.ceil(tot_mw * 1.10 / plant)
out["plants_for_worst_case"] = math.ceil(out["total_mw_worst_case"] / plant)
out["coal_per_s_exact"] = round(tot_mw / (M["power_plant"]["mw"] / M["power_plant"]["coal_per_s"]), 1)
json.dump(out, open(H / "plan_numbers.json", "w"), indent=1)
print(json.dumps(out, indent=1))
