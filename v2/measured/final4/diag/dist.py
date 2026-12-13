"""Read only: per-lane flow and fill on every splitter of the electronic components distributor. Steps 2 ticks at a
time, changes no entity, restores the pause state."""
import json, os, sys, time
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
RUN4 = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(RUN4, "measured", "final4"))
from common import connect, lua, luaj, step_ticks

SECONDS = 60
R = json.load(open(os.path.join(RUN4, "assembly", "final_routes.json")))
x0, y0 = R["place"]["dist:bob-electronic-components"][:2]

r = None
for _ in range(120):
    try:
        r = connect()
        break
    except OSError:
        time.sleep(1)
paused_before = lua(r, "rcon.print(tostring(game.tick_paused))") == "true"
# splitter lines: 1,2 input A (lane L,R), 3,4 input B, 5,6 output A, 7,8 output B; plus the belt tiles
lua(r, """local s=game.surfaces.nauvis storage.dd={sp={},belt={},n=0}
for _,e in pairs(s.find_entities_filtered{type='splitter',area={{%d,%d},{%d,%d}}}) do
local t={e=e,seen={},rate={0,0,0,0,0,0,0,0},occ={0,0,0,0,0,0,0,0}} for i=1,8 do t.seen[i]={} end storage.dd.sp[#storage.dd.sp+1]=t end
for _,e in pairs(s.find_entities_filtered{type='transport-belt',area={{%d,%d},{%d,%d}}}) do
storage.dd.belt[#storage.dd.belt+1]={e=e,seen={{},{}},rate={0,0},occ={0,0}} end""" % ((x0, y0, x0 + 12, y0 + 17) * 2))
SAMPLE = """local g=storage.dd g.n=g.n+1 local first=(g.n==1)
for _,set in ipairs({{g.sp,8},{g.belt,2}}) do for _,t in ipairs(set[1]) do for i=1,set[2] do local now={}
for _,d in pairs(t.e.get_transport_line(i).get_detailed_contents()) do now[d.unique_id]=true
if not first and not t.seen[i][d.unique_id] then t.rate[i]=t.rate[i]+d.stack.count end t.occ[i]=t.occ[i]+d.stack.count end t.seen[i]=now end end end"""
try:
    lua(r, "game.tick_paused=true game.speed=1000")
    first = int(lua(r, "rcon.print(game.tick)"))
    lua(r, SAMPLE)
    for k in range(SECONDS * 30):
        step_ticks(r, 2)
        lua(r, SAMPLE)
    ticks = int(lua(r, "rcon.print(game.tick)")) - first
    out = {}
    for key in ("sp", "belt"):
        n = int(lua(r, "rcon.print(#storage.dd.%s)" % key))
        got = []
        for i in range(1, n + 1, 20):
            got += luaj(r, """local o={} for j=%d,math.min(%d,#storage.dd.%s) do local t=storage.dd.%s[j]
o[#o+1]={x=t.e.position.x,y=t.e.position.y,rate=t.rate,occ=t.occ} end rcon.print(helpers.table_to_json(o))""" % (i, i + 19, key, key))
        for g in got:
            g["rate"] = [round(v * 60 / ticks, 2) for v in g["rate"]]
            g["occ"] = [round(v / (SECONDS * 30 + 1), 2) for v in g["occ"]]
        out[key] = got
finally:
    lua(r, "storage.dd=nil game.speed=1 game.tick_paused=%s" % ("true" if paused_before else "false"))
json.dump(dict(out, ticks=ticks, origin=[x0, y0]), open(os.path.join(HERE, "dist.json"), "w"), indent=1)
sp = {(int(s["x"] - x0), int(s["y"] - y0)): s for s in out["sp"]}
for lane in (0, 1):
    print("lane", "LR"[lane], ": row | x: inA+inB>outA+outB (fill inA/inB)")
    for row in range(17):
        line = ["%d: %.1f+%.1f>%.1f+%.1f (%.1f/%.1f)" % (x, s["rate"][lane], s["rate"][2 + lane], s["rate"][4 + lane],
                s["rate"][6 + lane], s["occ"][lane], s["occ"][2 + lane]) for (x, y), s in sorted(sp.items()) if y == row]
        if line:
            print("row %2d | " % row + " | ".join(line))
    for row in (0, 16):
        b = sorted((b for b in out["belt"] if int(b["y"] - y0) == row), key=lambda b: b["x"])
        print("belt row %2d rate" % row, [v["rate"][lane] for v in b])
        print("belt row %2d fill" % row, [v["occ"][lane] for v in b])
