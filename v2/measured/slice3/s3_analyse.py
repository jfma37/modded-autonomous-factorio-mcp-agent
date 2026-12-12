"""Turn raw_samples.json into results.json + results.md (ten windows)."""
import os, json, collections, statistics as st
HERE = os.path.dirname(os.path.abspath(__file__))
raw = json.load(open(os.path.join(HERE, "raw_samples.json")))
T0, WIN, S = raw["T0"], raw["WIN"], raw["samples"]
NAMES = {1:"working",2:"normal",14:"low_power",18:"no_ingredients",25:"missing_required_fluid",28:"low_input_fluid",29:"no_input_fluid",30:"fluid_ingredient_shortage",31:"item_ingredient_shortage",32:"full_output",33:"not_enough_space_in_output",36:"waiting_for_source_items",38:"waiting_for_space_in_destination",59:"no_fuel",60:"no_power",67:"disabled"}  # codes from defines.entity_status of this game build
def blk(x): return int(x // 13)
wins = []
for k in range(10):
    a0, a1 = T0 + k*WIN, T0 + (k+1)*WIN
    ss = [s for s in S if a0 <= s["tick"] < a1 + 0]
    first = min((s for s in S if s["tick"] >= a0), key=lambda s: s["tick"])
    last = min((s for s in S if s["tick"] >= a1), key=lambda s: s["tick"])
    secs = (last["tick"] - first["tick"]) / 60
    fm = {m[0]: m for m in first["m"]}; lm = {m[0]: m for m in last["m"]}
    per_block = collections.defaultdict(lambda: [0, 0])
    waf = pow_ = 0.0
    for u, m in lm.items():
        d = m[2] - fm[u][2]
        if m[3]: pow_ += d * 1
        else: waf += d * 8
        pb = per_block[blk(m[4])]; pb[0 if not m[3] else 1] += d * (1 if m[3] else 8)
    stat_w = (last["prod"]["wafer"] - first["prod"]["wafer"]) / secs
    stat_p = (last["prod"]["powder"] - first["prod"]["powder"]) / secs
    hist = {"wafer": collections.Counter(), "powder": collections.Counter()}
    per_m = collections.defaultdict(collections.Counter)
    for s in ss:
        for m in s["m"]:
            nm = NAMES.get(m[1], str(m[1])); hist["powder" if m[3] else "wafer"][nm] += 1; per_m[m[0]][nm] += 1
    n = len(ss)
    hist_avg = {k: {nm: round(c/n, 3) for nm, c in v.items()} for k, v in hist.items()}
    mw = [s["pw"]["total"] for s in ss]
    mw_cat = collections.defaultdict(list)
    for s in ss:
        for nme, v in s["pw"]["consumers"].items(): mw_cat[nme].append(v)
    coal = [s["coal"] for s in ss]
    belts = {}
    for i in range(12):
        l1 = [s["b"][i][1] for s in ss]; l2 = [s["b"][i][2] for s in ss]
        f1 = [s["b"][i][3] for s in ss]; f2 = [s["b"][i][4] for s in ss]
        t1 = [s["b"][i][5] for s in ss]; t2 = [s["b"][i][6] for s in ss]
        sp = 0.15625*60
        belts[str(s["b"][i][0])] = {"last_tile_items_per_lane_avg": [round(st.mean(l1), 3), round(st.mean(l2), 3)],
            "lane_load_per_s_est": [round(st.mean(l1)*sp, 2), round(st.mean(l2)*sp, 2)],
            "first_tile_items_per_lane_avg": [round(st.mean(f1), 2), round(st.mean(f2), 2)], "first_tile_max": [max(f1), max(f2)],
            "belt_total_items_avg": round(st.mean(t1)+st.mean(t2), 1), "belt_pieces": ss[0]["b"][i][7]}
    # which machines are not 100% working
    notw = {str(u): {k: v for k, v in c.items() if k != "working"} for u, c in per_m.items() if c.get("working", 0) < n}
    plates_in = {"wafer_plates_per_s": waf/8/secs, "powder_plates_per_s": pow_/secs}
    wins.append({"window": k+1, "tick_from": first["tick"], "tick_to": last["tick"], "seconds": round(secs, 3), "samples": n,
        "wafers_per_s": round(waf/secs, 2), "powder_per_s": round(pow_/secs, 3),
        "wafers_per_s_prodstats": round(stat_w, 2), "powder_per_s_prodstats": round(stat_p, 3),
        "per_block_per_s": {str(b): {"wafers": round(v[0]/secs, 2), "powder": round(v[1]/secs, 3)} for b, v in sorted(per_block.items())},
        "status_avg_machines": hist_avg, "plates_drawn_per_s": {k: round(v, 2) for k, v in plates_in.items()} | {"total": round(waf/8/secs + pow_/secs, 2)},
        "slice_MW_estimate": {"network_total_avg": round(st.mean(mw), 2), "by_prototype_avg": {k: round(st.mean(v), 3) for k, v in sorted(mw_cat.items(), key=lambda kv: -st.mean(kv[1]))[:6]}},
        "plant_coal_in_boilers_min_avg": [min(coal), round(st.mean(coal))],
        "product_belts": belts, "machines_not_always_working": notw,
        "no_power_samples": sum(1 for s in ss for m in s["m"] if m[1] in (60, 14))})
res = {"gate": {"wafers_per_s_min": 603.2, "powder_per_s_min": 14.4}, "design": {"wafers_per_s": 616.0, "powder_per_s": 14.7, "machine_MW_rated": 62.88}, "windows": wins}
res["gate"]["pass"] = all(w["wafers_per_s"] >= 603.2 and w["powder_per_s"] >= 14.4 and w["no_power_samples"] == 0 for w in wins)
res["gate"]["per_window"] = [[w["window"], w["wafers_per_s"], w["powder_per_s"], w["no_power_samples"]] for w in wins]
json.dump(res, open(os.path.join(HERE, "results.json"), "w"), indent=1)
print(json.dumps(res["gate"], indent=1))
for w in wins: print(w["window"], w["seconds"], w["wafers_per_s"], w["wafers_per_s_prodstats"], w["powder_per_s"], w["slice_MW_estimate"]["network_total_avg"], w["status_avg_machines"], len(w["machines_not_always_working"]))
