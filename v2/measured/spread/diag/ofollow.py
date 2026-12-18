"""Read-only follow-up: which ingredient is missing in the starving machines (30 windows x 6 sub-samples)."""
import collections
from sampler import *
NWIN = 30
TARGET = ["cp-advanced-circuit-board", "advanced-circuit", "processing-unit", "bob-advanced-processing-unit", "electronic-circuit", "cp-processing-board", "cp-advanced-processing-board"]
COLS = [109, 123, 137, 151]
r = connect()
n_ent = int(lua(r, "rcon.print(#game.surfaces.nauvis.find_entities())"))
print("entities in world", n_ent, flush=True)
meter = Meter(r)
lua(r, "game.speed=1000")
for i in range(1, 16):
    w, _, _ = meter.window()
    print("warm", i, w["brains"], flush=True)
    if w["brains"] >= 59:
        break
idx = {t: sorted([i for i, m in enumerate(meter.machines) if m["rec"] == t], key=lambda i: (meter.machines[i]["x"], meter.machines[i]["y"])) for t in TARGET}
allidx = [i for t in TARGET for i in idx[t]]
lua(r, "storage.ti={%s}" % ",".join(str(i + 1) for i in allidx))
MISS = """local o={} for _,i in ipairs(storage.ti) do local e=storage.tm[i] local rc=e.get_recipe() local inv=e.get_inventory(defines.inventory.crafter_input) local t={}
for _,g in pairs(rc.ingredients) do if g.type=='item' and inv.get_item_count(g.name)<g.amount then t[#t+1]=g.name end end o[#o+1]=t end rcon.print(helpers.table_to_json(o))"""
# belt ends of the cp_advanced_board block: columns k=0..3: pack3 in(0+14k), BEC in(6+14k), EC in(7+14k), pack4 in(13+14k)
ends = meter.ends
cols_ends = {}
for j, e in enumerate(ends):
    if e["dst"] == "6:cp_advanced_board" and isinstance(e["dst_port"], str) and e["dst_port"].startswith("in"):
        cols_ends[int(e["dst_port"][2:])] = j
want = {x: [cols_ends[p + 14 * k] for p in (0, 6, 7, 13)] for k, x in enumerate(COLS)}
bel = sorted({j for v in want.values() for j in v})
lua(r, "storage.sel={%s}" % ",".join(str(j + 1) for j in bel))
LANES = """local o={} for _,j in ipairs(storage.sel) do local b=storage.te[j] if b then o[#o+1]={b.get_transport_line(1).get_item_count(),b.get_transport_line(2).get_item_count()} else o[#o+1]={-1,-1} end end rcon.print(helpers.table_to_json(o))"""
pos = {i: k for k, i in enumerate(allidx)}
st = collections.defaultdict(collections.Counter)      # machine idx -> status counts
short_n = collections.Counter()                         # machine idx -> shortage samples
miss = collections.defaultdict(collections.Counter)    # machine idx -> ingredient -> missing in shortage samples
lanes = {j: [0, 0, 0, 0, 0] for j in bel}               # lane1 sum, lane2 sum, lane1 empty, lane2 empty, both empty
nl = 0
lua(r, "game.tick_paused=true")
meter.last = meter.sample()
for win in range(NWIN):
    for _ in range(NSUB):
        step_ticks(r, SUB)
        cur = meter.sample()
        M = luaj(r, MISS)
        for i in allidx:
            s = meter.status.get(cur["m"][2 * i], str(cur["m"][2 * i]))
            st[i][s] += 1
            if s == "item_ingredient_shortage":
                short_n[i] += 1
                for name in M[pos[i]]: miss[i][name] += 1
        L = luaj(r, LANES)
        for j, (a, b) in zip(bel, L):
            q = lanes[j]; q[0] += a; q[1] += b; q[2] += a == 0; q[3] += b == 0; q[4] += (a + b) == 0
        nl += 1
    print("window", win + 1, flush=True)
meter.restore_chests(); lua(r, "game.speed=1")
S = NWIN * NSUB
def mrec(i):
    m = meter.machines[i]; sn = short_n[i]
    return {"x": m["x"], "y": m["y"], "short_share": round(sn / S, 3), "working": round(st[i]["working"] / S, 3),
            "missing_share_of_shortage": {k: round(v / sn, 3) for k, v in miss[i].items()} if sn else {}}
out = {"entities": n_ent, "samples": S, "recipes": {}, "columns": {}, "belts": {}}
for t in TARGET:
    tot = sum(short_n[i] for i in idx[t]); n = len(idx[t])
    ing = collections.Counter()
    for i in idx[t]:
        for k, v in miss[i].items(): ing[k] += v
    out["recipes"][t] = {"machines": n, "short_share": round(tot / (n * S), 4), "missing_share_of_shortage": {k: round(v / tot, 3) for k, v in ing.items()} if tot else {},
                         "machines_detail": [mrec(i) for i in idx[t]]}
cp = idx["cp-advanced-circuit-board"]
for x in COLS:
    ms = sorted([i for i in cp if abs(meter.machines[i]["x"] - x) <= 1], key=lambda i: meter.machines[i]["y"])
    if not ms: continue
    sel = {"first": ms[0], "middle": ms[len(ms) // 2], "last": ms[-1]}
    tot = collections.Counter(); sn = 0
    for i in ms:
        sn += short_n[i]
        for k, v in miss[i].items(): tot[k] += v
    out["columns"][str(x)] = {"machines": len(ms), "short_share": round(sn / (len(ms) * S), 3), "missing_share_of_shortage": {k: round(v / sn, 3) for k, v in tot.items()} if sn else {},
                              **{k: mrec(i) for k, i in sel.items()}}
for x, js in want.items():
    out["belts"][str(x)] = [{"dst_port": ends[j]["dst_port"], "x": ends[j]["x"], "y": ends[j]["y"], "src": ends[j]["src"], "lane1_mean": round(lanes[j][0] / nl, 2), "lane2_mean": round(lanes[j][1] / nl, 2),
                             "lane1_empty": round(lanes[j][2] / nl, 3), "lane2_empty": round(lanes[j][3] / nl, 3), "both_empty": round(lanes[j][4] / nl, 3)} for j in js]
dump("ofollow.json", out)
print("done")
