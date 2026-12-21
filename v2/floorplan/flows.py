#!/usr/bin/env python3
"""Slice-to-slice flow matrix for the v2 chain (offline). Reads ../data/registry-v2.json + ../data/linesheet-v2.json.
Output: flows-v2.json and flows-v2.md. Each item flow: producer slice -> consumer slices with items/s at the design rate (../data/design.json), belts (75/s)."""
import json, math, sys
R = json.load(open('../data/registry-v2.json')); L = json.load(open('../data/linesheet-v2.json'))
SCALE = json.load(open('../data/design.json'))['scale']          # registry rates are at 1.0 /s: the flows are at the design rate
if L['params'].get('scale') != SCALE: sys.exit('the line sheet is not sized for scale %s: rerun tools/linesheet.py' % SCALE)
SLICE = {}
def put(s, names):
    for n in names: SLICE[n] = s
put('S1', ['copper-cable', 'bob-tinned-copper-cable', 'bob-gilded-copper-cable'])
put('S2', ['bob-solder', 'bob-solder-alloy'])
put('S3', ['bob-silicon-wafer', 'bob-silicon-powder'])
put('S4', ['bob-resin-wood', 'bob-synthetic-wood', 'plastic-bar', 'bob-glass', 'bob-silicon-nitride', 'carbon'])
put('S5', ['bob-basic-electronic-components', 'bob-electronic-components', 'bob-integrated-electronics', 'bob-processing-electronics'])
put('S6', ['bob-wooden-board', 'bob-phenolic-board', 'bob-fibreglass-board', 'bob-basic-circuit-board', 'bob-circuit-board', 'bob-superior-circuit-board',
           'bob-multi-layer-circuit-board', 'cp-electronic-circuit-board', 'cp-advanced-circuit-board', 'cp-processing-board', 'cp-advanced-processing-board'])
put('S7', ['electronic-circuit', 'advanced-circuit', 'processing-unit', 'bob-advanced-processing-unit'])
put('S8', ['bob-robot-brain-4', 'bob-module-case'])
miss = [k for k in R['recipes'] if k not in SLICE]
if miss: sys.exit('unmapped recipes: %s' % miss)
rows = {r['recipe']: r for r in L['recipes']}
made = {}; used = {}   # item -> slice -> rate
for name, r in R['recipes'].items():
    s = SLICE[name]; cps = r['crafts_per_s'] * SCALE
    for side, lst in (('out', r['out']), ('in', r['in'])):
        for x in lst:
            rate = x['amount'] * x.get('probability', 1) * cps
            (made if side == 'out' else used).setdefault(x['name'], {}).setdefault(s, [0.0, x['type']])[0] += rate
            (made if side == 'out' else used)[x['name']][s][1] = x['type']
flows = []   # (item, type, src, dst, rate)
boundary = []  # (item, type, dst, rate)
for it in sorted(set(made) | set(used)):
    prod = made.get(it, {}); cons = used.get(it, {})
    ty = (list(prod.values()) + list(cons.values()))[0][1]
    tot_made = sum(v[0] for v in prod.values())
    if not prod:
        for s, v in cons.items(): boundary.append((it, ty, s, v[0]))
        continue
    if len(prod) != 1: sys.exit('item %s has several producer slices: %s' % (it, list(prod)))
    ps = next(iter(prod))
    for s, v in cons.items():
        if s != ps: flows.append((it, ty, ps, s, v[0]))
inner = {}
for it in sorted(set(made)):
    for s, v in made[it].items():
        c = used.get(it, {}).get(s)
        if c: inner.setdefault(s, []).append((it, round(min(c[0], v[0]), 2)))
mat = {}
for it, ty, a, b, r in flows:
    m = mat.setdefault((a, b), {'items': [], 'belts': 0, 'rate': 0.0})
    m['items'].append((it, ty, round(r, 2)))
    m['belts'] += 0 if ty == 'fluid' else math.ceil(r / 75 - 1e-9)
    m['rate'] += 0 if ty == 'fluid' else r
out = dict(slice_map=SLICE, flows=[dict(item=i, type=t, src=a, dst=b, rate=round(r, 2), belts=(0 if t == 'fluid' else math.ceil(r / 75 - 1e-9))) for i, t, a, b, r in flows],
           boundary=[dict(item=i, type=t, dst=s, rate=round(r, 2), belts=(0 if t == 'fluid' else math.ceil(r / 75 - 1e-9))) for i, t, s, r in boundary],
           inner=inner)
json.dump(out, open('flows-v2.json', 'w'), indent=1)
md = ['# Slice flows v2', '', '## Slice to slice (item belts = ceil(rate/75), fluids not counted)', '', '| From | To | Belts | Items |', '|---|---|---|---|']
for (a, b), m in sorted(mat.items()):
    md.append('| %s | %s | %d | %s |' % (a, b, m['belts'], '; '.join('%s %.1f%s' % (i, r, '' if t == 'item' else ' (fluid)') for i, t, r in m['items'])))
md += ['', '## Boundary to slice', '', '| Item | Type | To | Rate /s | Belts |', '|---|---|---|---|---|']
for b in sorted(out['boundary'], key=lambda x: (x['item'], x['dst'])):
    md.append('| %s | %s | %s | %.1f | %s |' % (b['item'], b['type'], b['dst'], b['rate'], b['belts'] or 'pipe'))
md += ['', '## Inside a slice (direct handoff, no inter-slice belt)', '']
for s, l in sorted(inner.items()): md.append('- %s: %s' % (s, ', '.join('%s %.1f' % x for x in sorted(l, key=lambda x: -x[1]))))
open('flows-v2.md', 'w').write('\n'.join(md) + '\n')
print('\n'.join(md))
