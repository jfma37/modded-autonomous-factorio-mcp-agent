"""Measurement of stage 2: exact 60 s windows (game ticks), machine statuses every 10 s, ore, coal, fluids, power per plant."""
import collections
from common import *

SUB, NSUB = 600, 6
CHESTS = "s.find_entities_filtered{name='void-chest'}"
PLANT_Y = (533, 614)  # plants start at y 456, 537, 618; a boiler belongs to the last threshold it is below


class Meter:
    def __init__(self, r):
        self.r = r
        self.setup = load("final_s2_setup.json")
        self.design = collections.Counter(e["recipe"] for e in blueprint()["entities"] if "recipe" in e)
        n = int(lua(r, """local s=game.surfaces.nauvis storage.tm=s.find_entities_filtered{type={"assembling-machine","furnace"}}
storage.td=s.find_entities_filtered{name='bob-mining-drill-4'} storage.tj=s.find_entities_filtered{name='bob-pumpjack-3'}
storage.tb=s.find_entities_filtered{name='bob-boiler-5'} rcon.print(#storage.tm)"""))
        self.machines = []
        for i in range(1, n + 1, 400):
            self.machines += luaj(r, """local o={} for i=%d,math.min(%d,#storage.tm) do local e=storage.tm[i] local rc=e.get_recipe()
o[#o+1]={n=e.name,rec=rc and rc.name,x=e.position.x,y=e.position.y} end rcon.print(helpers.table_to_json(o))""" % (i, i + 399))
        assert collections.Counter(m["rec"] for m in self.machines) == self.design, "recipes in the world differ from the design"
        self.status = {int(k): v for k, v in luaj(r, "local t={} for k,v in pairs(defines.entity_status) do t[tostring(v)]=k end rcon.print(helpers.table_to_json(t))").items()}
        self.drills = luaj(r, "local o={} for _,e in ipairs(storage.td) do o[#o+1]={x=e.position.x,y=e.position.y} end rcon.print(helpers.table_to_json(o))")
        self.ore_of = lambda x: next((a["name"] for a in self.setup["resources"] if a["area"][0] <= x < a["area"][2]), "?")
        lua(r, "local s=game.surfaces.nauvis for _,c in pairs(%s) do c.remove_unfiltered_items=false c.get_inventory(defines.inventory.chest).clear() end" % CHESTS)
        self.last = None

    def sample(self):
        return luaj(self.r, """local s=game.surfaces.nauvis local m={}
for _,e in ipairs(storage.tm) do m[#m+1]=e.status or 0 m[#m+1]=math.floor((e.products_finished+e.crafting_progress)*1000+0.5)/1000 end
local d={} for _,e in ipairs(storage.td) do d[#d+1]=e.status or 0 d[#d+1]=e.products_finished end
local pj={} for _,e in ipairs(storage.tj) do local k=tostring(e.status) pj[k]=(pj[k] or 0)+1 end
local brains=0 for _,c in pairs(%s) do local inv=c.get_inventory(defines.inventory.chest) brains=brains+inv.get_item_count('bob-robot-brain-4') inv.clear() end
local bo={} for _,b in ipairs(storage.tb) do local k=b.get_fuel_inventory().get_item_count() local y=b.position.y local pl=(y>=%d and 1 or 0)+(y>=%d and 1 or 0)
 local o=bo[pl+1] or {n=0,coal=0,lo=1e9,st={}} o.n=o.n+1 o.coal=o.coal+k o.lo=math.min(o.lo,k) o.st[tostring(b.status)]=(o.st[tostring(b.status)] or 0)+1 bo[pl+1]=o end
local nets={} for _,p in pairs(s.find_entities_filtered{type='electric-pole'}) do nets[p.electric_network_id]=true end local nn=0 for _ in pairs(nets) do nn=nn+1 end
rcon.print(helpers.table_to_json({tick=game.tick,m=m,d=d,pj=pj,brains=brains,plants=bo,networks=nn}))""" % (CHESTS, PLANT_Y[0], PLANT_Y[1]))

    def power(self):
        return luaj(self.r, """local s=game.surfaces.nauvis local p=s.find_entities_filtered{name='bob-substation-4',limit=1}[1]
local st=p.electric_network_statistics local P=defines.flow_precision_index local function f(counts,cat) local t=0
for n,_ in pairs(counts) do t=t+st.get_flow_count{name=n,category=cat,precision_index=P.one_minute,count=false}*60/1e6 end return t end
rcon.print(helpers.table_to_json({demand=f(st.output_counts,'output'),production=f(st.input_counts,'input')}))""")

    def fluids(self):
        """Machines whose fluid ingredient is absent (far ends of long pipes show up here), pumpjack and offshore pump statuses, pump-4 statuses."""
        return luaj(self.r, """local s=game.surfaces.nauvis local dry={} local nf=0
for _,e in ipairs(storage.tm) do local rc=e.get_recipe() if rc then for _,i in pairs(rc.ingredients) do if i.type=='fluid' then nf=nf+1
 if e.get_fluid_count(i.name)<=0 then dry[#dry+1]={fluid=i.name,recipe=rc.name,x=e.position.x,y=e.position.y} end end end end end
local function hist(name) local o={} for _,e in pairs(s.find_entities_filtered{name=name}) do local k=tostring(e.status) o[k]=(o[k] or 0)+1 end return o end
rcon.print(helpers.table_to_json({fluid_inputs=nf,dry=dry,offshore=hist('offshore-pump'),pump4=hist('bob-pump-4'),pumpjack=hist('bob-pumpjack-3')}))""")

    def window(self):
        """3600 ticks in six steps; returns the aggregated window record."""
        if self.last is None:
            lua(self.r, "game.tick_paused=true")
            self.last = self.sample()
        first = prev = self.last
        wall, hist = 0.0, collections.Counter()
        dstat = collections.Counter()
        for _ in range(NSUB):
            t = time.time()
            step_ticks(self.r, SUB)
            wall += time.time() - t
            cur = self.sample()
            for i, m in enumerate(self.machines):
                hist[(m["rec"], self.status.get(cur["m"][2 * i], str(cur["m"][2 * i])))] += 1
            for i in range(len(self.drills)):
                dstat[self.status.get(cur["d"][2 * i], str(cur["d"][2 * i]))] += 1
            prev = cur
        crafts = collections.Counter()
        for i, m in enumerate(self.machines):
            crafts[m["rec"]] += prev["m"][2 * i + 1] - first["m"][2 * i + 1]
        ore = collections.defaultdict(list)  # per ore: items per second of each drill (products_finished delta / 60 s)
        for i, d in enumerate(self.drills):
            ore[self.ore_of(d["x"])].append((prev["d"][2 * i + 1] - first["d"][2 * i + 1]) / 60.0)
        self.last = prev
        st = collections.defaultdict(dict)
        for (rec, s), n in hist.items():
            st[rec][s] = n
        p = self.power()
        return {"tick": prev["tick"], "ups": round(3600 / wall) if wall else 0, "brains": prev["brains"], "power": p, "networks": prev["networks"],
                "crafts_s": {k: round(v / 60.0, 4) for k, v in crafts.items()}, "status": st, "drill_status": dict(dstat),
                "ore_per_drill": {k: {"n": len(v), "mean": round(sum(v) / len(v), 2), "min": round(min(v), 2), "max": round(max(v), 2)} for k, v in ore.items()},
                "pumpjacks": prev["pj"], "plants": prev["plants"]}


def status_totals(w):
    out = collections.Counter()
    for rec, d in w["status"].items():
        out.update(d)
    return out
