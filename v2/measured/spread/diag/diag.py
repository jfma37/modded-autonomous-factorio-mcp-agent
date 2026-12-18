"""Read-only diagnostic of the 1.0 /s cap in the tested factory (balancer build, 52,319 entities).
Warm up to a 60 s window >= 0.98 brains/s, then 30 windows of 60 s x 6 sub-samples: per-machine status of the
target recipes, lane counts on the input belt ends, per-end counts on distributor outputs, ingredient inventories of the 6 brain assemblers."""
import collections
from sampler import *

NWIN = 30
TARGET = ["bob-robot-brain-4", "bob-advanced-processing-unit", "processing-unit", "advanced-circuit", "electronic-circuit",
          "cp-advanced-circuit-board", "cp-processing-board", "cp-advanced-processing-board", "bob-circuit-board",
          "bob-superior-circuit-board", "bob-multi-layer-circuit-board", "bob-module-case", "bob-solder"]
IN_DST = {"8:robot_brain_4", "8:module_case", "7:processing_unit", "7:advanced_circuit", "7:advanced_processing_unit", "7:electronic_circuit", "6:cp_advanced_board"}
DIST = ["bob-solder", "bob-advanced-processing-unit", "processing-unit", "electronic-circuit", "advanced-circuit", "bob-circuit-board", "cp-advanced-circuit-board"]

r = connect()
meter = Meter(r)
lua(r, "game.speed=1000")
warm, ok = [], False
for i in range(1, 16):
    w, _, _ = meter.window()
    warm.append({"minute": i, "brains": w["brains"], "MW": round(w["power"]["demand"], 1)})
    print("warm", i, w["brains"], flush=True)
    if w["brains"] >= 59:
        ok = True
        break
print("warm-up reached 0.98:", ok, flush=True)

idx = {t: [i for i, m in enumerate(meter.machines) if m["rec"] == t] for t in TARGET}
for t in TARGET:
    idx[t].sort(key=lambda i: (meter.machines[i]["y"], meter.machines[i]["x"]))
brain_idx = idx["bob-robot-brain-4"]
ends = meter.ends
in_ends = [j for j, e in enumerate(ends) if e["dst"] in IN_DST]
dist_ends = [j for j, e in enumerate(ends) if e["src"].split("dist:")[-1] in DIST and e["src"].startswith("dist:")]
sel = sorted(set(in_ends + dist_ends))
print("machines", {t: len(v) for t, v in idx.items()}, "in-ends", len(in_ends), "dist-ends", len(dist_ends), flush=True)

lua(r, "storage.sel={%s}" % ",".join(str(j + 1) for j in sel))
lua(r, "storage.bm={%s}" % ",".join(str(i + 1) for i in brain_idx))

LANES = """local o={} for _,j in ipairs(storage.sel) do local b=storage.te[j] if b then o[#o+1]={b.get_transport_line(1).get_item_count(),b.get_transport_line(2).get_item_count()} else o[#o+1]={-1,-1} end end
rcon.print(helpers.table_to_json(o))"""
BRAIN = """local o={} for _,i in ipairs(storage.bm) do local e=storage.tm[i] local rc=e.get_recipe() local inv=e.get_inventory(defines.inventory.crafter_input) local t={st=e.status,ing={}}
for _,g in pairs(rc.ingredients) do t.ing[#t.ing+1]={n=g.name,need=g.amount,have=inv.get_item_count(g.name)} end o[#o+1]=t end rcon.print(helpers.table_to_json(o))"""

stat = {t: [collections.Counter() for _ in idx[t]] for t in TARGET}
lane_sum = [[0, 0, 0] for _ in sel]   # lane1 items, lane2 items, samples with 0 items on both
lane_n = 0
brain_miss = [collections.Counter() for _ in brain_idx]     # ingredient short (have < need) counts, any status
brain_miss_st = [collections.Counter() for _ in brain_idx]  # ingredient short while status item_ingredient_shortage
brain_names = [None] * len(brain_idx)
wins = []
out_started = True
lua(r, "game.tick_paused=true")
meter.last = meter.sample()
for win in range(NWIN):
    b0 = 0
    for _ in range(NSUB):
        step_ticks(r, SUB)
        cur = meter.sample()
        b0 += cur["brains"]
        for t in TARGET:
            for k, i in enumerate(idx[t]):
                stat[t][k][meter.status.get(cur["m"][2 * i], str(cur["m"][2 * i]))] += 1
        L = luaj(r, LANES)
        for j, (a, b) in enumerate(L):
            lane_sum[j][0] += a
            lane_sum[j][1] += b
            lane_sum[j][2] += (a + b) == 0
        lane_n += 1
        B = luaj(r, BRAIN)
        for k, m in enumerate(B):
            sname = meter.status.get(m["st"], str(m["st"]))
            for g in m["ing"]:
                brain_names[k] = brain_names[k] or {}
                brain_names[k][g["n"]] = g["need"]
                if g["have"] < g["need"]:
                    brain_miss[k][g["n"]] += 1
                    if sname == "item_ingredient_shortage":
                        brain_miss_st[k][g["n"]] += 1
    wins.append(b0)
    print("window", win + 1, "brains", b0, flush=True)
meter.restore_chests()
lua(r, "game.speed=1")

out = {"warmup": warm, "warm_reached": ok, "brains_per_window": wins, "brains_mean_per_s": sum(wins) / (NWIN * 60.0), "samples_per_machine": NWIN * NSUB}
out["machines"] = {t: [{"x": meter.machines[i]["x"], "y": meter.machines[i]["y"], **{s: round(n / (NWIN * NSUB), 3) for s, n in stat[t][k].items()}} for k, i in enumerate(idx[t])] for t in TARGET}
out["belts"] = [{"net": ends[j]["net"], "x": ends[j]["x"], "y": ends[j]["y"], "src": ends[j]["src"], "dst": ends[j]["dst"], "port": ends[j]["dst_port"], "rate": ends[j]["rate"], "items": ends[j]["items"],
                 "lane1_mean": round(lane_sum[n][0] / lane_n, 2), "lane2_mean": round(lane_sum[n][1] / lane_n, 2), "empty_share": round(lane_sum[n][2] / lane_n, 3)} for n, j in enumerate(sel)]
out["brain_assemblers"] = [{"x": meter.machines[i]["x"], "y": meter.machines[i]["y"], "ingredients_needed": brain_names[k], "samples": NWIN * NSUB,
                            "short_any_status": dict(brain_miss[k]), "short_while_item_shortage": dict(brain_miss_st[k]), "status": dict(stat["bob-robot-brain-4"][k])} for k, i in enumerate(brain_idx)]
dump("diag.json", out)
print("done")
