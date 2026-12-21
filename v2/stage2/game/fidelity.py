"""Compare every entity on the v2 surface with the committed blueprint (all inserters, not only a sample); the factory runs it too.
Exit code 1 on any difference without a known harmless cause (fidelity_rules.py)."""
import collections
from common import *
from fidelity_rules import unexpected
from tesi.suite import load_context

r = connect()
HELPERS = ("assembler-lamp", "ee-infinity-loader-chest")  # hidden entities that mods add themselves

n = int(lua(r, """local s=game.surfaces.nauvis storage.tmp_f={} local hidden={%s}
for _,e in pairs(s.find_entities()) do if e.type~="character" and e.type~="resource" and not hidden[e.name] then storage.tmp_f[#storage.tmp_f+1]=e end end
rcon.print(#storage.tmp_f)""" % ",".join('["%s"]=true' % h for h in HELPERS)))
world = []
for i in range(1, n + 1, 1500):
    world += luaj(r, """local o={} for i=%d,math.min(%d,#storage.tmp_f) do local e=storage.tmp_f[i]
local t={n=e.name,x=e.position.x,y=e.position.y,d=e.direction}
if e.type=="assembling-machine" or e.type=="furnace" then local rc=e.get_recipe() t.recipe=rc and rc.name end
if e.type=="underground-belt" then t.type=e.belt_to_ground_type end
if e.type=="loader-1x1" or e.type=="loader" then t.type=e.loader_type local f={} for k=1,e.filter_slot_count do local v=e.get_filter(k)
 if v then f[#f+1]={index=k,name=type(v)=="table" and v.name or v} end end t.filters=f end
if e.name=="infinity-pipe" then local f=e.get_infinity_pipe_filter() if f then t.fluid=f.name t.mode=f.mode t.pct=f.percentage t.temp=f.temperature end end
if e.type=="inserter" then t.pick={e.pickup_position.x-e.position.x,e.pickup_position.y-e.position.y} t.drop={e.drop_position.x-e.position.x,e.drop_position.y-e.position.y} end
o[#o+1]=t end rcon.print(helpers.table_to_json(o))""" % (i, i + 1499))
lua(r, "storage.tmp_f=nil")

design = blueprint()["entities"]
key = lambda name, x, y: (name, round(x * 2), round(y * 2))
W = collections.defaultdict(list)
for t in world:
    W[key(t["n"], t["x"], t["y"])].append(t)

diff = collections.defaultdict(list)
checked = collections.Counter()


def bad(kind, e, got, want):
    diff[kind].append({"name": e["name"], "x": e["position"]["x"], "y": e["position"]["y"], "want": want, "got": got})


for e in design:
    k = key(e["name"], e["position"]["x"], e["position"]["y"])
    if not W[k]:
        bad("missing", e, None, "present")
        continue
    t = W[k].pop()
    checked["position"] += 1
    d = e.get("direction", 0)
    checked["direction"] += 1
    if t["d"] != d:
        bad("direction", e, t["d"], d)
    if "recipe" in e:
        checked["recipe"] += 1
        if t.get("recipe") != e["recipe"]:
            bad("recipe", e, t.get("recipe"), e["recipe"])
    if "type" in e:
        kind = "loader type" if "loader" in e["name"] else "underground belt type"
        checked[kind] += 1
        if t.get("type") != e["type"]:
            bad(kind, e, t.get("type"), e["type"])
    if "filters" in e:
        want = sorted((f["index"], f["name"]) for f in e["filters"])
        got = sorted((f["index"], f["name"]) for f in (t.get("filters") or []))
        checked["loader filters"] += 1
        if got != want:
            bad("filters", e, got, want)
    if "infinity_settings" in e:
        s = e["infinity_settings"]
        checked["infinity pipe fluid"] += 1
        got = (t.get("fluid"), t.get("mode"), t.get("pct"))
        if got != (s["name"], s["mode"], s["percentage"]):
            bad("infinity pipe", e, got, (s["name"], s["mode"], s["percentage"]))
        if t.get("temp") != s.get("temperature"):
            bad("infinity pipe temperature (expected, see import_fix.json)", e, t.get("temp"), s.get("temperature"))
    for field, short in (("pickup_position", "pick"), ("drop_position", "drop")):
        if field in e:
            v = e[field]
            v = (v["x"], v["y"]) if isinstance(v, dict) else tuple(v)
            checked["inserter " + field] += 1
            if max(abs(a - b) for a, b in zip(t[short], v)) > 0.01:
                bad(field, e, t[short], v)
extra = [t for v in W.values() for t in v]

nets = luaj(r, """local s=game.surfaces.nauvis local n,w,p={},0,0
for _,e in pairs(s.find_entities_filtered{type="electric-pole"}) do p=p+1 n[tostring(e.electric_network_id)]=(n[tostring(e.electric_network_id)] or 0)+1
 local c=e.get_wire_connector(defines.wire_connector_id.pole_copper,false) if c then w=w+c.connection_count end end
rcon.print(helpers.table_to_json({poles=p,networks=n,wires=w/2}))""")
counts = collections.Counter(t["n"] for t in world)
want_counts = collections.Counter(e["name"] for e in design)
rec = {
    "entities_design": len(design), "entities_world": len(world), "shift": [0, 0],
    "count_differences": {k: [want_counts.get(k, 0), counts.get(k, 0)] for k in set(counts) | set(want_counts) if counts.get(k, 0) != want_counts.get(k, 0)},
    "hidden_mod_entities_not_counted": list(HELPERS), "checked": dict(checked),
    "differences": {k: {"n": len(v), "items": v} for k, v in diff.items()}, "extra_in_world": extra,
    "electric": nets, "design_wires": len(blueprint().get("wires", [])),
}
ctx = load_context(os.path.join(REPO, "data", "all-items.json"))
rec["unexpected"] = unexpected(design, rec, ctx["protos"], ctx["recipes"])
dump("fidelity.json", rec)
print(json.dumps({k: rec[k] for k in ("entities_design", "entities_world", "count_differences", "checked", "electric", "design_wires")}))
print({k: v["n"] for k, v in rec["differences"].items()}, "extra", len(extra))
for k, v in rec["differences"].items():
    print(k, v["items"][:3])
if rec["unexpected"]:
    print("FAILED: unexpected differences", rec["unexpected"]); sys.exit(1)
print("fidelity passed: no unexpected differences")
