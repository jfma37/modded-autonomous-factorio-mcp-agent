"""Why does the west lane take less? For 30 s, sample the items on both lanes of the last two packed-belt tiles
before the sink loader: how many there are and how fast they move. Writes into pack5_variants2.json."""
import collections, time
from common import *

r = conn()
J = os.path.join(HERE, "pack5_variants2.json")
first = json.load(open(os.path.join(HERE, "pack5_variants.json")))["fidelity"]["offset"]
second = json.load(open(os.path.join(HERE, "pack5_variants2.json")))["fidelity"]["offset"]
BELTS = [("round 1 V2", first[0] + 10.5, first[1] + 4.5), ("round 2 W1", second[0] + 2.5, second[1] + 6.5)]
proto = json.loads(lua(r, 'local p=prototypes.entity["bob-ultimate-transport-belt"] rcon.print(helpers.table_to_json({speed=p.belt_speed}))'))
full = proto["speed"]  # tiles per tick

out = {"belt_speed_tiles_per_tick": full, "belts": []}
for label, x, y in BELTS:
    code = '''local s=game.surfaces.nauvis local o={tick=game.tick,t={}}
for i=0,1 do local b=s.find_entities_filtered{type="transport-belt",position={%f,%f+i},radius=0.3}[1]
 for n=1,2 do local l={} for _,d in pairs(b.get_transport_line(n).get_detailed_contents()) do l[#l+1]={d.unique_id,d.position,d.stack.count} end
  o.t[#o.t+1]={tile=i,line=n,items=l} end end
rcon.print(helpers.table_to_json(o))''' % (x, y)
    S, t0 = [], None
    while True:
        s = json.loads(lua(r, code))
        t0 = t0 or s["tick"]
        if not S or s["tick"] != S[-1]["tick"]:
            S.append(s)
        if s["tick"] >= t0 + 1800:
            break
    rows = []
    for k, (tile, line) in enumerate([(0, 1), (0, 2), (1, 1), (1, 2)]):
        counts, speeds = [], []
        prev = {}
        for s in S:
            items = s["t"][k]["items"] or []
            counts.append(sum(i[2] for i in items))
            now = {i[0]: (i[1], s["tick"]) for i in items}
            for u, (p, t) in now.items():
                if u in prev and 0 < t - prev[u][1] <= 6:
                    speeds.append(abs(p - prev[u][0]) / (t - prev[u][1]))
            prev = now
        rows.append({"tile": "upper" if tile == 0 else "last before loader", "lane": "east" if line == 1 else "west",
                     "samples": len(counts), "items_mean": round(sum(counts) / len(counts), 2), "items_min": min(counts),
                     "items_max": max(counts), "speed_pairs": len(speeds),
                     "speed_vs_belt_mean": round(sum(speeds) / len(speeds) / full, 3) if speeds else None,
                     "stopped_share": round(sum(v < 0.05 * full for v in speeds) / len(speeds), 3) if speeds else None,
                     "slow_share": round(sum(v < 0.9 * full for v in speeds) / len(speeds), 3) if speeds else None})
    out["belts"].append({"belt": label, "x": x, "tiles_y": [y, y + 1], "ticks": S[-1]["tick"] - S[0]["tick"], "rows": rows})
    print(label, "ticks", S[-1]["tick"] - S[0]["tick"])
    for row in rows:
        print("  ", row)
d = json.load(open(J))
d["lane_diagnostic"] = out
json.dump(d, open(J, "w"), indent=1)
