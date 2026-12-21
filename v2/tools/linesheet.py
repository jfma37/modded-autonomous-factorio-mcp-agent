#!/usr/bin/env python3
"""Line-balancing sheet from registry-v2.json (offline, no game).
Usage: linesheet.py ../data/registry-v2.json ../merged.json --out ../data/linesheet-v2 [--hand 8] [--derate 0.8] [--belt 75] [--scale X]
--scale: design rate / target rate, default from ../data/design.json. 1.05 = every recipe is sized for 1.05 robot brains/s (5% spare capacity, Joseph's choice 2026-12-13 after the third run
gave 0.947/s with 15 recipes at exactly full load). crafts_per_s, machines and item flows are at the design rate; target_crafts_per_s is at 1.0/s.
Per recipe: fastest allowed machine, exact/rounded count, tiles, MW, utilisation, inserters per port.
Per item: produced, consumed, boundary need, Ultimate belts. Inserter limit = 60*rotation_speed*hand*derate (chest to chest upper bound)."""
import argparse, json, math, os
DESIGN = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'design.json')))
ap = argparse.ArgumentParser(); ap.add_argument('registry'); ap.add_argument('merged')
ap.add_argument('--out', default='linesheet'); ap.add_argument('--hand', type=float, default=8)
ap.add_argument('--derate', type=float, default=0.8); ap.add_argument('--belt', type=float, default=75.0)
ap.add_argument('--scale', type=float, default=DESIGN['scale'])
a = ap.parse_args()
R = json.load(open(a.registry)); M = json.load(open(a.merged))
INS = {n: M['inserter'][n]['rotation_speed'] for n in ('fast-inserter', 'bob-express-inserter')}
# measured in game (Factorio 2.1.25), items/s: (pickup from a belt, drop onto a belt). The old formula (hand, derate) is kept only for the header line.
MEAS = {'fast-inserter': (12.4, 12.5), 'bob-express-inserter': (30.4, 26.1)}
tp = {n: min(v) for n, v in MEAS.items()}
rows = []; flow = {}; ports_total = {n: 0 for n in INS}; over_fast = []
for name, r in R['recipes'].items():
    opts = r['machines']
    m = max(opts, key=lambda k: (R['machines'][k]['speed'], 'electronics' in k))
    mm = R['machines'][m]; speed = mm['speed']
    cps = r['crafts_per_s'] * a.scale; exact = cps * r['time'] / speed; n = math.ceil(exact - 1e-9)
    per_machine = cps / n  # crafts/s at design load
    ports = []
    for side, lst in (('in', r['in']), ('out', r['out'])):
        for x in lst:
            rate = x['amount'] * x.get('probability', 1) * per_machine
            tot = x['amount'] * x.get('probability', 1) * cps
            f = flow.setdefault(x['name'], {'type': x['type'], 'made': 0.0, 'used': 0.0})
            f['made' if side == 'out' else 'used'] += tot
            if x['type'] == 'item':
                col = 0 if side == 'in' else 1
                nf = math.ceil(rate / MEAS['fast-inserter'][col] - 1e-9); ne = math.ceil(rate / MEAS['bob-express-inserter'][col] - 1e-9)
                ports.append((side, x['name'], round(rate, 2), nf, ne))
                ports_total['fast-inserter'] += nf * n; ports_total['bob-express-inserter'] += ne * n
                if nf > 1: over_fast.append((name, x['name'], round(rate, 2), nf, ne))
    kw = mm['power_kw']; w, h = mm['size']
    rows.append(dict(recipe=name, machine=m, speed=speed, exact=round(exact, 2), n=n, util=round(exact / n, 3),
                     tiles=n * w * h, mw=round(n * kw / 1000, 2), crafts_per_s=round(cps, 3), target_crafts_per_s=round(r['crafts_per_s'], 3), ports=ports,
                     other_options=[k for k in opts if k != m]))
tot = {}
for r in rows:
    t = tot.setdefault(r['machine'], dict(n=0, tiles=0, mw=0.0)); t['n'] += r['n']; t['tiles'] += r['tiles']; t['mw'] = round(t['mw'] + r['mw'], 2)
items = {}
for k, f in flow.items():
    net = f['made'] - f['used']
    items[k] = dict(type=f['type'], made=round(f['made'], 2), used=round(f['used'], 2), boundary_in=round(-net, 2) if net < -1e-6 else 0,
                    surplus=round(net, 2) if net > 1e-6 else 0, belts=math.ceil(f['used'] / a.belt - 1e-9) if f['type'] == 'item' else None)
out = dict(params=vars(a), machines=tot, total_machines=sum(t['n'] for t in tot.values()), total_tiles=sum(t['tiles'] for t in tot.values()),
           total_mw=round(sum(t['mw'] for t in tot.values()), 1), inserter_limits_per_s=tp, inserter_ports_total=ports_total,
           ports_over_one_fast=len(over_fast), recipes=rows, items=items)
json.dump(out, open(a.out + '.json', 'w'), indent=1)
L = ['# Line sheet v2 (target %s at %s/s, sized for %s/s)' % (R['meta']['target'], R['meta']['rate_per_s'], round(R['meta']['rate_per_s'] * a.scale, 3)), '',
     f"Machines {out['total_machines']}, machine tiles {out['total_tiles']}, machine power {out['total_mw']} MW. Measured inserter limit (belt pickup / belt drop): " + ', '.join(f'{k} {v[0]} / {v[1]} /s' for k, v in MEAS.items()), '',
     '| Recipe | Machine | Exact | Built | Util | Tiles | MW | Crafts/s | Ports over 1 fast ins. |', '|---|---|---|---|---|---|---|---|---|']
for r in rows:
    ov = sum(1 for p in r['ports'] if p[3] > 1)
    L.append(f"| {r['recipe']} | {r['machine'].replace('bob-','')} | {r['exact']} | {r['n']} | {r['util']:.0%} | {r['tiles']} | {r['mw']} | {r['crafts_per_s']} | {ov} |")
L += ['', '| Item | Type | Made /s | Used /s | Boundary in /s | Surplus /s | Ultimate belts |', '|---|---|---|---|---|---|---|']
for k, v in sorted(items.items(), key=lambda kv: -kv[1]['used']):
    L.append(f"| {k} | {v['type']} | {v['made']} | {v['used']} | {v['boundary_in'] or ''} | {v['surplus'] or ''} | {v['belts'] if v['belts'] is not None else 'pipe'} |")
open(a.out + '.md', 'w').write('\n'.join(L) + '\n')
print(f"machines {out['total_machines']}  tiles {out['total_tiles']}  MW {out['total_mw']}  ports over 1 fast inserter {len(over_fast)}")
for m, t in tot.items(): print(' ', m, t)
print('inserters (lower bound, one set of ports per machine) if all fast', ports_total['fast-inserter'], 'if all express', ports_total['bob-express-inserter'])
for o in over_fast: print('  over 1 fast:', o)
