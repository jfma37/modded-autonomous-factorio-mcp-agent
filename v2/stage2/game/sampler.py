"""Measurement of stage 2: exact 60 s windows (game ticks), machine statuses every 10 s, ore, coal, fluids, power per plant."""
import collections
from common import *
from topup_crude import topup

SUB, NSUB = 600, 6
CHESTS = "s.find_entities_filtered{name='void-chest'}"
OVER = ("bob-oxygen", "bob-chlorine", "bob-hydrogen-sulfide")  # fluids with an overflow valve and void pumps
WATCH = ("bob-robot-brain-4", "bob-advanced-processing-unit", "cp-advanced-processing-board", "bob-integrated-electronics",
         "cp-advanced-circuit-board", "bob-electronic-components")  # what their starved machines miss
MISSING = """local S=defines.entity_status local o={} for k,i in ipairs(storage.tw) do local e=storage.tm[i] local st=e.status
if st==S.item_ingredient_shortage or st==S.fluid_ingredient_shortage or st==S.no_ingredients then local inv=e.get_inventory(defines.inventory.crafter_input) local t={}
for _,g in pairs(e.get_recipe().ingredients) do local have=g.type=='fluid' and e.get_fluid_count(g.name) or inv.get_item_count(g.name) if have<g.amount then t[#t+1]=g.name end end
o[#o+1]={k,table.concat(t,',')} end end rcon.print(helpers.table_to_json(o))"""
PLANT_Y = (533, 614)  # plants start at y 456, 537, 618; a boiler belongs to the last threshold it is below


def starved_summary(watched, samples):
    """watched: (recipe, x, y) per watched machine; samples: per 10 s step the starved machines as [number from 1, "missing,ingredients"].
    Per recipe: machine samples taken, how many were starved, how often each ingredient was missing and how often it was the only one, and the same per machine."""
    out = {}
    for rec, _, _ in watched:
        out.setdefault(rec, {"samples": 0, "starved": 0, "missing": collections.Counter(), "only": collections.Counter(), "machines": {}})["samples"] += len(samples)
    for sample in samples:
        for k, names in sample or []:  # an empty Lua table arrives as {}
            rec, x, y = watched[k - 1]
            o, names = out[rec], [n for n in names.split(",") if n]
            o["starved"] += 1
            o["missing"].update(names)
            if len(names) == 1:
                o["only"][names[0]] += 1
            o["machines"].setdefault("%g,%g" % (x, y), collections.Counter()).update(names or ["?"])
    return out


def fluid_by_recipe(crafts, amounts):
    """crafts: per recipe crafts in the window; amounts: recipe -> [made, used] fluid per craft. Returns made and used per second per recipe."""
    return {rec: {"made_s": round(crafts.get(rec, 0) * made / 60.0, 1), "used_s": round(crafts.get(rec, 0) * used / 60.0, 1)} for rec, (made, used) in amounts.items()}


class Meter:
    def __init__(self, r):
        self.r = r
        self.setup = load(DESIGN + "_setup.json")
        self.design = collections.Counter(e["recipe"] for e in blueprint()["entities"] if "recipe" in e)
        INC = "item-bob-sodium-hydroxide-incineration"           # electric incinerators (sodium hydroxide overflow, 2026-12-18): crafts/s = NaOH burned /s
        ninc = sum(1 for e in blueprint()["entities"] if e["name"] == "electric-incinerator")
        if ninc: self.design[INC] = ninc
        n = int(lua(r, """local s=game.surfaces.nauvis storage.tm=s.find_entities_filtered{type={"assembling-machine","furnace"}}
storage.td=s.find_entities_filtered{name='bob-mining-drill-4'} storage.tj=s.find_entities_filtered{name='bob-pumpjack-3'}
storage.tb=s.find_entities_filtered{name='bob-boiler-5'} rcon.print(#storage.tm)"""))
        self.machines = []
        for i in range(1, n + 1, 400):
            self.machines += luaj(r, """local o={} for i=%d,math.min(%d,#storage.tm) do local e=storage.tm[i] local rc=e.get_recipe()
o[#o+1]={n=e.name,rec=rc and rc.name,x=e.position.x,y=e.position.y} end rcon.print(helpers.table_to_json(o))""" % (i, i + 399))
        # furnace-type machines (distilleries, void pumps) have no recipe until input arrives: take it from the design by position
        want = {(e["name"], e["position"]["x"], e["position"]["y"]): e["recipe"] for e in blueprint()["entities"] if "recipe" in e}
        unset = {}
        for i, m in enumerate(self.machines):
            if not m.get("rec"):
                m["rec"] = unset[i + 1] = INC if m["n"] == "electric-incinerator" else want.get((m["n"], m["x"], m["y"]))
        assert collections.Counter(m["rec"] for m in self.machines) == self.design, "recipes in the world differ from the design"
        lua(r, "storage.tr={}")
        items = list(unset.items())
        for i in range(0, len(items), 100):
            lua(r, "".join("storage.tr[%d]='%s' " % kv for kv in items[i:i + 100]))
        watch = [i for i, m in enumerate(self.machines) if m["rec"] in WATCH]
        self.watched = [(self.machines[i]["rec"], self.machines[i]["x"], self.machines[i]["y"]) for i in watch]
        lua(r, "storage.tw={}")
        for i in range(0, len(watch), 200):
            lua(r, "for _,i in ipairs({%s}) do storage.tw[#storage.tw+1]=i end" % ",".join(str(k + 1) for k in watch[i:i + 200]))
        # oxygen per craft of every recipe in the design: [made, used]
        self.oxygen = luaj(r, """local seen,o={},{} for i,e in ipairs(storage.tm) do local rc=e.get_recipe() local n=rc and rc.name or storage.tr[i] local p=n and prototypes.recipe[n]
if p and not seen[n] then seen[n]=true local made,used=0,0 for _,g in pairs(p.products) do if g.name=='bob-oxygen' then made=made+(g.amount or (g.amount_min+g.amount_max)/2)*(g.probability or 1) end end
for _,g in pairs(p.ingredients) do if g.name=='bob-oxygen' then used=used+g.amount end end if made>0 or used>0 then o[n]={made,used} end end end rcon.print(helpers.table_to_json(o))""") or {}
        self.status = {int(k): v for k, v in luaj(r, "local t={} for k,v in pairs(defines.entity_status) do t[tostring(v)]=k end rcon.print(helpers.table_to_json(t))").items()}
        self.drills = luaj(r, "local o={} for _,e in ipairs(storage.td) do o[#o+1]={x=e.position.x,y=e.position.y} end rcon.print(helpers.table_to_json(o))")
        self.ore_of = lambda x: next((a["name"] for a in self.setup["resources"] if a["area"][0] <= x < a["area"][2]), "?")
        lua(r, "local s=game.surfaces.nauvis for _,c in pairs(%s) do c.remove_unfiltered_items=false c.get_inventory(defines.inventory.chest).clear() end" % CHESTS)
        self.last = None
        self.topup = int(os.environ.get("S2_CRUDE_TOPUP", "300000"))  # topup_crude.py refills the crude spots to this before each 10 s step (0 = off)
        tiles = self.setup.get("coal_belts", [])
        lua(r, "storage.tc={} storage.tcs={} storage.fseg=nil storage.vox=nil")
        for i in range(0, len(tiles), 150):
            lua(r, "local s=game.surfaces.nauvis for _,p in pairs({%s}) do for _,b in pairs(s.find_entities_filtered{position={p[1]+0.5,p[2]+0.5},type={'transport-belt','underground-belt','splitter'}}) do if not storage.tcs[b.unit_number] then storage.tcs[b.unit_number]=true storage.tc[#storage.tc+1]=b end end end"
                % ",".join("{%d,%d}" % (x, y) for x, y in tiles[i:i + 150]))

    def ore_belts(self):
        """Per ore: items on the ore belts inside the field rows (y 4..9) per lane; one full lane holds 4 per tile. n = belt tiles. Compare with the drills waiting for space."""
        if not hasattr(self, "_ob"):
            lua(self.r, "storage.tob={} for _,b in pairs(game.surfaces.nauvis.find_entities_filtered{area={{0,4},{600,9}},type={'transport-belt','underground-belt','splitter'}}) do storage.tob[#storage.tob+1]=b end")
            self._ob = True
        areas = ",".join("{%d,%d}" % (a["area"][0], a["area"][2]) for a in self.setup["resources"])
        o = luaj(self.r, """local A={%s} local o={} for _,b in ipairs(storage.tob) do local x=b.position.x for i,a in ipairs(A) do if x>=a[1] and x<a[2] then
 local r=o[i] or {n=0,l1=0,l2=0} r.n=r.n+1 for l=1,2 do local t=b.get_transport_line(l) local c=t.get_item_count() if l==1 then r.l1=r.l1+c else r.l2=r.l2+c end end o[i]=r end end end
rcon.print(helpers.table_to_json(o))""" % areas)
        res = {}
        for i, a in enumerate(self.setup["resources"], 1):
            v = o.get(str(i)) if isinstance(o, dict) else (o[i - 1] if i - 1 < len(o) else None)
            if v:
                res[a["name"]] = {"tiles": v["n"], "lane1_per_tile": round(v["l1"] / v["n"], 2), "lane2_per_tile": round(v["l2"] / v["n"], 2)}
        return res

    def coal_belts(self):
        """Coal items on the coal belts: the trunk north of the plants and each plant's own belts."""
        return luaj(self.r, """local o={trunk=0,p1=0,p2=0,p3=0} for _,b in ipairs(storage.tc) do local y=b.position.y
local k=(y<450 and 'trunk') or (y<%d and 'p1') or (y<%d and 'p2') or 'p3' o[k]=o[k]+b.get_item_count('coal') end rcon.print(helpers.table_to_json(o))""" % PLANT_Y)

    def unpowered(self):
        return list(luaj(self.r, """local o={} for _,e in ipairs(storage.tm) do local st=e.status
if st==defines.entity_status.no_power or st==defines.entity_status.low_power then o[#o+1]={name=e.name,x=e.position.x,y=e.position.y} if #o>=40 then break end end end rcon.print(helpers.table_to_json(o))""") or [])

    item = staticmethod(lambda name: name.replace("creative-mod_infinite-", ""))

    def sample(self):
        return luaj(self.r, """local s=game.surfaces.nauvis local m={}
for _,e in ipairs(storage.tm) do m[#m+1]=e.status or 0 m[#m+1]=math.floor((e.products_finished+e.crafting_progress)*1000+0.5)/1000 end
local d={} for _,e in ipairs(storage.td) do d[#d+1]=e.status or 0 end
local ist=game.forces.player.get_item_production_statistics(s) local mined={} for _,n in pairs({%s}) do mined[n]=ist.get_input_count(n) end
local pj={} for _,e in ipairs(storage.tj) do local k=tostring(e.status) pj[k]=(pj[k] or 0)+1 end
local brains=0 for _,c in pairs(%s) do local inv=c.get_inventory(defines.inventory.chest) brains=brains+inv.get_item_count('bob-robot-brain-4') inv.clear() end
local bo={} for _,b in ipairs(storage.tb) do local k=b.get_fuel_inventory().get_item_count() local y=b.position.y local pl=(y>=%d and 1 or 0)+(y>=%d and 1 or 0)
 local o=bo[pl+1] or {n=0,coal=0,lo=1e9,st={}} o.n=o.n+1 o.coal=o.coal+k o.lo=math.min(o.lo,k) o.st[tostring(b.status)]=(o.st[tostring(b.status)] or 0)+1 bo[pl+1]=o end
local nets={} for _,p in pairs(s.find_entities_filtered{type='electric-pole'}) do nets[p.electric_network_id]=true end local nn=0 for _ in pairs(nets) do nn=nn+1 end
rcon.print(helpers.table_to_json({tick=game.tick,m=m,d=d,pj=pj,brains=brains,plants=bo,networks=nn,mined=mined}))""" % (",".join("'%s'" % self.item(a["name"]) for a in self.setup["resources"]), CHESTS, PLANT_Y[0], PLANT_Y[1]))

    def power(self):
        return luaj(self.r, """local s=game.surfaces.nauvis local p=s.find_entities_filtered{name='bob-substation-4',limit=1}[1]
local st=p.electric_network_statistics local P=defines.flow_precision_index local function f(counts,cat) local t=0
for n,_ in pairs(counts) do t=t+st.get_flow_count{name=n,category=cat,precision_index=P.one_minute,count=false}*60/1e6 end return t end
rcon.print(helpers.table_to_json({demand=f(st.output_counts,'output'),production=f(st.input_counts,'input')}))""")

    def fluids(self):
        """dry: machines whose fluid ingredient is absent (far ends of long pipes show up here); overflow_idle: void pumps without fluid, which is
        normal, their valve opens only when the header is full; statuses of pumpjacks, offshore pumps and pump-4."""
        o = luaj(self.r, """local s=game.surfaces.nauvis local dry={} local nf=0
for k,e in ipairs(storage.tm) do local rc=e.get_recipe() or (storage.tr[k] and prototypes.recipe[storage.tr[k]]) if rc then for _,i in pairs(rc.ingredients) do if i.type=='fluid' then nf=nf+1
 if e.get_fluid_count(i.name)<=0 then dry[#dry+1]={fluid=i.name,recipe=rc.name,x=e.position.x,y=e.position.y} end end end end end
local function hist(name) local o={} for _,e in pairs(s.find_entities_filtered{name=name}) do local k=tostring(e.status) o[k]=(o[k] or 0)+1 end return o end
rcon.print(helpers.table_to_json({fluid_inputs=nf,dry=dry,offshore=hist('offshore-pump'),pump4=hist('bob-pump-4'),pumpjack=hist('bob-pumpjack-3')}))""")
        dry = list(o["dry"] or [])  # an empty Lua table arrives as {}
        o["dry"] = [d for d in dry if not d["recipe"].startswith("void-")]
        o["overflow_idle"] = [d for d in dry if d["recipe"].startswith("void-")]
        return o

    def fluid_state(self):
        """Per fluid: produced and consumed totals, fullest and emptiest pipe segment (share of capacity); voided amount and header fill per overflow valve (oxygen, chlorine)."""
        pos = {f: [(e["position"]["x"], e["position"]["y"]) for e in blueprint()["entities"] if e.get("recipe") == "void-" + f] for f in OVER}
        assert all(pos.values()), pos
        lua(self.r, "storage.vp={} " + " ".join("storage.vp['%s']={%s}" % (f, ",".join("{%s,%s}" % p for p in v)) for f, v in pos.items()))
        return luaj(self.r, """local s=game.surfaces.nauvis
if not storage.fseg then storage.fseg={} local seen={} for _,e in pairs(s.find_entities_filtered{type={'pipe','pipe-to-ground','storage-tank','pump','valve'}}) do
 for i=1,e.fluids_count do if e.has_fluid_segment(i) then local id=e.get_fluid_segment_id(i) if not seen[id] then seen[id]=true storage.fseg[#storage.fseg+1]={e,i} end end end end
 storage.vox={} for f,l in pairs(storage.vp) do storage.vox[f]={} for _,p in pairs(l) do storage.vox[f][#storage.vox[f]+1]=s.find_entities_filtered{name='bob-void-pump',position=p}[1] end end end
local lv={} for _,p in pairs(storage.fseg) do local e,i=p[1],p[2] local f=e.get_fluid_segment_fluid(i) if f then local cap=e.get_fluid_segment_capacity(i) local r=f.amount/cap
 local o=lv[f.name] or {max=0,min=1,n=0,sum=0,cap=0} o.max=math.max(o.max,r) o.min=math.min(o.min,r) o.n=o.n+1 o.sum=o.sum+f.amount o.cap=o.cap+cap lv[f.name]=o end end
local st=game.forces.player.get_fluid_production_statistics(s) local flow={} for n,o in pairs(lv) do flow[n]={made=st.get_input_count(n),used=st.get_output_count(n)} end
local over={} for f,l in pairs(storage.vox) do local per=0 for _,i in pairs(prototypes.recipe['void-'..f].ingredients) do if i.name==f then per=i.amount end end
 local v=0 for _,e in pairs(l) do v=v+(e.products_finished+e.crafting_progress)*per end over[f]={voided=v,header=0,pumps=#l} end
for _,va in pairs(s.find_entities_filtered{name='bob-overflow-valve'}) do local g=va.get_fluid_segment_fluid(1) if g and over[g.name] then over[g.name].header=g.amount/va.get_fluid_segment_capacity(1) end end
rcon.print(helpers.table_to_json({levels=lv,flow=flow,over=over}))""")

    def extras(self):
        """Run 7: fill (share of capacity) of the petroleum gas pipe segments of the factory feeds 547, 549, 551 (pipe at x, y 459.5)."""
        return luaj(self.r, """local s=game.surfaces.nauvis local o={} for k,x in pairs({['547']=272.5,['549']=288.5,['551']=304.5}) do
local p=s.find_entities_filtered{type={'pipe','pipe-to-ground','storage-tank'},position={x,459.5},radius=0.4}[1] local f=p and p.get_fluid_segment_fluid(1)
o[k]=f and f.amount/p.get_fluid_segment_capacity(1) or 0 end rcon.print(helpers.table_to_json(o))""")

    def alumina_belts(self):
        """Sodium hydroxide and bauxite items per lane on each belt column of the alumina block (x 221..237, y 238..293)."""
        return luaj(self.r, """local o={} for _,b in pairs(game.surfaces.nauvis.find_entities_filtered{area={{221,238},{237,293}},type={'transport-belt','underground-belt','splitter'}}) do
 for l=1,b.get_max_transport_line_index() do for _,n in pairs({'bob-sodium-hydroxide','bob-bauxite-ore'}) do local c=b.get_transport_line(l).get_item_count(n)
 if c>0 then local k=n..' x='..b.position.x..' lane'..l o[k]=(o[k] or 0)+c end end end end rcon.print(helpers.table_to_json(o))""")

    def window(self):
        """3600 ticks in six steps; returns the aggregated window record."""
        if self.last is None:
            lua(self.r, "game.tick_paused=true")
            self.last = self.sample()
            self.fs = self.fluid_state()
        first = prev = self.last
        wall, hist, brains = 0.0, collections.Counter(), 0
        crude_low, spot_resets, reset_calls = 4000000000, 0, 0
        dstat, ostat, mstat = collections.Counter(), collections.defaultdict(collections.Counter), collections.defaultdict(collections.Counter)
        ex, furn, starved = [], collections.defaultdict(collections.Counter), []
        for _ in range(NSUB):
            if self.topup:
                crude_low = min(crude_low, int(lua(self.r, "local lo=4e9 for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{name='crude-oil'}) do lo=math.min(lo,e.amount) end rcon.print(lo)")))
                n = topup(self.r, self.topup)
                spot_resets += n
                reset_calls += n > 0
            t = time.time()
            step_ticks(self.r, SUB)
            wall += time.time() - t
            cur = self.sample()
            brains += cur["brains"]  # the chests are cleared at every sample
            starved.append(luaj(self.r, MISSING))
            for i, m in enumerate(self.machines):
                s = self.status.get(cur["m"][2 * i], str(cur["m"][2 * i]))
                hist[(m["rec"], s)] += 1
                if m["rec"] == "iron-plate":
                    furn[(m["x"], m["y"])][s] += 1
                mstat[m["n"]][s] += 1
            for i in range(len(self.drills)):
                s = self.status.get(cur["d"][i], str(cur["d"][i]))
                dstat[s] += 1
                ostat[self.ore_of(self.drills[i]["x"])][s] += 1
            ex.append(self.extras())
            prev = cur
        crafts = collections.Counter()
        for i, m in enumerate(self.machines):
            crafts[m["rec"]] += prev["m"][2 * i + 1] - first["m"][2 * i + 1]
        # drills have no products_finished: ore rate comes from the force's production statistics, so only the mean per drill is known
        ore = {}
        for name, n in collections.Counter(self.ore_of(d["x"]) for d in self.drills).items():
            it = self.item(name)
            rate = (prev["mined"].get(it, 0) - first["mined"].get(it, 0)) / 60.0
            ore[name] = {"n": n, "total": round(rate, 2), "mean": round(rate / n, 2), "min": "-", "max": "-"}
        self.last = prev
        st = collections.defaultdict(dict)
        for (rec, s), n in hist.items():
            st[rec][s] = n
        p = self.power()
        fa, fb = self.fs, self.fluid_state()
        self.fs = fb
        flows = {k: {"made_s": round((v["made"] - fa["flow"].get(k, v)["made"]) / 60.0, 1), "used_s": round((v["used"] - fa["flow"].get(k, v)["used"]) / 60.0, 1)} for k, v in fb["flow"].items()}
        over = {f: dict(flows.get(f, {}), voided_s=round((fb["over"][f]["voided"] - fa["over"][f]["voided"]) / 60.0, 1), header_fill=round(fb["over"][f]["header"], 3)) for f in OVER}
        return {"starved": starved_summary(self.watched, starved), "oxygen_by_recipe": fluid_by_recipe(crafts, dict(self.oxygen)), "oxygen": over["bob-oxygen"], "chlorine": over["bob-chlorine"], "h2s": over["bob-hydrogen-sulfide"], "alumina_belts": self.alumina_belts(), "fluid_levels": {k: {"max": round(v["max"], 3), "min": round(v["min"], 3), "fill": round(v["sum"] / v["cap"], 3), "segments": v["n"]} for k, v in fb["levels"].items()},
                "fluid_flows": flows, "tick": prev["tick"], "ups": round(3600 / wall) if wall else 0, "brains": brains, "power": p, "networks": prev["networks"],
                "crafts_s": {k: round(v / 60.0, 4) for k, v in crafts.items()}, "status": st, "drill_status": dict(dstat),
                "crude_low_before_topup": crude_low if self.topup else None, "crude_spot_resets": spot_resets, "crude_reset_calls": reset_calls,
                "crude_s": round(float(lua(self.r, "rcon.print(game.forces.player.get_fluid_production_statistics(game.surfaces.nauvis).get_flow_count{name='crude-oil',category='input',precision_index=defines.flow_precision_index.one_minute,count=false}/60)")), 1),
                "ore_per_drill": ore, "ore_status": ostat, "type_status": mstat,
                "coal_belts": self.coal_belts(), "ore_belts": self.ore_belts(), "unpowered": self.unpowered(),
                "pumpjacks": prev["pj"], "extras": ex, "iron_furnaces": {"%s,%s" % k: dict(v) for k, v in furn.items()},
                # Lua tables keyed 1..3 arrive as a JSON list
                "plants": prev["plants"] if isinstance(prev["plants"], dict) else {str(i + 1): v for i, v in enumerate(prev["plants"])}}


def status_totals(w):
    out = collections.Counter()
    for rec, d in w["status"].items():
        out.update(d)
    return out
