"""Why does a packer lane fall short? Status of each inserter of packers 4, 5, 8 and 12, sampled 100 times."""
import collections, time
from common import *
r = conn()
ox, oy = json.load(open(os.path.join(HERE, "offsets.json")))["pack"]
names = json.loads(lua(r, "local t={} for k,v in pairs(defines.entity_status) do t[tostring(v)]=k end rcon.print(helpers.table_to_json(t))"))
out = {}
for pid in (4, 5, 8, 12):
    x0 = ox + (pid - 1) * 8
    code = '''local o={} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{area={{%f,%f},{%f,%f}},type="inserter"}) do
o[#o+1]={x=e.position.x-%f,y=e.position.y-%f,px=e.pickup_position.x-%f,py=e.pickup_position.y-%f,dx=e.drop_position.x-%f,dy=e.drop_position.y-%f,s=e.status} end rcon.print(helpers.table_to_json(o))''' % (x0, oy - 1, x0 + 6, oy + 8, x0, oy, x0, oy, x0, oy)
    c, info = collections.defaultdict(collections.Counter), {}
    for _ in range(100):
        for e in json.loads(lua(r, code)):
            k = (e["x"], e["y"]); info[k] = (e["px"], e["py"], round(e["dx"], 2), round(e["dy"], 2)); c[k][names[str(e["s"])]] += 1
        time.sleep(0.03)
    out[pid] = [{"at": k, "pickup": info[k][:2], "drop": info[k][2:], "status": dict(c[k])} for k in sorted(info, key=lambda k: (k[1], k[0]))]
    print("pack", pid)
    for row in out[pid]:
        print("  ", row)
json.dump(out, open(os.path.join(HERE, "pack_probe.json"), "w"), indent=1)
