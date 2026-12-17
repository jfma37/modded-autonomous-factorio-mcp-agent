"""Read only: per-lane flow and fill on every splitter and belt tile of the solder distributor (24 x 6 tiles at (106, 118)).
Steps 2 ticks at a time for 60 game seconds, changes no entity, restores the pause state."""
import json, os, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from common import connect, lua, luaj, step_ticks

SECONDS = 60
x0, y0, W, H = 106, 118, 24, 6
r = connect()
paused_before = lua(r, "rcon.print(tostring(game.tick_paused))") == "true"
lua(r, """local s=game.surfaces.nauvis storage.dd={sp={},belt={},n=0}
for _,e in pairs(s.find_entities_filtered{type='splitter',area={{%d,%d},{%d,%d}}}) do
local t={e=e,seen={},rate={0,0,0,0,0,0,0,0},occ={0,0,0,0,0,0,0,0}} for i=1,8 do t.seen[i]={} end storage.dd.sp[#storage.dd.sp+1]=t end
for _,e in pairs(s.find_entities_filtered{type={'transport-belt','underground-belt'},area={{%d,%d},{%d,%d}}}) do
storage.dd.belt[#storage.dd.belt+1]={e=e,seen={{},{}},rate={0,0},occ={0,0}} end""" % ((x0, y0, x0 + W, y0 + H) * 2))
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
o[#o+1]={name=t.e.name,x=t.e.position.x,y=t.e.position.y,d=t.e.direction,rate=t.rate,occ=t.occ} end rcon.print(helpers.table_to_json(o))""" % (i, i + 19, key, key))
        for g in got:
            g["rate"] = [round(v * 60 / ticks, 2) for v in g["rate"]]
            g["occ"] = [round(v / (SECONDS * 30 + 1), 2) for v in g["occ"]]
        out[key] = got
finally:
    lua(r, "storage.dd=nil game.speed=1 game.tick_paused=%s" % ("true" if paused_before else "false"))
json.dump(dict(out, ticks=ticks, origin=[x0, y0]), open(os.path.join(HERE, "solder_dist.json"), "w"), indent=1)
print(len(out["sp"]), "splitters", len(out["belt"]), "belt tiles")
