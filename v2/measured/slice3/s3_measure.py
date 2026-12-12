"""Steps 5/6 data collection: warm up 120 game s, then sample ~2x per real second for 10 x 3600 ticks."""
import os, sys, json, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from rc import conn
r = conn()
code = "/sc " + open(os.path.join(HERE, "sample.lua")).read()
WARM, WIN, NWIN = 7200, 3600, 10
def snap(): return json.loads(r.run(code))
a = snap(); T0 = a["tick"] + max(0, WARM)   # warm-up counted from now
samples = []
print("start tick", a["tick"], "measure from", T0, flush=True)
end = T0 + WIN * NWIN
while True:
    s = snap()
    if s["tick"] >= T0: samples.append(s)
    if s["tick"] >= end: break
    if len(samples) % 60 == 0 and samples: print("tick", s["tick"], "done", round((s["tick"]-T0)/WIN,2), flush=True)
    time.sleep(0.4)
json.dump({"T0": T0, "WIN": WIN, "samples": samples}, open(os.path.join(HERE, "raw_samples.json"), "w"))
print("saved", len(samples), flush=True)
