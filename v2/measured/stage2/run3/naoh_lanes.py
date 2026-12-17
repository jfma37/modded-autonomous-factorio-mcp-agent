"""Read-only: sodium hydroxide per belt lane (items on each tile), to see which lanes carry it."""
import os, sys, collections
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "stage2", "game"))
from common import *
r = connect()
o = luaj(r, """local o={} for _,b in pairs(game.surfaces.nauvis.find_entities_filtered{type={'transport-belt','underground-belt','splitter'}}) do
 local c={} local any=false for l=1,b.get_max_transport_line_index() do c[l]=b.get_transport_line(l).get_item_count('bob-sodium-hydroxide') if c[l]>0 then any=true end end
 if any then o[#o+1]={n=b.name,x=b.position.x,y=b.position.y,d=b.direction,c=c} end end rcon.print(helpers.table_to_json(o))""")
dump("naoh_lanes.json", o)
runs = collections.defaultdict(lambda: [0, 0, 0])
for b in o:
    key = ("vert x=%g" % b["x"]) if b["d"] in (0, 8) else ("horiz y=%g" % b["y"])
    runs[key][0] += b["c"][0]; runs[key][1] += b["c"][1]; runs[key][2] += 1
for k, v in sorted(runs.items(), key=lambda kv: -kv[1][2])[:30]:
    print(k, "lane1", v[0], "lane2", v[1], "tiles", v[2])
