"""Where every belt net of the design ends (the tile in front of its consumer) and where each block stands, from the netlist and routes; needs v2/merged.json
(v2/tools/build_merged.py), no game. The files carry the blueprint's SHA-256: sampler.py and run.py refuse those of another build."""
from common import *
sys.path.insert(0, os.path.join(V2, "assembly"))
import model as Mo

sizes, protos, recipes, blocks, util = Mo.load_all(os.path.join(Mo.REPO, "data", "all-items.json"),
                                                   os.environ.get("MERGED_JSON", os.path.join(V2, "merged.json")), os.path.join(Mo.V2, "data", "linesheet-v2.json"))
nets, chk = Mo.build_netlist(blocks, sizes, os.path.join(Mo.V2, "handover"))
routes = json.load(open(os.path.join(V2, "assembly", DESIGN + "_routes.json")))
by_id = {str(n["id"]): n for n in nets}
ends = []
for nid, path in routes["belts"].items():
    n = by_id[nid]
    ends.append({"net": int(nid), "x": path[-1][0], "y": path[-1][1], "items": n["items"], "rate": n["rate"],
                 "src": n["src"][1] if n["src"][0] == "block" else "boundary", "src_port": n["src"][2] if len(n["src"]) > 2 else None,
                 "dst": n["dst"][1], "dst_port": n["dst"][2]})
dump("ends.json", {"blueprint_sha256": digest(), "ends": ends})
print(len(ends), "belt nets;", sum(e["src"].startswith("dist:") for e in ends), "distributor outputs")
routes_place = routes["place"]
dump("rects.json", {"blueprint_sha256": digest(), "rects": {k: [v[0], v[1], blocks[k].w, blocks[k].h] for k, v in routes_place.items() if k in blocks}})
print(len(routes_place), "placed blocks")
