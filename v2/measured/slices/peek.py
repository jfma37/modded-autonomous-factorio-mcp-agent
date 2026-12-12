"""Read the windows finished so far from the still-growing sample file."""
import gzip, sys, collections
from common import *
W = int(sys.argv[1])
S = []
with gzip.open(os.path.join(HERE, "raw_samples.jsonl.gz"), "rt") as f:
    try:
        head = json.loads(f.readline())
        for line in f:
            S.append(json.loads(line))
    except (EOFError, ValueError):
        pass
T0, WIN, M = head["T0"], head["WIN"], head["machines"]
NAME = {int(k): v for k, v in head["status_names"].items()}
print("samples", len(S), "windows complete", (S[-1]["tick"] - T0) // WIN)
a = next(i for i, s in enumerate(S) if s["tick"] >= T0 + (W - 1) * WIN)
b = next(i for i, s in enumerate(S) if s["tick"] >= T0 + W * WIN)
sec = (S[b]["tick"] - S[a]["tick"]) / 60
for ex in json.load(open(os.path.join(V2, "plan", "slices-game-test-expect.json"))):
    for rc in ex["recipes"]:
        idx = [i for i, m in enumerate(M) if m["k"] == ex["slice"] and m["rec"] == rc["recipe"]]
        if not idx:
            continue
        v = sum(S[b]["m"][2 * i + 1] - S[a]["m"][2 * i + 1] for i in idx) / sec
        c = collections.Counter(NAME[s["m"][2 * i]] for s in S[a:b] for i in idx)
        other = {k: n for k, n in c.items() if k != "working"}
        print(ex["slice"], rc["recipe"], len(idx), "need", rc["crafts_per_s_need"], "got", round(v, 3), round(100 * v / rc["crafts_per_s_need"], 2), other)
low = []
for i, m in enumerate(M):
    full = m["sp"] / m["en"] * (1 + m["pr"])
    p = 100 * (S[b]["m"][2 * i + 1] - S[a]["m"][2 * i + 1]) / sec / full
    if p < 99:
        low.append((m["k"], m["rec"], m["x"], m["y"], round(p, 1), dict(collections.Counter(NAME[s["m"][2 * i]] for s in S[a:b]))))
print("below 99%:", len(low))
for l in low[:20]:
    print(l)
pack = json.load(open(os.path.join(V2, "handover", "pack_harness_report.json")))["packers"]
for p in pack:
    i = p["id"] - 1
    print("pack", p["id"], [(p[s], p["design_" + s], round((S[b]["lanes"][i].get(p[s], 0) - S[a]["lanes"][i].get(p[s], 0)) / sec, 2)) for s in "PQ"])
print("sec", sec, "MW", round(sum(s["tot"] for s in S[a:b]) / (b - a), 1), "coal", min(s["coal"] for s in S[a:b]), max(s["coal"] for s in S[a:b]), "speed", {s["speed"] for s in S[a:b]})
