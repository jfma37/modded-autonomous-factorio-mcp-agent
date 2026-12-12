"""Step 2: do the stored pole wires survive an import? Slice 8, two import methods, at two spots."""
from common import *

r = conn()
out = {"blueprint_wires": len(bp_json("8")["wires"])}
for method, corner in (("revive", (400, 400)), ("bridge", (400, 340))):
    reply = import_blueprint(r, "8", corner, method)
    rep = pole_report(r, area_lua("8", corner))
    rep["import_reply"] = reply.strip()
    out[method] = rep
    print(method, rep)
json.dump(out, open(os.path.join(HERE, "wires.json"), "w"), indent=1)
