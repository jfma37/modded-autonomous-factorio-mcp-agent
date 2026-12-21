"""Measurement of the whole factory: exact 60 s windows (game ticks), machine statuses every 10 s."""
import collections
from common import *



def of_this_build(name, key):
    """A file written by ends.py, only if it belongs to the committed blueprint."""
    path = os.path.join(OUT, name)
    j = json.load(open(path)) if os.path.exists(path) else {}
    if j.get("blueprint_sha256") != digest():
        sys.exit(f"{path} is missing or belongs to another blueprint: run ends.py first")
    return j[key]


SUB, NSUB = 600, 6  # six sub-samples per 3600 tick window
CHESTS = "s.find_entities_filtered{name='void-chest'}"


class Meter:
    def __init__(self, r):
        self.r = r
        self.design_recipes = collections.Counter(e["recipe"] for e in blueprint()["entities"] if "recipe" in e)
        n = int(lua(r, """local s=game.surfaces.nauvis storage.tm=s.find_entities_filtered{type={"assembling-machine","furnace"}}
rcon.print(#storage.tm)"""))
        self.machines = []
        for i in range(1, n + 1, 400):
            self.machines += luaj(r, """local o={} for i=%d,math.min(%d,#storage.tm) do local e=storage.tm[i] local rc=e.get_recipe()
o[#o+1]={n=e.name,rec=rc and rc.name,x=e.position.x,y=e.position.y,sp=e.crafting_speed,en=rc and rc.energy,pr=e.productivity_bonus} end
rcon.print(helpers.table_to_json(o))""" % (i, i + 399))
        assert collections.Counter(m["rec"] for m in self.machines) == self.design_recipes
        self.status = {int(k): v for k, v in luaj(r, "local t={} for k,v in pairs(defines.entity_status) do t[tostring(v)]=k end rcon.print(helpers.table_to_json(t))").items()}
        self.ends = of_this_build("ends.json", "ends")
        lua(r, "storage.te={}")
        for i in range(0, len(self.ends), 100):
            pos = ",".join("{%d,%d}" % (e["x"], e["y"]) for e in self.ends[i:i + 100])
            lua(r, """local s=game.surfaces.nauvis for _,p in ipairs({%s}) do
local b=s.find_entities_filtered{position={p[1]+0.5,p[2]+0.5},type={"transport-belt","underground-belt","splitter"}}[1]
storage.te[#storage.te+1]=b or false end""" % pos)
        self.ends_found = int(lua(r, "local n=0 for _,b in ipairs(storage.te) do if b then n=n+1 end end rcon.print(n)"))
        lua(r, "local s=game.surfaces.nauvis for _,c in pairs(%s) do c.remove_unfiltered_items=false c.get_inventory(defines.inventory.chest).clear() end" % CHESTS)

    def restore_chests(self):
        lua(self.r, "local s=game.surfaces.nauvis for _,c in pairs(%s) do c.remove_unfiltered_items=true end" % CHESTS)

    def sample(self):
        return luaj(self.r, """local s=game.surfaces.nauvis local m={}
for _,e in ipairs(storage.tm) do m[#m+1]=e.status or 0 m[#m+1]=math.floor((e.products_finished+e.crafting_progress)*1000+0.5)/1000 end
local brains=0 for _,c in pairs(%s) do local inv=c.get_inventory(defines.inventory.chest) brains=brains+inv.get_item_count('bob-robot-brain-4') inv.clear() end
local coal,lo=0,1e9 local bs={} for _,b in pairs(s.find_entities_filtered{name='bob-boiler-5'}) do local k=b.get_fuel_inventory().get_item_count() coal=coal+k lo=math.min(lo,k) bs[tostring(b.status)]=(bs[tostring(b.status)] or 0)+1 end
local f={} for _,b in ipairs(storage.te) do local n=0 if b then n=b.get_transport_line(1).get_item_count()+b.get_transport_line(2).get_item_count() end f[#f+1]=n end
local nets={} for _,p in pairs(s.find_entities_filtered{type='electric-pole'}) do nets[p.electric_network_id]=true end local nn=0 for _ in pairs(nets) do nn=nn+1 end
rcon.print(helpers.table_to_json({tick=game.tick,m=m,brains=brains,coal=coal,coal_min=lo,boilers=bs,ends=f,networks=nn,players=#game.connected_players}))""" % CHESTS)

    def power(self):
        """MW over the last minute: (demand = output flow, production = input flow, per name)."""
        return luaj(self.r, """local s=game.surfaces.nauvis local p=s.find_entities_filtered{name='bob-substation-4',limit=1}[1]
local st=p.electric_network_statistics local P=defines.flow_precision_index local function f(counts,cat) local o,t={},0
for n,_ in pairs(counts) do local v=st.get_flow_count{name=n,category=cat,precision_index=P.one_minute,count=false}*60/1e6 o[n]=math.floor(v*1000)/1000 t=t+v end return o,t end
local d,dt=f(st.output_counts,'output') local g,gt=f(st.input_counts,'input')
rcon.print(helpers.table_to_json({demand=dt,production=gt,demand_by=d,production_by=g}))""")

    def fluids_and_loaders(self):
        """Fluid ingredients present in every machine; an item on the belt in front of every boundary loader."""
        return luaj(self.r, """local s=game.surfaces.nauvis local dry={} local nf=0
for _,e in ipairs(storage.tm) do local rc=e.get_recipe() if rc then for _,i in pairs(rc.ingredients) do if i.type=='fluid' then nf=nf+1
 if e.get_fluid_count(i.name)<=0 then dry[#dry+1]={fluid=i.name,recipe=rc.name,x=e.position.x,y=e.position.y} end end end end end
local V={[0]={0,-1},[4]={1,0},[8]={0,1},[12]={-1,0}} local empty={} local nl=0
for _,l in pairs(s.find_entities_filtered{name='ee-infinity-loader'}) do nl=nl+1 local v=V[l.direction]
 local b=s.find_entities_filtered{position={l.position.x+v[1],l.position.y+v[2]},type={'transport-belt','underground-belt','splitter'}}[1]
 if not b or b.get_transport_line(1).get_item_count()+b.get_transport_line(2).get_item_count()==0 then empty[#empty+1]={x=l.position.x,y=l.position.y} end end
rcon.print(helpers.table_to_json({fluid_inputs=nf,dry=dry,loaders=nl,loaders_empty=empty}))""")

    def window(self):
        """Run 3600 ticks in six steps; returns the aggregated window record and the sample at its end."""
        first = getattr(self, "last", None)
        if first is None:
            lua(self.r, "game.tick_paused=true")
            first = self.sample()
        prev, wall = first, 0.0
        hist = collections.Counter()  # (recipe, status name) -> samples
        brains, coal_min, nets, players = 0, 10 ** 9, set(), 0
        ends = [[0, 0] for _ in self.ends]  # summed items, samples with an empty tile
        for _ in range(NSUB):
            t = time.time()
            step_ticks(self.r, SUB)
            wall += time.time() - t
            cur = self.sample()
            for i, m in enumerate(self.machines):
                hist[(m["rec"], self.status.get(cur["m"][2 * i], str(cur["m"][2 * i])))] += 1
            for i, v in enumerate(cur["ends"]):
                ends[i][0] += v
                ends[i][1] += v == 0
            brains += cur["brains"]
            coal_min = min(coal_min, cur["coal_min"])
            nets.add(cur["networks"])
            players = max(players, cur["players"])
        self.last = cur
        ticks = cur["tick"] - first["tick"]
        per_machine = [cur["m"][2 * i + 1] - first["m"][2 * i + 1] for i in range(len(self.machines))]
        crafts = collections.defaultdict(float)
        for m, d in zip(self.machines, per_machine):
            crafts[m["rec"]] += d * 60 / ticks
        rec = {"tick": cur["tick"], "ticks": ticks, "brains": brains, "brains_per_s": brains * 60 / ticks,
               "crafts_per_s": {k: round(v, 4) for k, v in crafts.items()},
               "status": {f"{a}|{b}": n for (a, b), n in hist.items()},
               "coal_min": coal_min, "boilers": cur["boilers"], "networks": sorted(nets), "players": players,
               "ups": round(ticks / wall, 1), "power": self.power()}
        return rec, per_machine, ends


def statuses(rec):
    out = collections.Counter()
    for k, n in rec["status"].items():
        out[k.split("|")[1]] += n
    return out
