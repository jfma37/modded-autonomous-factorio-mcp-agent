"""Whole-chain run: warm up to 0.98 robot brains /s (at most 30 game minutes), then 120 windows of 60 s; gates, recipes versus need, idle time."""
import collections
from sampler import *

NWIN = int(sys.argv[1]) if len(sys.argv) > 1 else 120
r = connect()
meter = Meter(r)
need = {x["recipe"]: x["crafts_need"] for x in json.load(open(os.path.join(V2, "assembly", "final_kpi.json")))["recipes"]}
need.update({x["recipe"]: x["crafts_s"] for x in json.load(open(os.path.join(V2, "extraction", "lp.json")))["recipes"]})
lua(r, "game.speed=1000")
warm, reached = [], False
for i in range(1, 31):
    w = meter.window()
    warm.append({"minute": i, "brains": w["brains"], "MW": round(w["power"]["demand"], 1), "ups": w["ups"],
                 "coal_min": {k: v["lo"] for k, v in w["plants"].items()}})
    print("warm", i, w["brains"], "MW", round(w["power"]["demand"], 1), "ups", w["ups"], flush=True)
    if w["brains"] >= 59:
        reached = True
        break
windows = []
for i in range(1, NWIN + 1):
    w = meter.window()
    windows.append(w)
    if i % 10 == 0:
        print("window", i, "mean brains", sum(x["brains"] for x in windows) / len(windows) / 60, "MW", round(w["power"]["demand"]), flush=True)
lua(r, "game.speed=1")
b = [w["brains"] / 60.0 for w in windows]
blocks = [sum(b[i:i + 10]) / 10 for i in range(0, len(b) - 9)]
recipes = {}
tot = collections.defaultdict(collections.Counter)
for w in windows:
    for rec, d in w["status"].items():
        tot[rec].update(d)
for rec, d in tot.items():
    mean = sum(w["crafts_s"].get(rec, 0) for w in windows) / len(windows)
    n = sum(d.values())
    recipes[rec] = {"crafts_s": round(mean, 4), "need": need.get(rec), "ratio": round(mean / need[rec], 4) if need.get(rec) else None,
                    "idle_share": round(1 - d.get("working", 0) / n, 4), "statuses": dict(d)}
gate = {
    "mean >= 0.995 /s": sum(b) / len(b) >= 0.995,
    "no 10-window block below 0.98": min(blocks) >= 0.98,
    "every recipe at or above need (0.5% tolerance)": all(v["ratio"] is None or v["ratio"] >= 0.995 for v in recipes.values()),
    "no machine in no_power": all(status_totals(w)["no_power"] == 0 for w in windows),
    "power below 2430 MW": max(w["power"]["demand"] for w in windows) < 2430,
}
ore = {k: {"mean": round(sum(w["ore_per_drill"][k]["mean"] for w in windows) / len(windows), 2), "min": min(w["ore_per_drill"][k]["min"] for w in windows)} for k in windows[0]["ore_per_drill"]}
dump("run.json", {"warmup": warm, "reached_0.98": reached, "gate": gate, "passed": all(gate.values()), "mean_brains_s": sum(b) / len(b),
                  "lowest_window": min(b), "lowest_block": min(blocks), "mw_mean": sum(w["power"]["demand"] for w in windows) / len(windows),
                  "recipes": recipes, "ore_per_drill": ore, "fluids": meter.fluids(), "windows": windows})
L = ["# Stage 2 whole-chain run", "", "Gate: **%s**" % ("passed" if all(gate.values()) else "FAILED"), ""] + [f"- {k}: {'yes' if v else 'NO'}" for k, v in gate.items()]
L += ["", f"- warm-up: {len(warm)} min, reached 0.98: {reached}", f"- mean {sum(b)/len(b):.4f} /s, lowest window {min(b):.3f}, lowest 10-block {min(blocks):.3f}",
      f"- mean power {sum(w['power']['demand'] for w in windows)/len(windows):.0f} MW", "", "| recipe | crafts/s | need | ratio | idle share |", "|---|---|---|---|---|"]
for k, v in sorted(recipes.items(), key=lambda kv: (kv[1]["ratio"] or 9)):
    L.append(f"| {k} | {v['crafts_s']} | {v['need']} | {v['ratio']} | {v['idle_share']} |")
open(os.path.join(OUT, "run.md"), "w").write("\n".join(L) + "\n")
print(gate)
