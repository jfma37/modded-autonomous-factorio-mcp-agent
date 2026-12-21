#!/usr/bin/env python3
"""Stage 2 recipe plan by linear programming (offline): which processing recipes turn raw resources into every boundary input
of the v2 factory, and how many max-tier machines each needs.

Model (all rates per second, at the factory's design rate, line sheet --scale):
  variables  x_r >= 0  crafts/s of every candidate recipe r (all recipes whose machine family is allowed and whose ingredients
                       can be made from raw resources), s_i >= 0 raw resource i taken from the ground
  balance    for every item i:  sum_r (out_ir - in_ir) x_r + s_i = d_i      (no surplus: a byproduct must be used or voided;
                                                                              only fluids have void recipes, bob-void-pump)
  objective  minimise  sum_r tiles_r * machines_r(x_r) + raw cost + LAMBDA * MW
             machines_r = x_r * time_r / speed(machine_r); tiles = machine collision box rounded up; MW = energy_usage x machines.
Demand d: the factory's boundary items (v2/handover/handover.json 'boundary') and boundary fluids (line sheet), plus the coal and
water of the steam plants (810 MW block: 202.5 coal/s and 5,400 water/s at full load, measured) for the factory + stage 2 power.
Allowed machines (Joseph 2026-12-11/13: max tier of each family): bob-electric-chemical-mixing-furnace-2, bob-chemical-plant-4,
bob-electrolyser-5, bob-oil-refinery-4, bob-distillery-5, bob-air-pump-4, bob-void-pump. Raw: the infinite ore variants in the
Editor Extensions menu (creative-mod_infinite-*), crude oil, water (offshore pumps).
Scale and measured drill rates come from v2/data/design.json. The plant size depends on the power, which depends on the solution: the loop must
settle within --power-iter rounds (lp.json records converged, iterations, power_residual_mw), otherwise nothing is written.
Usage (from v2/extraction): lp.py [--power-iter 6]  ->  lp.json, lp.md"""
import argparse, collections, json, math, os, sys
import numpy as np
from scipy.optimize import linprog
HERE = os.path.dirname(os.path.abspath(__file__)); V2 = os.path.normpath(os.path.join(HERE, '..')); REPO = os.path.normpath(os.path.join(V2, '..'))
sys.path.insert(0, os.path.join(REPO, 'agent'))
from tesi.connect import load_protos
ap = argparse.ArgumentParser(); ap.add_argument('--power-iter', type=int, default=6); ap.add_argument('--lam', type=float, default=1.0,
                                                                                                          help='tiles per MW in the objective')
a = ap.parse_args()
protos, recipes = load_protos(os.path.join(V2, 'merged.json'))
DESIGN = json.load(open(os.path.join(V2, 'data', 'design.json')))
DRILLS, ORE_BELT = DESIGN['drills_per_ore_belt'], DESIGN['ore_belt_rate']
ITEMS = json.load(open(os.path.join(REPO, 'data', 'all-items.json')))

FAMILIES = ['bob-electric-chemical-mixing-furnace-2', 'bob-chemical-plant-4', 'bob-electrolyser-5', 'bob-oil-refinery-4', 'bob-distillery-5',
            'bob-air-pump-4', 'bob-void-pump']
INF = {n: p for sec in ('vanilla', 'modified_vanilla', 'added') for n, p in ITEMS.get(sec, {}).get('resource', {}).items()}
ORES = sorted(n[len('creative-mod_infinite-'):] for n in INF if n.startswith('creative-mod_infinite-'))
RAW = set(ORES) | {'crude-oil', 'water'}
PLANT_MW, PLANT_COAL, PLANT_WATER = 810.0, 202.5, 5400.0          # measured 2026-12-12 (v2 world): 90 boilers + 90 turbines
FACTORY_MW = 498.0                                                # third whole-chain run, measured on the plant
# raw cost in tiles per unit/s: an ore belt takes DRILLS drills (9 tiles each) for ORE_BELT /s; an offshore pump (2 tiles) 1,200 /s; a pumpjack 675 /s
RAW_COST = {'water': 2 / 1200, 'crude-oil': 9 / 675}


def kw(s):
    s = str(s)
    for u, f in (('MW', 1000), ('kW', 1), ('W', 1e-3)):
        if s.endswith(u): return float(s[:-len(u)]) * f
    return 0.0


def amt(x):
    v = x.get('amount')
    if v is None: v = (x.get('amount_min', 0) + x.get('amount_max', 0)) / 2
    return v * x.get('probability', 1)


def lst(v): return v if isinstance(v, list) else []


MACH = {}
for sec in ('vanilla', 'modified_vanilla', 'added'):
    for kind in ('assembling-machine', 'furnace'):
        for n, p in ITEMS.get(sec, {}).get(kind, {}).items():
            if n in FAMILIES:
                (ax, ay), (bx, by) = p['collision_box']
                MACH[n] = dict(speed=p['crafting_speed'], kw=kw(p.get('energy_usage')), tiles=math.ceil(bx - ax) * math.ceil(by - ay),
                               cats=p.get('crafting_categories') or [])
assert set(MACH) == set(FAMILIES), set(FAMILIES) - set(MACH)


def machine_for(r):
    cats = r.get('categories') or [r.get('category', 'crafting')]
    best = None
    for n, m in MACH.items():
        if any(c in m['cats'] for c in cats):
            key = (m['speed'], -m['tiles'], -m['kw'])
            if best is None or key > best[1]: best = (n, key)
    return best[0] if best else None


# ---- candidate recipes: allowed machine, ingredients reachable from raw
cand = {}
for name, r in recipes.items():
    if name.startswith(('creative-mod', 'item-')) or 'incineration' in name: continue
    m = machine_for(r)
    if not m: continue
    ins, outs = lst(r.get('ingredients')), lst(r.get('results'))
    if not ins and m != 'bob-air-pump-4': continue                  # nothing from nothing, except air
    cand[name] = dict(m=m, t=r.get('energy_required', .5), ins=[(i['name'], amt(i)) for i in ins], outs=[(o['name'], amt(o)) for o in outs])
reach = set(RAW); changed = True
while changed:
    changed = False
    for name, c in cand.items():
        if all(i in reach for i, _ in c['ins']):
            for o, _ in c['outs']:
                if o not in reach: reach.add(o); changed = True
cand = {n: c for n, c in cand.items() if all(i in reach for i, _ in c['ins'])}

# ---- demand at the factory wall (design rate)
hand = json.load(open(os.path.join(V2, 'handover', 'handover.json'))); ls = json.load(open(os.path.join(V2, 'data', 'linesheet-v2.json')))
scale = DESIGN['scale']
if ls['params'].get('scale') != scale: raise SystemExit(f'the line sheet is not sized for scale {scale}: rerun tools/linesheet.py')
wall = {it: b['used'] for it, b in hand['boundary'].items()}
for it, row in ls['items'].items():
    if row.get('type') == 'fluid' and row.get('boundary_in'): wall[it] = row['boundary_in']
missing = [i for i in wall if i not in reach]
assert not missing, missing


def solve(extra_mw):
    plants = (FACTORY_MW * scale + extra_mw) / PLANT_MW
    demand = collections.Counter(wall); demand['coal'] += plants * PLANT_COAL; demand['water'] += plants * PLANT_WATER
    rn = sorted(cand); items = sorted({i for c in cand.values() for i, _ in c['ins'] + c['outs']} | set(demand) | RAW)
    ix = {i: k for k, i in enumerate(items)}
    nr, nraw = len(rn), len(RAW); raws = sorted(RAW)
    A = np.zeros((len(items), nr + nraw)); b = np.zeros(len(items)); cost = np.zeros(nr + nraw)
    for j, r in enumerate(rn):
        c = cand[r]; m = MACH[c['m']]; per = c['t'] / m['speed']          # machines per craft/s
        for i, v in c['ins']: A[ix[i], j] -= v
        for o, v in c['outs']: A[ix[o], j] += v
        cost[j] = per * (m['tiles'] + a.lam * m['kw'] / 1000)
    for k, i in enumerate(raws):
        A[ix[i], nr + k] = 1; cost[nr + k] = RAW_COST.get(i, 9 * DRILLS / ORE_BELT)
    for i, v in demand.items(): b[ix[i]] = v
    res = linprog(cost, A_eq=A, b_eq=b, bounds=[(0, None)] * (nr + nraw), method='highs')
    if res.status != 0: raise SystemExit(f'LP: {res.message}')
    x = {r: res.x[j] for j, r in enumerate(rn) if res.x[j] > 1e-7}
    s = {i: res.x[nr + k] for k, i in enumerate(raws) if res.x[nr + k] > 1e-7}
    rows = []
    for r, v in sorted(x.items(), key=lambda t: -t[1] * cand[t[0]]['t'] / MACH[cand[t[0]]['m']]['speed']):
        c = cand[r]; m = MACH[c['m']]; ex = v * c['t'] / m['speed']; n = math.ceil(ex * (1 - 1e-9))
        rows.append(dict(recipe=r, machine=c['m'], crafts_s=v, exact=ex, n=n, tiles=n * m['tiles'], mw=ex * m['kw'] / 1000 + n * m['kw'] / 30000,
                         ins=c['ins'], outs=c['outs']))
    mw = sum(r_['mw'] for r_ in rows)
    return dict(plants=plants, demand=dict(demand), recipes=rows, raw=s, mw=mw, objective=res.fun, duals=None)


extra, converged = 0.0, False
for it in range(a.power_iter):
    sol = solve(extra)
    ext_mw = 0.0
    for i, v in sol['raw'].items():                                     # extraction power: drills 1.1 MW each, pumpjacks 0.36 MW, offshore 0
        if i in ORES: ext_mw += math.ceil(v / ORE_BELT) * DRILLS * 1.1
        elif i == 'crude-oil': ext_mw += math.ceil(v / 675) * 0.36
    new = sol['mw'] + ext_mw
    print(f'iteration {it}: stage 2 machines {sum(r["n"] for r in sol["recipes"])}, {sol["mw"]:.1f} MW + extraction {ext_mw:.1f} MW, plants {sol["plants"]:.2f}')
    residual, extra = abs(new - extra), new
    if residual < 0.5:
        converged = True
        break
if not converged:
    raise SystemExit(f'power loop did not converge in {a.power_iter} iterations (still moving {residual:.1f} MW): lp.json not written')
sol['extraction_mw'] = ext_mw; sol['stage2_mw'] = extra; sol['scale'] = scale; sol['wall'] = wall
sol['converged'] = converged; sol['iterations'] = it + 1; sol['power_residual_mw'] = round(residual, 3)
json.dump(sol, open(os.path.join(HERE, 'lp.json'), 'w'), indent=1)

# ---- report
L = ['# Stage 2 recipe plan (linear program)', '',
     f'Generated by `v2/extraction/lp.py`. Demand = the factory wall at the design rate ({scale:g} robot brains /s) plus the steam plants that '
     f'power the factory ({FACTORY_MW:g} MW measured x {scale:g}) and stage 2 ({extra:.0f} MW): {sol["plants"]:.2f} plants of {PLANT_MW:g} MW. '
     f'{len(cand)} candidate recipes (allowed machines, ingredients reachable from raw); the program picks {len(sol["recipes"])}. '
     'No byproduct is left over: it is used, or voided by a bob-void-pump if it is a fluid.', '',
     '| recipe | machine | crafts/s | machines (exact) | machines | tiles | MW |', '|---|---|---|---|---|---|---|']
for r in sol['recipes']:
    L.append(f"| {r['recipe']} | {r['machine']} | {r['crafts_s']:.2f} | {r['exact']:.1f} | {r['n']} | {r['tiles']:,} | {r['mw']:.1f} |")
L.append(f"| **total** | | | | **{sum(r['n'] for r in sol['recipes']):,}** | **{sum(r['tiles'] for r in sol['recipes']):,}** | **{sol['mw']:.1f}** |")
L += ['', '## Raw resources', '', '| raw | /s |', '|---|---|']
for i, v in sorted(sol['raw'].items(), key=lambda t: -t[1]): L.append(f'| {i} | {v:,.1f} |')
L += ['', f"Extraction power about {ext_mw:.0f} MW. Stage 2 total about {extra:.0f} MW (power loop converged in {sol['iterations']} iterations).", '', '## Demand', '', '| item | /s |', '|---|---|']
for i, v in sorted(sol['demand'].items(), key=lambda t: -t[1]): L.append(f'| {i} | {v:,.1f} |')
open(os.path.join(HERE, 'lp.md'), 'w').write('\n'.join(L) + '\n')
print('\n'.join(L[:12 + len(sol['recipes'])]))
