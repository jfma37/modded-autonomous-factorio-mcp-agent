#!/usr/bin/env python3
"""Port and belt budget from linesheet-v2.json + registry-v2.json + merged.json (offline).
Usage: budget.py ../data/linesheet-v2.json ../data/registry-v2.json ../merged.json --out ../data/budget-v2 [--belt 75] [--pipe-cap 1000]
  belts: dedicated (1 item, both lanes) and lane pairs (items sharing a belt, one item per lane)
  taps: consumers of each item (splitter taps = consumers - 1)
  ports: cheapest inserter type that gives one inserter per port; else flagged 'multi'
  edge: machine perimeter tiles vs inserter needs (fluid ports excluded: they use the machine's pipe connections)
  wall: boundary supply per item (belts or pipes). --pipe-cap is a PLACEHOLDER to be measured in the world."""
import argparse, json, math
ap = argparse.ArgumentParser()
for x in ('sheet', 'registry', 'merged'): ap.add_argument(x)
ap.add_argument('--out', default='budget'); ap.add_argument('--belt', type=float, default=75.0)
ap.add_argument('--pipe-cap', type=float, default=1000.0); a = ap.parse_args()
S = json.load(open(a.sheet)); R = json.load(open(a.registry)); M = json.load(open(a.merged))
# Measured in game (Factorio 2.1.25), items/s: (pickup from a belt, drop onto a belt) and kW at full duty. Ports are assumed belt-fed and belt-delivering (worst case).
# bob-steam-inserter does not run (fluid powered), so it is not offered. Long variants move the same items/s as the short ones.
MEAS = {'fast-inserter': (12.4, 12.5, 24.3), 'bob-express-inserter': (30.4, 26.1, 90.7), 'bob-express-bulk-inserter': (38.2, 32.0, 226.5)}
types = list(MEAS)
tp = {n: min(v[0], v[1]) for n, v in MEAS.items()}          # per inserter, the lower of pickup and drop
def pick(rate, side):
    col = 0 if side == 'in' else 1
    for n in types:
        if rate <= MEAS[n][col]: return n, 1
    n = 'bob-express-bulk-inserter'; return n, math.ceil(rate / MEAS[n][col])
def duty_kw(n, rate, side):
    col = 0 if side == 'in' else 1
    return rate / MEAS[n][col] * MEAS[n][2]
hand = der = None
cons = {}; recs = {r['recipe']: r for r in S['recipes']}
for name, r in R['recipes'].items():
    for x in r['in']: cons.setdefault(x['name'], []).append(name)
rows = []; ins_total = {}; flagged = []; edge_bad = []; kw_total = [0.0]
for name, rr in recs.items():
    mm = R['machines'][rr['machine']]; w, h = mm['size']; perimeter = 2 * (w + h)
    need = 0; sel = []
    for side, item, rate, nf, ne in rr['ports']:
        t, c = pick(rate, side); need += c; ins_total[t] = ins_total.get(t, 0) + c * rr['n']
        kw_total[0] += duty_kw(t, rate, side) * rr['n']
        sel.append((side, item, rate, t, c))
        if c > 1: flagged.append((name, item, rate, c))
    if need > perimeter: edge_bad.append((name, need, perimeter))
    rows.append(dict(recipe=name, machine=rr['machine'], n=rr['n'], inserters_per_machine=need, edge_tiles=perimeter, ports=sel))
items = {}
for k, v in S['items'].items():
    d = dict(type=v['type'], used=v['used'], made=v['made'], boundary_in=v['boundary_in'], consumers=cons.get(k, []))
    if v['type'] == 'item':
        d['belts_dedicated'] = math.ceil(v['used'] / a.belt - 1e-9); d['lanes_needed'] = math.ceil(v['used'] / (a.belt / 2) - 1e-9)
        d['splitter_taps'] = max(0, len(d['consumers']) - 1)
    else:
        d['pipes_at_cap'] = math.ceil(v['used'] / a.pipe_cap - 1e-9)
    items[k] = d
wall = {k: v for k, v in items.items() if v['boundary_in']}
out = dict(params=vars(a), inserter_limits=tp, inserter_totals=ins_total, inserter_mw_duty_scaled=round(kw_total[0] / 1000, 1), measured=MEAS, multi_inserter_ports=flagged, edge_overflow=edge_bad,
           wall={k: dict(rate=v['boundary_in'], belts=v.get('belts_dedicated'), pipes=v.get('pipes_at_cap')) for k, v in wall.items()},
           item_belts_total=sum(v.get('belts_dedicated', 0) for v in items.values()), items=items, recipes=rows)
json.dump(out, open(a.out + '.json', 'w'), indent=1)
L = ['# Port and belt budget v2', '', "Measured inserter rates /s (pickup from belt, drop onto belt, kW at full duty): " + ', '.join(f'{k} {v[0]} / {v[1]} / {v[2]}' for k, v in MEAS.items()),
     f"Inserters, one set per machine (lower bound, shared ports not merged): {ins_total}; inserter power at the design duty {round(kw_total[0] / 1000, 1)} MW", f"Ports needing more than one inserter: {len(flagged)}; recipes whose inserters exceed the machine perimeter: {len(edge_bad)}", '',
     '## Boundary wall', '| Item | Rate /s | Ultimate belts | Pipes at cap |', '|---|---|---|---|']
for k, v in sorted(out['wall'].items(), key=lambda kv: -kv[1]['rate']): L.append(f"| {k} | {v['rate']} | {v['belts'] or ''} | {v['pipes'] or ''} |")
L += ['', '## Item belts (dedicated belt = one item on both lanes)', '| Item | Used /s | Dedicated belts | Lanes | Splitter taps | Consumers |', '|---|---|---|---|---|---|']
for k, v in sorted(items.items(), key=lambda kv: -kv[1]['used']):
    if v['type'] == 'item': L.append(f"| {k} | {v['used']} | {v['belts_dedicated']} | {v['lanes_needed']} | {v['splitter_taps']} | {len(v['consumers'])} |")
L += ['', '## Ports above one inserter or one fast inserter', '| Recipe | Port item | Rate /s per machine | Inserters |', '|---|---|---|---|']
for f in flagged: L.append(f"| {f[0]} | {f[1]} | {f[2]} | {f[3]} |")
L += ['', '## Per machine: inserters vs perimeter tiles', '| Recipe | Machines | Inserters per machine | Perimeter tiles |', '|---|---|---|---|']
for r in rows: L.append(f"| {r['recipe']} | {r['n']} | {r['inserters_per_machine']} | {r['edge_tiles']} |")
open(a.out + '.md', 'w').write('\n'.join(L) + '\n')
print('inserters', ins_total, 'MW', round(kw_total[0] / 1000, 1)); print('multi-inserter ports', flagged); print('edge overflow', edge_bad)
print('item belts total (dedicated)', out['item_belts_total']); print('wall', {k: (v['belts'] or v['pipes']) for k, v in out['wall'].items()})
