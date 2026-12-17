"""Read only analysis of the stage 2 balancers run 1 start-up from run.json and run_warmup_windows.json (and run 7 for comparison)."""
import json, os, statistics, collections
HERE = os.path.dirname(os.path.abspath(__file__))
B = os.path.join(HERE, "..")
R7 = os.path.join(HERE, "..", "..", "run7")
MERGED = "C:/projects/modded-bobs-automation-test/.claude/worktrees/xenodochial-bhabha-32a3f6/v2/merged.json"
NSUB = 6


def series(d):
    a = json.load(open(os.path.join(d, "run.json")))
    return json.load(open(os.path.join(d, "run_warmup_windows.json"))) + a["windows"], len(a["warmup_windows"])


W, nw = series(B)
W7, nw7 = series(R7)
rec12 = ["bob-titanium-plate", "bob-silicon-plate", "bob-silicon-wafer", "bob-silicon-nitride", "bob-electronic-components", "cp-advanced-circuit-board",
         "processing-unit", "bob-hydrogen-chloride", "sulfuric-acid", "bob-sulfur-3", "bob-carbon-dioxide-oil-processing", "bob-gold-plate"]
short_names = {r: r.replace("bob-", "").replace("cp-advanced-circuit-board", "cp-adv-circ-board").replace("carbon-dioxide-oil-processing", "CO2-oil") for r in rec12}


def sh(w, r):
    s = w["status"].get(r, {})
    t = sum(s.values()) or 1
    wk = s.get("working", 0) / t
    fo = s.get("full_output", 0) / t
    return wk, 1 - wk - fo, fo, t / NSUB


def cell(w, r):
    wk, sh_, fo, n = sh(w, r)
    return "%d/%d/%d" % (round(100 * wk), round(100 * sh_), round(100 * fo))


L = ["# Start-up analysis, stage 2 balancers run 1 (read only, no game run)", "",
     "Source: `run_warmup_windows.json` (windows 1-30, the warm-up) and `run.json` `windows` (windows 31-150, the 2 hour run), each window 60 game seconds, machine statuses sampled 6 times per window. Overall window k = minute k. Run 7 (`../run7`) for comparison: warm-up 11 windows then 120.", ""]
L += ["## Summary of the data", ""]
brains = [w["brains"] / 60 for w in W]
mw = [w["power"]["demand"] for w in W]
b7 = [w["brains"] / 60 for w in W7]
mw7 = [w["power"]["demand"] for w in W7]
L += ["| minutes | balancers run 1: brains/s | MW | run 7: brains/s | MW |", "|---|---|---|---|---|"]
for a, b in ((1, 10), (11, 20), (21, 30), (31, 45), (46, 60), (61, 90), (91, 120), (121, 150)):
    f = lambda s, a=a, b=b: sum(s[a - 1:b]) / len(s[a - 1:b])
    L.append("| %d-%d | %.3f | %.0f | %.3f | %.0f |" % (a, b, f(brains), f(mw), f(b7), f(mw7)))
L += ["", "Brains per second and power for each of the first 30 windows, then the 12 recipes: cell = working% / item-or-fluid-short% / full-output% of the machine samples (machines per recipe in the header).", ""]
n_of = {r: round(sh(W[0], r)[3]) for r in rec12}
L += ["| min | brains/s | MW | " + " | ".join("%s (%d)" % (short_names[r], n_of[r]) for r in rec12) + " |", "|---|---|---|" + "---|" * len(rec12)]
for i in range(30):
    w = W[i]
    L.append("| %d | %.2f | %.0f | " % (i + 1, w["brains"] / 60, w["power"]["demand"]) + " | ".join(cell(w, r) for r in rec12) + " |")
L += ["", "Same 12 recipes, run 7 (first 11 windows are its warm-up):", "", "| min | brains/s | MW | " + " | ".join(short_names[r] for r in rec12) + " |", "|---|---|---|" + "---|" * len(rec12)]
for i in range(12):
    w = W7[i]
    L.append("| %d | %.2f | %.0f | " % (i + 1, w["brains"] / 60, w["power"]["demand"]) + " | ".join(cell(w, r) for r in rec12) + " |")

# crafts/s of the 12 recipes against steady
steady = lambda r, S, lo: statistics.median(w["crafts_s"].get(r, 0) for w in S[lo:])
L += ["", "## Crafts per second of the 12 recipes as a share of their steady value (median of minutes 91-150), every 3rd minute of the first 45", "",
      "| min | " + " | ".join(short_names[r] for r in rec12) + " |", "|---|" + "---|" * len(rec12)]
st = {r: steady(r, W, 90) for r in rec12}
for i in range(0, 45, 3):
    L.append("| %d | " % (i + 1) + " | ".join("%.2f" % (W[i]["crafts_s"].get(r, 0) / st[r] if st[r] else 0) for r in rec12) + " |")
L += ["", "Steady crafts/s (median min 91-150): " + ", ".join("%s %.1f" % (short_names[r], st[r]) for r in rec12), ""]

# (2) fluids and feeds
L += ["## Fluids, feeds and ore belts", ""]
L += ["The sampler of this run has no per-feed-port data (the 98 ports) and no distributor output belts: the factory-style belt-end probes were never part of the stage 2 sampler. What exists: fill per fluid, ore belt fill per tile, drill status, and the petroleum gas probe at three fixed tiles."]
fl = collections.defaultdict(list)
for w in W:
    for k, v in w["fluid_levels"].items():
        fl[k].append(v["fill"])
L += ["", "| fluid | fill min 1-30 | mean 1-30 | min 91-150 | mean 91-150 |", "|---|---|---|---|---|"]
for k, v in sorted(fl.items()):
    if len(v) == len(W):
        L.append("| %s | %.2f | %.2f | %.2f | %.2f |" % (k, min(v[:30]), sum(v[:30]) / 30, min(v[90:]), sum(v[90:]) / 60))
L += ["", "**Petroleum gas feed probe (547/549/551) read 0.0 in every window, in the whole run.** The sampler looks for a pipe at (272.5, 459.5), (288.5, 459.5) and (304.5, 459.5), the positions of run 7's layout. In `final_s2.json` (md5 e54c190f) there is no pipe at the first and third tile and a belt at the second, so the probe reads an empty tile: **an artefact, not a petroleum gas shortage** (plastic bar and the other petroleum gas recipes are not among the late recipes). The probe needs the new positions.", ""]
ore = collections.defaultdict(list)
for w in W:
    for k, v in w["ore_per_drill"].items():
        ore[k].append(v["mean"])
L += ["Ore drills: mean items per second per drill, first 30 windows against windows 91-150 (a drill is limited by the space on its belt, not by the ore), and the share of drills waiting for space:", "", "| ore | min 1-30 | mean 1-30 | mean 91-150 |", "|---|---|---|---|"]
for k, v in sorted(ore.items()):
    v = [x for x in v]
    L.append("| %s | %s | %.1f | %.1f |" % (k.replace("creative-mod_infinite-", ""), "%.1f" % min(v[:30]), sum(v[:30]) / 30, sum(v[90:]) / 60))
dw = lambda w: w["drill_status"].get("waiting_for_space_in_destination", 0) / max(sum(w["drill_status"].values()), 1)
L += ["", "Drills waiting for space: windows 1-30 mean %.0f%%, 91-150 mean %.0f%%." % (100 * sum(dw(w) for w in W[:30]) / 30, 100 * sum(dw(w) for w in W[90:]) / 60), ""]

# (3) first steady window per recipe, grouped
need_steady = lambda S, lo, r: statistics.median(w["crafts_s"].get(r, 0) for w in S[lo:])


def first_steady(S, r, lo):
    t = need_steady(S, lo, r)
    if t <= 0:
        return None
    for i in range(len(S) - 3):
        if all(S[j]["crafts_s"].get(r, 0) >= 0.97 * t for j in range(i, i + 4)):
            return i + 1
    return None


def group(r):
    if r in ("copper-plate", "iron-plate", "steel-plate") or r.endswith("-plate"):
        return "smelting"
    if r in ("bob-brine", "water", "pure-water", "bob-pure-water") or "pump" in r:
        return "waterworks"
    if "oil" in r or "cracking" in r or "refin" in r or r in ("sulfur", "bob-sulfur-3") or "petroleum" in r or "sweeten" in r:
        return "oilfield / oil processing"
    return "chemistry"


allr = sorted(W[-1]["crafts_s"])
res = {}
for r in allr:
    a, b = first_steady(W, r, 90), first_steady(W7, r, 71) if r in W7[-1]["crafts_s"] else None
    res[r] = (a, b)
L += ["## (3) First minute each stage 2 recipe stays at 97% of its steady rate (4 windows in a row)", "",
      "Steady = median over the last 60 windows of the run. Run 7 in the last column (its minute counting starts at its own warm-up).", "",
      "| group | recipe | balancers run 1 | run 7 |", "|---|---|---|---|"]
for r, (a, b) in sorted(res.items(), key=lambda kv: (group(kv[0]), kv[1][0] or 999)):
    L.append("| %s | %s | %s | %s |" % (group(r), r, a, b))
L += ["", "Group view (minute by which 90% of the group's recipes are steady, balancers run 1 / run 7):", ""]
for g in sorted({group(r) for r in allr}):
    xs = sorted((res[r][0] or 999) for r in allr if group(r) == g)
    ys = sorted((res[r][1] or 999) for r in allr if group(r) == g)
    L.append("- %s: %d recipes, 90%% steady by minute %s / %s" % (g, len(xs), xs[int(0.9 * len(xs)) - 1], ys[int(0.9 * len(ys)) - 1]))
# ore, water, crude
def first_level(S, f, lo):
    t = statistics.median(f(w) for w in S[lo:])
    for i in range(len(S) - 3):
        if all(f(S[j]) >= 0.97 * t for j in range(i, i + 4)):
            return i + 1
L += ["- ore fields (total items/s from all drills): steady by minute %s / %s" % (first_level(W, lambda w: sum(v["total"] for v in w["ore_per_drill"].values()), 90), first_level(W7, lambda w: sum(v["total"] for v in w["ore_per_drill"].values()), 71)),
      "- waterworks (water used /s): steady by minute %s / %s" % (first_level(W, lambda w: w["fluid_flows"]["water"]["used_s"], 90), first_level(W7, lambda w: w["fluid_flows"]["water"]["used_s"], 71)),
      "- oilfield (crude /s): steady by minute %s / %s" % (first_level(W, lambda w: w["crude_s"], 90), first_level(W7, lambda w: w["crude_s"], 71)), ""]

# (4) producer blocked while consumer starved
m = json.load(open(MERGED))["recipe"]
prod = collections.defaultdict(list)
for n in allr:
    rr = m.get(n)
    if not rr:
        continue
    for x in rr.get("results") or rr.get("result") or []:
        prod[x["name"] if isinstance(x, dict) else x].append(n)
flags = collections.defaultdict(list)  # (producer, consumer, item) -> windows
for i, w in enumerate(W[:60]):
    for c in allr:
        wk, shd, fo, n = sh(w, c)
        if shd < 0.30 or n < 1:
            continue
        rr = m.get(c) or {}
        for ing in rr.get("ingredients") or []:
            if ing.get("type") == "fluid":
                continue
            for p in prod.get(ing["name"], []):
                if p == c:
                    continue
                pw, ps, pf, pn = sh(w, p)
                if pf > 0.30:
                    flags[(p, c, ing["name"])].append(i + 1)
L += ["## (4) Producer output-blocked while its consumer is starved (proxy for a distribution or lane limit)", "",
      "The stage 2 sampler has no distributor data, so this uses recipes: a consumer with more than 30% shortage samples in a window whose item producer had more than 30% full-output samples in the same window. Windows 1-60.", "",
      "| producer | consumer | item | first window | windows flagged (of 60) |", "|---|---|---|---|---|"]
for (p, c, it), ws in sorted(flags.items(), key=lambda kv: (kv[1][0], -len(kv[1])))[:25]:
    L.append("| %s | %s | %s | %d | %d |" % (p, c, it, ws[0], len(ws)))
L += ["", "Which of these pass through a balancer is not in the data; that needs the server (belt-end probes on the stage 2 distributors)."]
open(os.path.join(HERE, "summary.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
print(len(L), "lines")
