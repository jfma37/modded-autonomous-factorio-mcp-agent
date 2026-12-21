"""10 game minutes after the import and bootstrap, sampled every 60 s; checks ore lanes, coal, fluids, power. Run bootstrap.py first."""
import collections
from sampler import *

r = connect()
meter = Meter(r)
print("machines", len(meter.machines), "drills", len(meter.drills), flush=True)
lua(r, "game.speed=64")
windows, fl = [], None
OK = {"working", "item_ingredient_shortage", "fluid_ingredient_shortage", "no_input_fluid", "full_output", "no_power", "low_power", "no_ingredients"}  # no_ingredients = idle furnace-type machine (void pumps)
for i in range(1, 11):
    w = meter.window()
    windows.append(w)
    st = status_totals(w)
    pl = {k: (v["coal"], v["lo"]) for k, v in w["plants"].items()}
    print("min", i, "MW demand", round(w["power"]["demand"], 1), "prod", round(w["power"]["production"], 1), "coal(sum,min) per plant", pl,
          "brains", w["brains"], "drills", w["drill_status"], "ups", w["ups"], dict(st), flush=True)
    print("      O2", w["oxygen"], "nitrogen", w["status"].get("bob-nitrogen"), flush=True)
    print("      Cl2", w["chlorine"], "alumina", w["status"].get("bob-alumina"), "brine-el", w["status"].get("bob-brine-electrolysis"), "NaOH sink/s", w["crafts_s"].get("bob-sodium-hydroxide-sink"), "belts", w["alumina_belts"], flush=True)
    if i == 5:
        fl = meter.fluids()
        print("minute 5: fluid inputs", fl["fluid_inputs"], "dry", len(fl["dry"]), "idle overflow pumps", len(fl["overflow_idle"]), "offshore", fl["offshore"], "pump4", fl["pump4"], "pumpjack", fl["pumpjack"], flush=True)
lua(r, "game.speed=1")
tot = collections.Counter()
for w in windows:
    tot.update(status_totals(w))
last = windows[-1]
gate = {
    "one electric network": all(w["networks"] == 1 for w in windows),
    "no machine in no_power after minute 3": all(status_totals(w)["no_power"] == 0 for w in windows[3:]),
    "power below 2430 MW": max(w["power"]["demand"] for w in windows) < 2430,
    "every fluid network filled after 5 min": not fl["dry"],
    "no machine in other status": not (set(tot) - OK),
    "first robot brains delivered": any(w["brains"] for w in windows),
}
dump("smoke.json", {"gate": gate, "passed": all(gate.values()), "fluids_minute_5": fl, "statuses_total": dict(tot), "windows": windows})
L = ["# Stage 2 smoke test, 10 game minutes", "", "Gate: **%s**" % ("passed" if all(gate.values()) else "FAILED"), ""]
L += [f"- {k}: {'yes' if v else 'NO'}" for k, v in gate.items()]
L += ["", "## Ore, last minute (items/s per drill, one lane = 37.5)", "", "| ore | drills | mean | min | max |", "|---|---|---|---|---|"]
for k, v in sorted(last["ore_per_drill"].items()):
    L.append(f"| {k} | {v['n']} | {v['mean']} | {v['min']} | {v['max']} |")
L += ["", "## Power and coal", "", "| minute | demand MW | production MW | coal sum / lowest per plant | brains |", "|---|---|---|---|---|"]
for i, w in enumerate(windows, 1):
    L.append("| %d | %.0f | %.0f | %s | %d |" % (i, w["power"]["demand"], w["power"]["production"], "; ".join("%d / %d" % (v["coal"], v["lo"]) for k, v in sorted(w["plants"].items())), w["brains"]))
L += ["", "## Dry fluid inputs at minute 5: %d of %d" % (len(fl["dry"]), fl["fluid_inputs"]), "",
      "Not counted: %d idle void pumps behind an overflow valve." % len(fl["overflow_idle"]), ""]
for d in fl["dry"][:40]:
    L.append(f"- {d['recipe']} needs {d['fluid']} at ({d['x']:.0f}, {d['y']:.0f})")
open(os.path.join(OUT, "smoke.md"), "w").write("\n".join(L) + "\n")
print(gate)
