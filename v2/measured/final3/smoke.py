"""Steps 6 and 7: 20 coal into every boiler, then 10 game minutes sampled every 60 s, and the gate."""
import collections
from sampler import *

r = connect()
meter = Meter(r)
print("machines", len(meter.machines), "belt ends found", meter.ends_found, "of", len(meter.ends), flush=True)
kick = luaj(r, """local n,k=0,0 for _,b in pairs(game.surfaces.nauvis.find_entities_filtered{name='bob-boiler-5'}) do n=n+1
local inv=b.get_fuel_inventory() if inv.get_item_count()==0 then k=k+inv.insert{name='coal',count=20} end end
rcon.print(helpers.table_to_json({boilers=n,coal=k,tick=game.tick}))""")
print("plant start:", kick, flush=True)
lua(r, "game.speed=64")
windows, checks, first_brain = [], None, None
OK = {"working", "item_ingredient_shortage", "fluid_ingredient_shortage", "no_input_fluid", "full_output", "no_power"}
for i in range(1, 11):
    w, per_machine, ends = meter.window()
    if w["brains"] and first_brain is None:
        first_brain = {"window": i, "seconds_after_start_at_most": (w["tick"] - kick["tick"]) / 60}
    windows.append(w)
    st = statuses(w)
    print("min", i, "MW demand", round(w["power"]["demand"], 1), "coal_min", w["coal_min"], "brains", w["brains"],
          "ups", w["ups"], dict(st), flush=True)
    if i == 5:
        checks = meter.fluids_and_loaders()
        print("minute 5: fluid inputs", checks["fluid_inputs"], "dry", len(checks["dry"]),
              "loaders", checks["loaders"], "empty", len(checks["loaders_empty"]), flush=True)
meter.restore_chests()
lua(r, "game.speed=1")
total = collections.Counter()
for w in windows:
    total.update(statuses(w))
gate = {
    "one electric network": all(w["networks"] == [1] for w in windows),
    "no machine in no_power": total["no_power"] == 0,
    "power below 805 MW": max(w["power"]["demand"] for w in windows) < 805,
    "every fluid network filled after 5 min": not checks["dry"],
    "no machine in other status": not (set(total) - OK),
    "first robot brains delivered": first_brain is not None,
}
dump("smoke.json", {"plant_start": kick, "gate": gate, "passed": all(gate.values()), "first_brain": first_brain,
                    "brains_last_60s": windows[-1]["brains"], "checks_minute_5": checks, "statuses_total": dict(total),
                    "windows": windows})
L = ["# Smoke test, 10 game minutes", "", "Gate: **%s**" % ("passed" if all(gate.values()) else "FAILED"), ""]
L += [f"- {k}: {'yes' if v else 'NO'}" for k, v in gate.items()]
L += ["", f"- boundary loaders with an empty belt in front at minute 5: {len(checks['loaders_empty'])} of {checks['loaders']}",
      f"- first robot brain within {first_brain['seconds_after_start_at_most']:.0f} s of plant start" if first_brain else "- no robot brain yet",
      f"- robot brains in the last 60 s: {windows[-1]['brains']}", "",
      "| minute | demand MW | production MW | lowest boiler coal | brains | UPS | working | item short | fluid short | full output | no power | other |",
      "|---|---|---|---|---|---|---|---|---|---|---|---|"]
for i, w in enumerate(windows, 1):
    st = statuses(w)
    L.append("| %d | %.1f | %.1f | %d | %d | %.0f | %d | %d | %d | %d | %d | %d |" % (
        i, w["power"]["demand"], w["power"]["production"], w["coal_min"], w["brains"], w["ups"], st["working"],
        st["item_ingredient_shortage"], st["fluid_ingredient_shortage"] + st["no_input_fluid"], st["full_output"],
        st["no_power"], sum(n for k, n in st.items() if k not in OK)))
L += ["", "Status columns are machine samples (1,244 machines x 6 samples per minute)."]
open(os.path.join(HERE, "smoke.md"), "w").write("\n".join(L) + "\n")
print(gate, "first brain", first_brain, flush=True)
