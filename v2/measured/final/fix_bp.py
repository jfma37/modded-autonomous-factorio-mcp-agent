"""final.txt stores temperature 15 for every infinity pipe; the game drops the pipe (import_stack returns -1)
where the fluid's own temperature range starts higher. Writes final_import.txt with each pipe at its fluid's
default temperature; nothing else changes. final.txt stays as it is."""
import base64, zlib
from common import *

r = connect()
d = json.loads(zlib.decompress(base64.b64decode(open(os.path.join(V2, "assembly", "final.txt")).read().strip()[1:])))
pipes = [e for e in d["blueprint"]["entities"] if e["name"] == "infinity-pipe"]
fluids = sorted({p["infinity_settings"]["name"] for p in pipes})
temps = luaj(r, "local t={} for _,n in pairs({%s}) do local f=prototypes.fluid[n] t[n]={f.default_temperature,f.max_temperature} end rcon.print(helpers.table_to_json(t))"
             % ",".join("'%s'" % f for f in fluids))
changed = []
for p in pipes:
    s = p["infinity_settings"]
    t = temps[s["name"]][0]
    if s.get("temperature") != t:
        changed.append({"fluid": s["name"], "x": p["position"]["x"], "y": p["position"]["y"], "was": s.get("temperature"), "now": t})
        s["temperature"] = t
out = "0" + base64.b64encode(zlib.compress(json.dumps(d, separators=(",", ":")).encode(), 9)).decode()
open(os.path.join(HERE, "final_import.txt"), "w").write(out)
dump("import_fix.json", {"fluid_temperatures": temps, "changed": changed})
print(temps, len(changed))
