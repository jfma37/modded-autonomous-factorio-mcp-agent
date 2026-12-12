"""Gates from plan/slices-game-test-expect.json applied to raw_samples.jsonl.gz -> results.json."""
import gzip, collections
from common import *

with gzip.open(os.path.join(HERE, "raw_samples.jsonl.gz"), "rt") as f:
    head = json.loads(f.readline())
    S = [json.loads(line) for line in f]
T0, WIN, NWIN, M = head["T0"], head["WIN"], head["NWIN"], head["machines"]
NAME = {int(k): v for k, v in head["status_names"].items()}
expect = json.load(open(os.path.join(V2, "plan", "slices-game-test-expect.json")))
pack = json.load(open(os.path.join(V2, "handover", "pack_harness_report.json")))["packers"]
SLICE = {"1a": "1a", "1b": "1b", "2": "2", "4": "4", "5": "5", "6": "6", "7": "7", "8": "8"}

bound = [next(i for i, s in enumerate(S) if s["tick"] >= T0 + w * WIN) for w in range(NWIN + 1)]


def secs(a, b):
    return (S[b]["tick"] - S[a]["tick"]) / 60


def fin(i, m):
    return S[i]["m"][2 * m + 1]


res = {"T0": T0, "window_ticks": [S[i]["tick"] for i in bound], "samples": bound[-1] - bound[0] + 1,
       "game_speed_values": sorted({s["speed"] for s in S}), "recipes": [], "machines_below_100": [], "status": {}}
for ex in expect:
    if ex["slice"] not in SLICE:
        continue
    for rc in ex["recipes"]:
        idx = [i for i, m in enumerate(M) if m["k"] == ex["slice"] and m["rec"] == rc["recipe"]]
        win = [sum(fin(bound[w + 1], i) - fin(bound[w], i) for i in idx) / secs(bound[w], bound[w + 1]) for w in range(NWIN)]
        mean = sum(fin(bound[-1], i) - fin(bound[0], i) for i in idx) / secs(bound[0], bound[-1])
        need = rc["crafts_per_s_need"]
        res["recipes"].append({
            "slice": ex["slice"], "recipe": rc["recipe"], "machines": len(idx), "machines_expected": rc["machines"],
            "full_design": rc["crafts_per_s_full"],
            "full_in_game": round(sum(M[i]["sp"] / M[i]["en"] * (1 + M[i]["pr"]) for i in idx), 3),
            "need": need, "per_window": [round(v, 3) for v in win], "mean": round(mean, 3),
            "min_window": round(min(win), 3), "mean_over_need": round(mean / need, 5),
            "product": rc["product"], "product_per_s": round(mean * rc["product_per_craft"], 2),
            "pass": len(idx) == rc["machines"] and mean >= need * 0.995 and min(win) >= need * 0.98})

# status histograms per slice/recipe and window
groups = collections.defaultdict(list)
for i, m in enumerate(M):
    groups[f'{m["k"]}|{m["rec"]}'].append(i)
for g, idx in groups.items():
    wins = []
    for w in range(NWIN):
        c = collections.Counter()
        for s in S[bound[w]:bound[w + 1]]:
            for i in idx:
                c[NAME[s["m"][2 * i]]] += 1
        wins.append(dict(c))
    res["status"][g] = wins

# every machine below full rate
for i, m in enumerate(M):
    full = m["sp"] / m["en"] * (1 + m["pr"])
    rate = (fin(bound[-1], i) - fin(bound[0], i)) / secs(bound[0], bound[-1])
    c = collections.Counter(NAME[s["m"][2 * i]] for s in S[bound[0]:bound[-1]])
    if rate < full * 0.999 or set(c) - {"working"}:
        res["machines_below_100"].append({"index": i, "slice": m["k"], "recipe": m["rec"], "bp_x": m["x"], "bp_y": m["y"],
                                          "percent": round(100 * rate / full, 2), "status_samples": dict(c)})

# lane packers: exact counts from the pulse counters
lanes = []
for p in pack:
    i = p["id"] - 1
    row = {"id": p["id"], "packed_belt_x": p["packed_belt_x"]}
    for side in ("P", "Q"):
        item = p[side]
        win = [(S[bound[w + 1]]["lanes"][i].get(item, 0) - S[bound[w]]["lanes"][i].get(item, 0)) / secs(bound[w], bound[w + 1]) for w in range(NWIN)]
        mean = (S[bound[-1]]["lanes"][i].get(item, 0) - S[bound[0]]["lanes"][i].get(item, 0)) / secs(bound[0], bound[-1])
        n = p[f"inserters_{side}"][1]
        row[side] = {"item": item, "design": p[f"design_{side}"], "mean": round(mean, 3), "min_window": round(min(win), 3),
                     "per_window": [round(v, 3) for v in win], "inserters": n, "per_inserter": round(mean / n, 3),
                     "pass": mean >= p[f"design_{side}"] * 0.995}
    lanes.append(row)
res["lane_packers"] = lanes

W = S[bound[0]:bound[-1] + 1]
res["power_MW"] = {
    "total_mean": round(sum(s["tot"] for s in W) / len(W), 2), "total_max": round(max(s["tot"] for s in W), 2),
    "by_producer_stat": {k: round(sum(s["out"].get(k, 0) for s in W) / len(W), 2) for k in W[-1]["out"]},
    "by_consumer": {k: round(sum(s["prod"].get(k, 0) for s in W) / len(W), 3) for k in W[-1]["prod"]}}
res["coal_in_boilers"] = {"min": min(s["coal"] for s in W), "max": max(s["coal"] for s in W)}
res["no_power_samples"] = sum(1 for s in W for i in range(len(M)) if NAME[s["m"][2 * i]] == "no_power")
json.dump(res, open(os.path.join(HERE, "results.json"), "w"), indent=1)

for r_ in res["recipes"]:
    print(r_["slice"], r_["recipe"], r_["machines"], "need", r_["need"], "mean", r_["mean"], "min", r_["min_window"], "full", r_["full_in_game"], "PASS" if r_["pass"] else "FAIL")
for l in lanes:
    print("pack", l["id"], *[(s, l[s]["item"], l[s]["design"], l[s]["mean"], l[s]["per_inserter"], l[s]["pass"]) for s in "PQ"])
print("power", res["power_MW"]["total_mean"], "coal", res["coal_in_boilers"], "no_power", res["no_power_samples"], "below100", len(res["machines_below_100"]), "speed", res["game_speed_values"])
