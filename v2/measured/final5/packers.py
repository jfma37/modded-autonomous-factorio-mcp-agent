"""Every lane packer instance at steady state: packed-belt lane rates against design, inserter status histograms,
and the rates of its two input belts. Read only: steps the game 4 ticks at a time, changes no entity."""
import collections
from common import *

SECONDS = 120
H = json.load(open(os.path.join(V2, "handover", "handover.json")))
R = json.load(open(os.path.join(V2, "assembly", "final_routes.json")))
ends = json.load(open(os.path.join(HERE, "ends.json")))
design = {str(p["id"]): p for p in H["packers"]}
packers = {k: v for k, v in R["place"].items() if k.startswith("pack")}
spec = lambda name: design[name.split("@")[0][4:]]

probes = []
for e in ends:
    for who, kind in ((e["src"], "out"), (e["dst"], "in")):
        if who.startswith("pack"):
            tiles = [[t[0] + 0.5, t[1] + 0.5] for t in R["belts"][str(e["net"])]][::-1]
            if kind == "out":  # curved tiles only: walk on into the consumer's column
                x, y = tiles[0]
                tiles += [[x, y + k] for k in range(1, 9)]
            probes.append({"packer": who, "kind": kind, "side": e["dst_port"] if kind == "in" else "O", "net": e["net"], "tiles": tiles[:80]})

r = connect()
lstr = lambda s: "helpers.json_to_table([==[%s]==])" % json.dumps(s, separators=(",", ":"))
lua(r, "storage.pk={probes={},ins={},n=0}")
for i in range(0, len(probes), 10):
    lua(r, """local s=game.surfaces.nauvis for _,p in pairs(%s) do local b={seen={{},{}},count={{_=0},{_=0}},found=false}
for _,t in ipairs(p.tiles) do local e=s.find_entities_filtered{position=t,type='transport-belt'}[1]
if e and e.belt_shape=='straight' then b.e=e b.found=true break end end storage.pk.probes[#storage.pk.probes+1]=b end""" % lstr(probes[i:i + 10]))
mirrored = {"pack%s@%s:%s:%s" % (p["id"], u.split(" ")[1], u.split(" ")[2], u.split("=")[1])
            for p in H["packers"] for j, u in enumerate(p["used_by"]) if j % 2}
assert mirrored <= set(packers), mirrored - set(packers)
for name, (x, y) in packers.items():
    west, east = ("Q", "P") if name in mirrored else ("P", "Q")
    lua(r, """local s=game.surfaces.nauvis for _,e in pairs(s.find_entities_filtered{type='inserter',area={{%d,%d},{%d,%d}}}) do
storage.pk.ins[#storage.pk.ins+1]={e=e,packer='%s',side=(e.position.x<%f and '%s' or '%s'),hist={}} end""" % (x, y, x + 5, y + spec(name)["height"], name, x + 2.5, west, east))

SAMPLE = """local g=storage.pk g.n=g.n+1 local first=(g.n==1)
for _,b in ipairs(g.probes) do if b.e then for l=1,2 do local now={}
for _,d in pairs(b.e.get_transport_line(l).get_detailed_contents()) do now[d.unique_id]=true
if not first and not b.seen[l][d.unique_id] then local nm=d.stack.name b.count[l][nm]=(b.count[l][nm] or 0)+d.stack.count end end b.seen[l]=now end end end
if not first then for _,i in ipairs(g.ins) do local k=tostring(i.e.status) i.hist[k]=(i.hist[k] or 0)+1 end end
rcon.print(game.tick)"""
paused_before = lua(r, "rcon.print(tostring(game.tick_paused))") == "true"
try:
    lua(r, "game.tick_paused=true game.speed=1000")
    first = int(lua(r, SAMPLE))
    for _ in range(SECONDS * 15):
        step_ticks(r, 4)
        last = int(lua(r, SAMPLE))
    names = luaj(r, "local t={} for k,v in pairs(defines.entity_status) do t[tostring(v)]=k end rcon.print(helpers.table_to_json(t))")
    got = []
    for i in range(1, len(probes) + 1, 20):
        got += luaj(r, """local o={} for j=%d,math.min(%d,#storage.pk.probes) do local b=storage.pk.probes[j]
o[#o+1]={found=b.found,count=b.count} end rcon.print(helpers.table_to_json(o))""" % (i, i + 19))
    ins = []
    n = int(lua(r, "rcon.print(#storage.pk.ins)"))
    for i in range(1, n + 1, 50):
        ins += luaj(r, """local o={} for j=%d,math.min(%d,#storage.pk.ins) do local q=storage.pk.ins[j]
o[#o+1]={packer=q.packer,side=q.side,x=q.e.position.x,y=q.e.position.y,hist=q.hist} end rcon.print(helpers.table_to_json(o))""" % (i, i + 49))
finally:
    lua(r, "storage.pk=nil game.speed=1 game.tick_paused=%s" % ("true" if paused_before else "false"))
secs = (last - first) / 60

for p, g in zip(probes, got):
    p.pop("tiles")
    p["found"] = g["found"]
    p["rate"] = {str(l + 1): {k: round(v / secs, 3) for k, v in c.items() if k != "_"} for l, c in enumerate(g["count"])}
for q in ins:
    total = sum(q["hist"].values())
    q["hist"] = {names[k]: round(v / total, 4) for k, v in q["hist"].items()}

rows = []
for name in packers:
    d = spec(name)
    row = {"packer": name, "type": name.split("@")[0]}
    for side in "PQ":
        item, want = d[side], d["rate_" + side]
        out = next(p for p in probes if p["packer"] == name and p["kind"] == "out")
        got_out = sum(out["rate"][l].get(item, 0) for l in "12")
        got_in = sum(sum(p["rate"][l].get(item, 0) for l in "12") for p in probes if p["packer"] == name and p["side"] == side)
        hist = collections.Counter()
        mine = [q for q in ins if q["packer"] == name and q["side"] == side]
        for q in mine:
            for k, v in q["hist"].items():
                hist[k] += v / len(mine)
        row[side] = {"item": item, "design": round(want, 3), "packed": round(got_out, 3), "ratio": round(got_out / want, 4),
                     "lanes": [l for l in "12" if item in out["rate"][l]], "input": round(got_in, 3), "inserters": len(mine),
                     "status": {k: round(v, 3) for k, v in hist.most_common()}}
    rows.append(row)
dump("packers.json", {"seconds": secs, "packers": rows, "probes": probes, "inserters": ins})

low = [(row, s) for row in rows for s in "PQ" if row[s]["ratio"] < 0.98]
fmt = lambda h: ", ".join("%s %.0f%%" % (k.replace("waiting_for_", "wait "), 100 * v) for k, v in h.items())
L = ["# Lane packers, %.0f game seconds after the 2 hour run" % secs, "",
     "%d instances. Packed-belt item rate per side against design; %d sides below 98%%. Probes without a straight tile: %d." %
     (len(rows), len(low), sum(not p["found"] for p in probes)), "",
     "| packer | side | item | design /s | packed /s | ratio | lane | input /s | inserters | inserter status (mean of the side) |",
     "|---|---|---|---|---|---|---|---|---|---|"]
L += ["| %s | %s | %s | %.2f | %.2f | %.3f | %s | %.2f | %d | %s |" %
      (row["packer"], s, row[s]["item"], row[s]["design"], row[s]["packed"], row[s]["ratio"], "+".join(row[s]["lanes"]),
       row[s]["input"], row[s]["inserters"], fmt(row[s]["status"])) for row in rows for s in "PQ"]
open(os.path.join(HERE, "packers.md"), "w").write("\n".join(L) + "\n")
print("secs", secs, "packers", len(rows), "sides below 98%:", len(low), "no tile:", sum(not p["found"] for p in probes))
for row, s in low[:20]:
    print(row["packer"], s, row[s]["item"], row[s]["design"], row[s]["packed"], fmt(row[s]["status"]))
