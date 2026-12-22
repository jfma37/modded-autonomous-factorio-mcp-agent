"""Step 5: warm up to 0.98 robot brains /s (at most 30 game minutes), then 120 windows of 60 s; gates and idle time.

A run is accepted only if all 120 measurement windows completed. An interrupted or stalled run is still written out, marked as not passed.
Usage: run.py [windows]   (fewer than 120 is a trial: never accepted)"""
import collections
from sampler import *

REQUIRED_WINDOWS = 120
NWIN = int(sys.argv[1]) if len(sys.argv) > 1 else REQUIRED_WINDOWS
r = connect()
provenance = luaj(r, "rcon.print(helpers.table_to_json(storage.tesi_provenance or {}))") or None
if not provenance:
    print("WARNING: this world has no import record (import_bp.py), so export/build_export.py will not accept this run", flush=True)
rects = of_this_build("rects.json", "rects")
kpi = json.load(open(os.path.join(V2, "assembly", DESIGN + "_kpi.json")))
need = {x["recipe"]: x["crafts_need"] for x in kpi["recipes"]}
meter = Meter(r)
t_start = time.time()

warm, reached, start_tick = [], False, None
windows, stop, error = [], None, None
machine_total = [0.0] * len(meter.machines)
end_items = [0] * len(meter.ends)
end_empty = [0] * len(meter.ends)
try:
    lua(r, "game.speed=1000")
    for i in range(1, 31):
        w, _, _ = meter.window()
        warm.append({"minute": i, "brains": w["brains"], "MW": round(w["power"]["demand"], 1), "ups": w["ups"]})
        print("warm", i, w["brains"], "MW", round(w["power"]["demand"], 1), "ups", w["ups"], flush=True)
        if w["brains"] >= 59:
            reached = True
            break
    start_tick = meter.last["tick"]
    for i in range(1, NWIN + 1):
        w, per_machine, ends = meter.window()
        windows.append(w)
        machine_total = [a + b for a, b in zip(machine_total, per_machine)]
        for j, (s, z) in enumerate(ends):
            end_items[j] += s
            end_empty[j] += z
        if i % 10 == 0 or i == 1:
            print("window", i, "brains", w["brains"], "MW", round(w["power"]["demand"], 1), "coal_min", w["coal_min"], "ups", w["ups"], flush=True)
            dump("run_partial.json", {"warmup": warm, "windows": windows})
except (Exception, KeyboardInterrupt) as e:  # stalled server, lost connection, Ctrl+C: record it, do not accept it
    error, stop = e, "interrupted: %r" % e
    print("STOPPED EARLY:", stop, flush=True)
finally:
    try:
        meter.restore_chests()
        lua(r, "game.speed=1 game.tick_paused=false")
    except Exception as e:
        print("WARNING: could not restore the chests and game speed, do it by hand:", e, flush=True)
wall = time.time() - t_start
complete = len(windows) >= REQUIRED_WINDOWS and not stop
completion = "all %d measurement windows completed" % REQUIRED_WINDOWS
if not windows:
    dump("run.json", {"provenance": provenance, "stopped_early": stop, "gates": {completion: False}, "passed": False, "warmup": {"windows": warm}, "windows": []})
    sys.exit("run not accepted, no window completed: %s" % stop)

# ---- evaluation ----
ticks = sum(w["ticks"] for w in windows)
secs = ticks / 60
samples = NSUB * len(windows)
rates = [w["brains_per_s"] for w in windows]
mean_rate = sum(w["brains"] for w in windows) / secs
block10 = [sum(w["brains"] for w in windows[i:i + 10]) * 60 / sum(w["ticks"] for w in windows[i:i + 10]) for i in range(len(windows) - 9)] or [mean_rate]
recipes = []
for rec, n in sorted(need.items()):
    mean = sum(w["crafts_per_s"].get(rec, 0) * w["ticks"] for w in windows) / ticks
    low = [i + 1 for i, w in enumerate(windows) if w["crafts_per_s"].get(rec, 0) < 0.995 * n]
    recipes.append({"recipe": rec, "need": n, "mean": round(mean, 4), "ratio": round(mean / n, 4),
                    "min_window": min(w["crafts_per_s"].get(rec, 0) for w in windows), "windows_below": len(low),
                    "first_window_below": low[0] if low else None})
short = [x for x in recipes if x["ratio"] < 0.995]
total = collections.Counter()
by_recipe = collections.defaultdict(collections.Counter)
for w in windows:
    for k, n in w["status"].items():
        rec, st = k.split("|")
        by_recipe[rec][st] += n
        total[st] += n
type_of = {m["rec"]: m["n"] for m in meter.machines}
by_type = collections.defaultdict(collections.Counter)
for rec, c in by_recipe.items():
    by_type[type_of[rec]].update(c)


def idle(c):
    t = sum(c.values())
    return {"samples": t, "not_working": round(1 - c["working"] / t, 4),
            "why": {k: round(v / t, 4) for k, v in c.most_common() if k != "working"}}


def block_of(x, y):
    for k, (bx, by, bw, bh) in rects.items():
        if bx <= x < bx + bw and by <= y < by + bh:
            return k
    return "?"


cap_total = collections.Counter()
for m in meter.machines:
    cap_total[m["rec"]] += m["sp"] / m["en"] * (1 + m["pr"])
low_machines = []
for m, c in zip(meter.machines, machine_total):
    cap = m["sp"] / m["en"] * (1 + m["pr"])
    util = c / secs / cap
    expected = min(1.0, need[m["rec"]] / cap_total[m["rec"]])
    if util < expected - 0.02:
        low_machines.append({"recipe": m["rec"], "block": block_of(m["x"], m["y"]), "x": m["x"], "y": m["y"],
                             "util": round(util, 3), "needed": round(expected, 3)})
low_machines.sort(key=lambda m: m["util"] - m["needed"])

ends = []
for e, items, empty in zip(meter.ends, end_items, end_empty):
    ends.append(dict(net=e["net"], x=e["x"], y=e["y"], items=e["items"], src=e["src"], dst=e["dst"], port=e["dst_port"],
                     mean_items_on_tile=round(items / samples, 2), share_empty=round(empty / samples, 4)))
dist = [e for e in ends if e["src"].startswith("dist:")]

mw = [w["power"]["demand"] for w in windows]
gates = {
    completion: complete,
    "robot brain mean >= 0.995 /s": mean_rate >= 0.995,
    "no block of 10 windows below 0.98 /s": min(block10) >= 0.98,
    "every recipe at or above need (0.5% tolerance)": not short,
    "no machine in no_power": total["no_power"] == 0,
    "power below 805 MW": max(mw) < 805,
}
ups = ticks / sum(w["ticks"] / w["ups"] for w in windows)
summary = {
    "provenance": provenance, "stopped_early": stop, "gates": gates, "passed": all(gates.values()),
    "warmup": {"reached_0.98": reached, "minutes": len(warm), "windows": warm, "measure_start_tick": start_tick},
    "robot_brain_per_s": {"mean": round(mean_rate, 4), "min_window": round(min(rates), 4), "max_window": round(max(rates), 4),
                          "min_10_window_block": round(min(block10), 4), "total": sum(w["brains"] for w in windows)},
    "power_MW": {"mean": round(sum(mw) / len(mw), 1), "min": round(min(mw), 1), "max": round(max(mw), 1),
                 "coal_min_in_boiler": min(w["coal_min"] for w in windows)},
    "ups": {"mean": round(ups), "min_window": min(w["ups"] for w in windows), "wall_seconds_total": round(wall)},
    "players_max": max(w["players"] for w in windows),
    "networks_seen": sorted({n for w in windows for n in w["networks"]}),
    "recipes": recipes, "idle_total": idle(total),
    "idle_by_machine": {k: idle(c) for k, c in sorted(by_type.items())},
    "idle_by_recipe": {k: idle(c) for k, c in sorted(by_recipe.items())},
    "machines_below_need": low_machines, "distributor_outputs": dist, "belt_ends": ends,
}
dump("run.json", dict(summary, windows=windows))

L = ["# Whole-chain run, %d of %d windows of 60 game seconds" % (len(windows), REQUIRED_WINDOWS), "",
     "Gates: **%s**" % ("all passed" if summary["passed"] else "NOT all passed"), ""]
L += [f"- {k}: {'yes' if v else 'NO'}" for k, v in gates.items()]
rb, p = summary["robot_brain_per_s"], summary["power_MW"]
L += ["", "## Numbers", "",
      f"- Warm-up: {len(warm)} game min (0.98 /s {'reached' if reached else 'not reached'}), after the 10 min smoke test.",
      f"- Robot brain 4: mean {rb['mean']} /s, lowest window {rb['min_window']}, highest {rb['max_window']}, lowest 10-window block {rb['min_10_window_block']}; {rb['total']} delivered.",
      f"- Power demand: mean {p['mean']} MW, min {p['min']}, max {p['max']}; lowest coal in any boiler {p['coal_min_in_boiler']}.",
      f"- UPS: {summary['ups']['mean']} ticks per real second ({summary['ups']['mean'] / 60:.0f}x real time), slowest window {summary['ups']['min_window']}; "
      f"{summary['ups']['wall_seconds_total']} s wall clock for warm-up and run; most players connected: {summary['players_max']}.",
      "", "## Recipes", "", "| recipe | need crafts/s | mean | mean/need | windows below 99.5% | first such window |", "|---|---|---|---|---|---|"]
L += ["| %s | %.3f | %.3f | %.4f | %d | %s |" % (x["recipe"], x["need"], x["mean"], x["ratio"], x["windows_below"], x["first_window_below"] or "-")
      for x in sorted(recipes, key=lambda x: x["ratio"])]


def idle_table(title, d):
    out = ["", f"## Idle time {title}", "", "| " + title.split()[-1] + " | not working | why |", "|---|---|---|"]
    for k, v in sorted(d.items(), key=lambda kv: -kv[1]["not_working"]):
        out.append("| %s | %.1f%% | %s |" % (k, 100 * v["not_working"], ", ".join(f"{a} {100 * b:.1f}%" for a, b in v["why"].items())))
    return out


L += ["", "Idle time over all machines: %.1f%%." % (100 * summary["idle_total"]["not_working"])]
L += idle_table("per machine", summary["idle_by_machine"]) + idle_table("per recipe", summary["idle_by_recipe"])
L += ["", "## Machines more than 2 points below the utilisation their recipe needs", "",
      f"{len(low_machines)} of {len(meter.machines)}. Grouped by block and recipe:", "", "| block | recipe | machines | lowest utilisation | needed |", "|---|---|---|---|---|"]
g = collections.defaultdict(list)
for m in low_machines:
    g[(m["block"], m["recipe"])].append(m)
L += ["| %s | %s | %d | %.3f | %.3f |" % (k[0], k[1], len(v), min(m["util"] for m in v), v[0]["needed"])
      for k, v in sorted(g.items(), key=lambda kv: -len(kv[1]))]
hungry = sorted((e for e in dist if e["share_empty"] > 0.01), key=lambda e: -e["share_empty"])
L += ["", "## Distributor outputs: belt tile in front of the consumer", "",
      f"{len(dist)} outputs, {samples} samples each (every 10 s). Empty in more than 1% of samples: {len(hungry)}.",
      "", "| distributor | consumer | port | mean items on the tile (max 8) | samples empty |", "|---|---|---|---|---|"]
L += ["| %s | %s | %s | %.2f | %.1f%% |" % (e["src"], e["dst"], e["port"], e["mean_items_on_tile"], 100 * e["share_empty"]) for e in hungry]
open(os.path.join(OUT, "run.md"), "w").write("\n".join(L) + "\n")
print(json.dumps({k: summary[k] for k in ("gates", "robot_brain_per_s", "power_MW", "ups")}))
print("short:", [(x["recipe"], x["ratio"]) for x in short], "idle", summary["idle_total"], "low machines", len(low_machines), "hungry dist outputs", len(hungry))
if error:
    sys.exit("run interrupted, not accepted: %r" % error)
