"""Print the per-lane tables from diag2.json."""
import collections, json, os
HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(HERE, "diag2.json")))
sec = d["rate_window_ticks"] / 60
sn = d["status_names"]
short = lambda n: n.replace("bob-", "").replace("-electronic-components", "-comp").replace("-electronics", "-el")


def lst(v):
    return v if isinstance(v, list) else []


def hist(h):
    t = sum(h.values()) or 1
    return " ".join("%s %d%%" % (sn[k], round(100 * v / t)) for k, v in sorted(h.items(), key=lambda kv: -kv[1]))


def need(p):
    return sum(p["need"].values()) if isinstance(p["need"], dict) else p["need"]


def lane(p, l):
    names = p["names"][l]
    dens = p["occ"][l] / max(1, p["samples"]) / (4 * p["dens_tiles"])
    main = "+".join(short(k) for k in names) if isinstance(names, dict) else ""
    return p["rate"][l] / sec, dens, main


groups = collections.defaultdict(list)
for p in d["probes"]:
    groups[p["group"]].append(p)
for g, ps in groups.items():
    print("\n##", g, "(%d belts)" % len(ps))
    for p in sorted(ps, key=lambda p: (p["dst"], p["src_port"] or "", p["net"])):
        a, b = lane(p, 0), lane(p, 1)
        print("net%-4d %-28s>%-28s need %5.1f | L %5.1f/s d%3d%% %-22s| R %5.1f/s d%3d%% %-22s| sum %5.1f" % (
            p["net"], short(p["src"] + " " + (p["src_port"] or ""))[-28:], short(p["dst"] + " " + p["dst_port"])[-28:], need(p),
            a[0], round(a[1] * 100), a[2], b[0], round(b[1] * 100), b[2], a[0] + b[0]))
    ra = [lane(p, 0) for p in ps]
    rb = [lane(p, 1) for p in ps]
    print("TOTAL need %.1f L %.1f R %.1f sum %.1f" % (sum(need(p) for p in ps), sum(x[0] for x in ra), sum(x[0] for x in rb), sum(x[0] for x in ra + rb)))

print("\n## packer inserters")
agg = collections.defaultdict(lambda: collections.Counter())
for i in d["inserters"]:
    agg[(i["packer"], i["side"])].update(i["hist"])
for k, v in sorted(agg.items()):
    print(k[0].replace("6:cp_", ""), k[1], hist(v))

print("\n## machines")
by = collections.defaultdict(list)
for m in d["machines"]:
    by[m["recipe"]].append(m)
for rc, ms in by.items():
    h, s = collections.Counter(), collections.Counter()
    for m in ms:
        h.update(m["hist"])
        if isinstance(m["short"], dict):
            s.update(m["short"])
    n = sum(h.values()) / len(ms)
    print(rc, len(ms), hist(h), "| mean machines short:", {short(k): round(v / n, 1) for k, v in s.items()})
    ih, oh, lanes, sn_total = collections.Counter(), collections.Counter(), collections.Counter(), 0
    for m in ms:
        for i in lst(m["ins"]):
            ih.update(i["hist"])
        for i in lst(m["outs"]):
            oh.update(i["hist"])
    print("   in-inserters:", hist(ih))
    print("   out-inserters:", hist(oh))

# input belts of the cp board machines while they are short
print("\n## cp board machines missing integrated electronics: belt tile at the inserter pickup")
for rc in ("cp-processing-board", "cp-advanced-processing-board"):
    for item in ("bob-integrated-electronics", "bob-processing-electronics"):
        ms = [m for m in by[rc] if isinstance(m["short"], dict) and m["short"].get(item)]
        if not ms:
            continue
        tot, L, R, ih = 0, collections.Counter(), collections.Counter(), collections.Counter()
        empt = collections.Counter()
        for m in ms:
            for i in lst(m["ins"]):
                if not i.get("short_n"):
                    continue
                tot += i["short_n"]
                ih.update(i["hist"])
                lanes = i["lane"] if isinstance(i["lane"], list) else [i["lane"]["1"], i["lane"]["2"]]
                for l, c in ((0, L), (1, R)):
                    if isinstance(lanes[l], dict):
                        c.update(lanes[l])
        print(rc, "short", short(item), "machines", len(ms), "inserter-samples", tot,
              "| left lane avg items/tile", {short(k): round(v / tot, 2) for k, v in L.items()},
              "| right", {short(k): round(v / tot, 2) for k, v in R.items()}, "|", hist(ih))
        xs = collections.Counter()
        for m in by[rc]:
            if isinstance(m["short"], dict):
                xs[m["x"]] += m["short"].get(item, 0)
        print("   short samples by column x:", dict(sorted((k, v) for k, v in xs.items() if v)))
