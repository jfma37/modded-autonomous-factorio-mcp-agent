"""Whole-chain run: warm up to 0.98 robot brains /s (at most 30 game minutes), then 120 windows of 60 s; gates, recipes versus need, idle time.

A run is accepted only if all 120 measurement windows completed. An interrupted or stalled run is still written out, marked as not passed."""
import collections
from sampler import *

REQUIRED_WINDOWS = 120
NWIN = int(sys.argv[1]) if len(sys.argv) > 1 else REQUIRED_WINDOWS  # fewer is a trial: never accepted
r = connect()
provenance = luaj(r, "rcon.print(helpers.table_to_json(storage.tesi_provenance or {}))") or None
if not provenance:
    print("WARNING: this world has no import record (import_bp.py), so export/build_export.py will not accept this run", flush=True)
meter = Meter(r)
need = {x["recipe"]: x["crafts_need"] for x in json.load(open(os.path.join(V2, "assembly", "final_kpi.json")))["recipes"]}
lp = json.load(open(os.path.join(V2, "extraction", "lp.json")))  # planned at lp["scale"] brains /s; the need is at 1.0 /s
for x in lp["recipes"]:  # a recipe used by the factory and by stage 2 needs both
    need[x["recipe"]] = need.get(x["recipe"], 0) + x["crafts_s"] / lp["scale"]
warm, reached = [], False


def line(w):
    return "H2S %s PGfill547/549/551 %s " % (w["h2s"], [round(sum(e[k] for e in w["extras"]) / len(w["extras"]), 3) for k in ("547", "549", "551")]) + "O2 %s nitro_full %d " % (w["oxygen"], w["status"].get("bob-nitrogen", {}).get("full_output", 0)) + "Cl2 %s alumina %s brine-el %s NaOH-sink %s/s alumina belts %s " % (w["chlorine"], w["status"].get("bob-alumina"), w["status"].get("bob-brine-electrolysis"), w["crafts_s"].get("bob-sodium-hydroxide-sink"), w["alumina_belts"]) + "crude %.0f/s low %s " % (w["crude_s"], w["crude_low_before_topup"]) + "brains %d MW %.0f/%.0f boilercoal %s belts %s drills %s nopower %d ups %d" % (
        w["brains"], w["power"]["demand"], w["power"]["production"], [(v["coal"], v["lo"]) for k, v in sorted(w["plants"].items())],
        w["coal_belts"], {k.replace("creative-mod_infinite-", ""): v["mean"] for k, v in w["ore_per_drill"].items()}, len(w["unpowered"]), w["ups"])


def collapse(ws, warmed):
    """Reason to stop early, or None."""
    if len(ws) < 5:
        return None
    if all(w["unpowered"] for w in ws[-2:]):
        return "machines without (full) power in two windows in a row"
    if any(all(w["coal_belts"][p] == 0 and w["plants"][k]["coal"] == 0 for w in ws[-2:]) for p, k in (("p1", "1"), ("p2", "2"), ("p3", "3"))):
        return "a plant has no coal on its belts and in its boilers"
    if len(ws) >= 10 and all(w["brains"] < 6 for w in ws[-10:]):
        return "robot brains under 0.1 /s for 10 minutes"
    if warmed and len(ws) >= 8 and not any(w["brains"] for w in ws[-5:]):
        return "no robot brain for 5 windows"
    return None


# the sampler counts the robot brains in the void chests and pauses the game between steps: undo both, so that the world runs on by itself
RESUME = ("for _,c in pairs(game.surfaces.nauvis.find_entities_filtered{name='void-chest'}) do c.remove_unfiltered_items=true end "
          "game.speed=1 game.tick_paused=false")
stop, allw, windows, error = None, [], [], None
try:
    lua(r, "game.speed=1000")
    for i in range(1, 31):
        w = meter.window()
        warm.append({"minute": i, "brains": w["brains"], "MW": round(w["power"]["demand"], 1), "ups": w["ups"],
                     "coal_min": {k: v["lo"] for k, v in w["plants"].items()}})
        print("warm", i, line(w), flush=True)
        allw.append(w)
        dump("run_warmup_windows.json", allw)
        stop = collapse(allw, False)
        if stop:
            break
        if w["brains"] >= 59:
            reached = True
            break
    for i in range(1, (0 if stop else NWIN) + 1):
        w = meter.window()
        windows.append(w)
        allw.append(w)
        print("window", i, line(w), flush=True)
        dump("run_windows_partial.json", windows)
        if i % 10 == 0:
            print("== mean brains", round(sum(x["brains"] for x in windows) / len(windows) / 60, 4), flush=True)
        stop = collapse(allw, True)
        if stop:
            break
except (Exception, KeyboardInterrupt) as e:  # stalled server, lost connection, Ctrl+C: record it, do not accept it
    error, stop = e, "interrupted: %r" % e
finally:
    try:
        lua(r, RESUME)
    except Exception as e:
        print("WARNING: the game may still be paused, run by hand: /c", RESUME, "|", e, flush=True)
if stop:
    print("STOPPED EARLY:", stop, "unpowered", allw[-1]["unpowered"][:10] if allw else None, "plants", allw[-1]["plants"] if allw else None, flush=True)
complete = len(windows) >= REQUIRED_WINDOWS and not stop
completion = "all %d measurement windows completed" % REQUIRED_WINDOWS
measured = windows
windows = measured or allw  # without a measured window the figures below describe the warm-up, for diagnosis only
if not windows:
    dump("run.json", {"provenance": provenance, "stopped_early": stop, "gate": {completion: False}, "passed": False, "warmup": warm, "warmup_windows": [], "windows": []})
    open(os.path.join(OUT, "run.md"), "w").write("# Stage 2 whole-chain run\n\nGate: **FAILED**\n\n- no window completed, stopped early: %s\n" % stop)
    sys.exit("run not accepted, no window completed: %s" % stop)
b = [w["brains"] / 60.0 for w in windows]
blocks = [sum(b[i:i + 10]) / 10 for i in range(0, len(b) - 9)] or [sum(b) / len(b)]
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
    completion: complete,
    "mean >= 0.995 /s": sum(b) / len(b) >= 0.995,
    "no 10-window block below 0.98": min(blocks) >= 0.98,
    "every recipe at or above need (0.5% tolerance)": all(v["ratio"] is None or v["ratio"] >= 0.995 for v in recipes.values()),
    "no machine in no_power": all(status_totals(w)["no_power"] == 0 for w in windows),
    "power below 2430 MW": max(w["power"]["demand"] for w in windows) < 2430,
}
ore = {}
for k, v in windows[0]["ore_per_drill"].items():
    st = collections.Counter()
    for w in windows:
        st.update(w["ore_status"].get(k, {}))
    n = sum(st.values())
    ore[k] = {"drills": v["n"], "mean": round(sum(w["ore_per_drill"][k]["mean"] for w in windows) / len(windows), 2),
              "working": round(st.get("working", 0) / n, 3), "output_full": round(st.get("waiting_for_space_in_destination", 0) / n, 3), "statuses": dict(st)}
types = collections.defaultdict(collections.Counter)
for w in windows:
    for k, d in w["type_status"].items():
        types[k].update(d)
types = {k: {"idle_share": round(1 - d.get("working", 0) / sum(d.values()), 4), "statuses": dict(d)} for k, d in types.items()}
try:
    fluids = meter.fluids()
except Exception as e:  # a stalled server must not lose the windows already measured
    print("WARNING: no fluid snapshot:", e, flush=True)
    fluids = None
dump("run.json", {"provenance": provenance, "stopped_early": stop, "types": types, "warmup_windows": allw[:len(warm)], "mw_peak": max(w["power"]["demand"] for w in allw), "warmup": warm, "reached_0.98": reached, "gate": gate, "passed": all(gate.values()), "mean_brains_s": sum(b) / len(b),
                  "lowest_window": min(b), "lowest_block": min(blocks), "mw_mean": sum(w["power"]["demand"] for w in windows) / len(windows),
                  "recipes": recipes, "ore_per_drill": ore, "fluids": fluids, "windows": measured})
L = ["# Stage 2 whole-chain run", "", "Gate: **%s**" % ("passed" if all(gate.values()) else "FAILED"), ""] + [f"- {k}: {'yes' if v else 'NO'}" for k, v in gate.items()]
L += ["", f"- measured windows: {len(measured)} of {REQUIRED_WINDOWS}, stopped early: {stop}" + ("" if measured else " (all figures below are from the warm-up)"), f"- peak power {max(w['power']['demand'] for w in allw):.0f} MW of 2430", f"- warm-up: {len(warm)} min, reached 0.98: {reached}", f"- mean {sum(b)/len(b):.4f} /s, lowest window {min(b):.3f}, lowest 10-block {min(blocks):.3f}",
      f"- crude top-up to {meter.topup or 'off'} every 10 game s (deliberate cheat, state it in the thesis), {sum(w['crude_spot_resets'] for w in allw)} spot resets in {sum(w['crude_reset_calls'] for w in allw)} calls", f"- mean crude {sum(w['crude_s'] for w in windows)/len(windows):.0f} /s", f"- mean power {sum(w['power']['demand'] for w in windows)/len(windows):.0f} MW", "", "| recipe | crafts/s | need | ratio | idle share |", "|---|---|---|---|---|"]
for k, v in sorted(recipes.items(), key=lambda kv: (kv[1]["ratio"] or 9)):
    L.append(f"| {k} | {v['crafts_s']} | {v['need']} | {v['ratio']} | {v['idle_share']} |")
L += ["", "| ore | drills | items/s per drill | working | output full |", "|---|---|---|---|---|"]
L += [f"| {k.replace('creative-mod_infinite-', '')} | {v['drills']} | {v['mean']} | {v['working']} | {v['output_full']} |" for k, v in ore.items()]
L += ["", "| machine type | idle share |", "|---|---|"] + [f"| {k} | {v['idle_share']} |" for k, v in types.items()]
open(os.path.join(OUT, "run.md"), "w").write("\n".join(L) + "\n")
print(gate)
if error:
    sys.exit("run interrupted, not accepted: %r" % error)
