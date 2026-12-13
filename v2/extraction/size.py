#!/usr/bin/env python3
"""Stage 2 sizing (offline, nothing built): what it takes to make every boundary input of the v2 factory from raw resources.
Demand = what the boundary wall supplies at 1.0 robot brain 4/s (plates, quartz, coal, steel from v2/handover/handover.json 'boundary';
fluids from v2/data/linesheet-v2.json). One recipe per item (CHOICE below, every name checked against v2/merged.json); byproducts
offset other demands, surplus is listed (it would be voided or burnt). Machines: the highest tier with the recipe's category
(verified in data/all-items.json), no modules, no mining productivity research.
Raw resources: ores by bob-mining-drill-4 (mining speed 8, 1.1 MW, 3x3: items/s = 8 / mining_time), crude oil by bob-pumpjack-3 (speed 5;
ASSUMPTION 100% yield = 10 crude per cycle -> 50 /s per pumpjack), water by offshore-pump (1,200 /s, needs water tiles), air by bob-air-pump-4.
Usage (from v2/extraction): size.py  -> size.json, size.md"""
import json, math, os, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__)); V2 = os.path.normpath(os.path.join(HERE, '..')); REPO = os.path.normpath(os.path.join(V2, '..'))
sys.path.insert(0, os.path.join(REPO, 'agent'))
from tesi.connect import load_protos
protos, recipes = load_protos(os.path.join(V2, 'merged.json'))
items = json.load(open(os.path.join(REPO, 'data', 'all-items.json')))

CHOICE = {
    'copper-plate': 'copper-plate', 'bob-tin-plate': 'bob-tin-plate', 'iron-plate': 'iron-plate', 'bob-silver-plate': 'bob-silver-plate',
    'bob-gold-plate': 'bob-gold-plate', 'bob-silicon-plate': 'bob-silicon-plate', 'bob-titanium-plate': 'bob-titanium-plate',
    'bob-aluminium-plate': 'bob-aluminium-plate', 'bob-alumina': 'bob-alumina', 'steel-plate': 'steel-plate', 'carbon': 'carbon',
    'bob-calcium-chloride': 'bob-calcium-chloride', 'bob-limestone': 'bob-limestone', 'bob-hydrogen-chloride': 'bob-hydrogen-chloride',
    'bob-chlorine': 'bob-salt-water-electrolysis', 'bob-sodium-hydroxide': 'bob-salt-water-electrolysis', 'bob-salt': 'bob-salt',
    'bob-pure-water': 'bob-pure-water', 'bob-hydrogen': 'bob-water-electrolysis', 'bob-oxygen': 'bob-water-electrolysis',
    'petroleum-gas': 'light-oil-cracking', 'light-oil': 'advanced-oil-processing', 'heavy-oil': 'advanced-oil-processing',
    'bob-hydrogen-sulfide': 'bob-petroleum-gas-sweetening',
    'sulfuric-acid': 'sulfuric-acid', 'sulfur': 'bob-sulfur-3', 'bob-ferric-chloride-solution': 'bob-ferric-chloride-solution',
    'bob-nitrogen': 'bob-nitrogen', 'bob-liquid-air': 'bob-liquid-air', 'bob-nitric-acid': 'bob-nitric-acid',
    'bob-nitrogen-dioxide': 'bob-nitrogen-dioxide', 'bob-nitric-oxide': 'bob-nitric-oxide', 'ammonia': 'ammonia',
    'bob-hydrogen-peroxide': 'bob-hydrogen-peroxide',
}
RAW = {'copper-ore', 'bob-tin-ore', 'iron-ore', 'bob-silver-ore', 'bob-gold-ore', 'bob-quartz', 'bob-rutile-ore', 'bob-bauxite-ore', 'coal', 'stone',
       'crude-oil', 'water'}
# Oil: advanced oil processing for light and heavy oil, light oil cracked to petroleum gas; the sour gas byproduct is always sweetened
# (more petroleum gas plus hydrogen sulfide for sulfur), so bob-petroleum-gas-sweetening also runs on whatever sour gas is left over.
EXTRA = ['bob-petroleum-gas-sweetening']


def amt(x):
    a = x.get('amount')
    if a is None: a = (x.get('amount_min', 0) + x.get('amount_max', 0)) / 2
    return a * x.get('probability', 1)


def machines_for(cat):
    best = None
    for sec in ('vanilla', 'modified_vanilla', 'added'):
        for kind in ('assembling-machine', 'furnace'):
            for n, p in items.get(sec, {}).get(kind, {}).items():
                if cat in (p.get('crafting_categories') or []) and (best is None or p['crafting_speed'] > best[1]):
                    best = (n, p['crafting_speed'], p.get('energy_usage'), p.get('collision_box'))
    return best


def kw(s):
    s = str(s)
    for u, f in (('MW', 1000), ('kW', 1), ('W', 1e-3)):
        if s.endswith(u): return float(s[:-len(u)]) * f
    return 0.0


def main():
    hand = json.load(open(os.path.join(V2, 'handover', 'handover.json')))
    ls = json.load(open(os.path.join(V2, 'data', 'linesheet-v2.json')))
    demand = {it: b['used'] for it, b in hand['boundary'].items()}
    for it, row in ls['items'].items():
        if row.get('type') == 'fluid' and row.get('boundary_in'): demand[it] = row['boundary_in']
    for r in [CHOICE[i] for i in CHOICE] + EXTRA:
        assert r in recipes, r
    chosen = sorted(set(CHOICE.values()) | set(EXTRA))
    x = {r: 0.0 for r in chosen}
    by_recipe = collections.defaultdict(list)
    for it, r in CHOICE.items(): by_recipe[r].append(it)
    def flows(xx):
        prod, cons = collections.Counter(), collections.Counter()
        for r in chosen:
            for i in recipes[r]['ingredients']: cons[i['name']] += amt(i) * xx[r]
            for o in recipes[r]['results'] or []: prod[o['name']] += amt(o) * xx[r]
        return prod, cons
    for it_ in range(3000):                                          # fixed point: each chosen recipe runs just enough for its item(s)
        prod, cons = flows(x); new = dict(x)
        for r, its in by_recipe.items():
            need = 0.0
            for it in its:
                out = sum(amt(o) for o in recipes[r]['results'] if o['name'] == it)
                own = out * x[r]
                need = max(need, (demand.get(it, 0) + cons[it] - (prod[it] - own)) / out)
            new[r] = max(0.0, need)
        sg = prod['bob-sour-gas'] - cons['bob-sour-gas'] + 20 * x['bob-petroleum-gas-sweetening']   # all sour gas gets sweetened
        new['bob-petroleum-gas-sweetening'] = max(new['bob-petroleum-gas-sweetening'], sg / 20)
        diff = max(abs(new[r] - x[r]) for r in chosen)
        x = {r: x[r] + 0.5 * (new[r] - x[r]) for r in chosen}
        if diff < 1e-7: break
    net = collections.Counter(demand)
    for r in chosen:
        for i in recipes[r]['ingredients']: net[i['name']] += amt(i) * x[r]
        for o in recipes[r]['results'] or []: net[o['name']] -= amt(o) * x[r]
    rows = []; tot_m = tot_mw = tot_tiles = 0
    for r in chosen:
        if x[r] <= 1e-9: continue
        cats = recipes[r].get('categories') or [recipes[r].get('category', 'crafting')]
        m = machines_for(cats[0]); t = recipes[r].get('energy_required', .5)
        n = x[r] * t / m[1]; nm = math.ceil(n - 1e-9); (ax, ay), (bx, by) = m[3]; tiles = round(bx - ax) * round(by - ay)
        mw = n * kw(m[2]) / 1000 + nm * kw(m[2]) / 30 / 1000
        rows.append(dict(recipe=r, machine=m[0], crafts_s=x[r], exact=n, n=nm, tiles=nm * tiles, mw=mw)); tot_m += nm; tot_mw += mw; tot_tiles += nm * tiles
    raw = {i: net[i] for i in RAW if net[i] > 1e-9}
    res = {n: p for sec in ('vanilla', 'modified_vanilla', 'added') for n, p in items.get(sec, {}).get('resource', {}).items()}
    ext = []
    for i, v in sorted(raw.items(), key=lambda t: -t[1]):
        if i == 'water':
            n = math.ceil(v / 1200 - 1e-9); ext.append(dict(raw=i, per_s=v, entity='offshore-pump', each=1200, n=n, tiles=n * 2, mw=0))
        elif i == 'crude-oil':
            n = math.ceil(v / 50 - 1e-9); ext.append(dict(raw=i, per_s=v, entity='bob-pumpjack-3', each=50, n=n, tiles=n * 9, mw=n * 0.36))
        else:
            each = 8 / res[i]['minable']['mining_time']; n = math.ceil(v / each - 1e-9)
            ext.append(dict(raw=i, per_s=v, entity='bob-mining-drill-4', each=each, n=n, tiles=n * 9, mw=n * 1.1))
    surplus = {i: -v for i, v in net.items() if v < -1e-6}
    out = dict(demand=demand, recipes=rows, raw=raw, extraction=ext, surplus=surplus,
               totals=dict(machines=tot_m, machine_tiles=tot_tiles, machine_mw=round(tot_mw, 1),
                           extractors=sum(e['n'] for e in ext), extractor_tiles=sum(e['tiles'] for e in ext), extractor_mw=round(sum(e['mw'] for e in ext), 1)))
    json.dump(out, open(os.path.join(HERE, 'size.json'), 'w'), indent=1)
    L = ['# Stage 2 sizing: boundary inputs made from raw resources (offline estimate)', '',
         'Generated by `v2/extraction/size.py`. Nothing is built. Highest machine tier per category, no modules, no mining productivity; '
         'pumpjacks assumed at 100% yield (50 crude/s each). Machine tiles are the machines alone: belts, pipes, inserters and routing '
         'roughly double or triple that (the stage 1 factory: 6,606 machine tiles in a 137,000 tile box). Recipe choice is fixed by hand and not '
         'optimised: the refineries are sized by heavy oil, which leaves light oil, hydrogen and hydrogen sulfide over (see Surplus); a linear '
         'program over the alternative recipes (basic or bob oil processing, brine electrolysis, sulfur from petroleum gas) would trim it.', '',
         '## Demand at the wall (1.0 robot brain 4/s)', '', '| item | /s |', '|---|---|']
    L += [f'| {i} | {v:,.1f} |' for i, v in sorted(demand.items(), key=lambda t: -t[1])]
    L += ['', '## Processing', '', '| recipe | machine | crafts/s | machines (exact) | machines | tiles | MW |', '|---|---|---|---|---|---|---|']
    L += [f"| {r['recipe']} | {r['machine']} | {r['crafts_s']:.2f} | {r['exact']:.1f} | {r['n']} | {r['tiles']:,} | {r['mw']:.1f} |" for r in sorted(rows, key=lambda r: -r['mw'])]
    L += [f"| **total** | | | | **{tot_m:,}** | **{tot_tiles:,}** | **{tot_mw:,.1f}** |", '', '## Extraction', '',
          '| raw | /s | entity | each /s | count | tiles | MW |', '|---|---|---|---|---|---|---|']
    L += [f"| {e['raw']} | {e['per_s']:,.1f} | {e['entity']} | {e['each']:g} | {e['n']:,} | {e['tiles']:,} | {e['mw']:.1f} |" for e in ext]
    T = out['totals']
    L += [f"| **total** | | | | **{T['extractors']:,}** | **{T['extractor_tiles']:,}** | **{T['extractor_mw']:,.1f}** |", '',
          '## Surplus (made as byproduct, not used)', '', '| item | /s |', '|---|---|']
    L += [f'| {i} | {v:,.1f} |' for i, v in sorted(surplus.items(), key=lambda t: -t[1])]
    L += ['', f"Power for stage 2: about {T['machine_mw'] + T['extractor_mw']:,.0f} MW on top of the factory's measured 493 MW.", '']
    open(os.path.join(HERE, 'size.md'), 'w').write('\n'.join(L))
    print('\n'.join(L))


if __name__ == '__main__':
    main()
