#!/usr/bin/env python3
"""Layout generator, slice 3: silicon wafers (bob-assembling-machine-6) and silicon powder at 1.0 robot brain/s.

Pair block (13 tiles wide, machines stacked every 3 tiles) = two mirrored columns of 3x3 machines around one shared silicon-plate belt:
  x tile:  0 out | 1 inserter | 2-4 machines | 5 inserter | 6 silicon plate | 7 inserter | 8-10 machines | 11 inserter | 12 out
Every machine takes 0.7 plates/s (one fast inserter) and puts its product (wafers 5.6 /s, powder 0.7 /s) on the outer belt with one fast inserter,
alternating far/near lane so that 11 wafer machines (61.6 /s) fill both lanes of one belt evenly.
Default (sized for 1.05 robot brains/s): 6 wafer pair blocks, 3 of 2 x 10 and 3 of 2 x 9 machines (114 machines, 638.4 wafers/s, need 633.4; at most 10 per column = 56 wafers/s
on one belt, 75% per lane) and 1 powder pair block of 11 + 11 machines (22, 15.4 powder/s, need 15.1). Before: 5 x (11 + 11) wafer, 11 + 10 powder (1.0/s).
All belts run south; plates enter at the top edge, products leave at the bottom edge.
Usage: gen_wafer_slice.py --all-items ../../data/all-items.json --merged ../merged.json --tesi-path ../../agent --out wafer_slice [--wafers '10,10;9,9' --powder 11,11]"""
import argparse, json, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--all-items', required=True); ap.add_argument('--merged', required=True)
ap.add_argument('--tesi-path', required=True); ap.add_argument('--out', default='wafer_slice')
ap.add_argument('--wafers', default='10,10;10,10;10,10;9,9;9,9;9,9', help='wafer pair blocks: west,east machines; ...')
ap.add_argument('--powder', default='11,11', help='machines in the west,east column of the powder pair block'); a = ap.parse_args()
sys.path.insert(0, a.tesi_path)
from tesi.validate import load_sizes, validate, load_power, validate_power
from tesi.blueprint import encode
from tesi.connect import check, load_protos
from tesi.wires import load_wire_reach, wire_poles, validate_wires          # copper wires in the blueprint (slice 3 game test: a script import leaves poles unwired)
reach = load_wire_reach(a.all_items)
MACH, BELT, POLE, FAST = 'bob-assembling-machine-6', 'bob-ultimate-transport-belt', 'bob-medium-electric-pole-4', 'fast-inserter'
N, E, S, W = 0, 4, 8, 12
WIDTH = 13
MIRROR_DIR = {E: W, W: E, N: N, S: S}


def build(pairs):
    """pairs: list of (recipe, n_west, n_east)."""
    ents = []

    def add(name, x, y, **k):
        ents.append(dict(entity_number=len(ents) + 1, name=name, position=dict(x=x, y=y), **k))
    height = max(max(nw, ne) for _, nw, ne in pairs) * 3
    for p, (recipe, nw, ne) in enumerate(pairs):
        ox = p * WIDTH

        def put(name, x, y, mirror, **k):
            if mirror:
                x = WIDTH - x
                if 'direction' in k: k['direction'] = MIRROR_DIR[k['direction']]
                for key in ('pickup_position', 'drop_position'):
                    if key in k: k[key] = [-k[key][0], k[key][1]]
            add(name, ox + x, y, **k)
        hp = max(nw, ne) * 3
        for bx in (0.5, 6.5, 12.5):
            for y in range(height): add(BELT, ox + bx, y + .5, direction=S)   # every belt runs to the block bottom (pairs of unequal height)
        for mirror, n in ((False, nw), (True, ne)):
            for k in range(n):
                y0 = 3 * k
                put(MACH, 3.5, y0 + 1.5, mirror, recipe=recipe)
                put(FAST, 5.5, y0 + .5, mirror, direction=E)                         # silicon plate from the middle belt
                if k % 2 == 0: put(FAST, 1.5, y0 + 1.5, mirror, direction=E)         # product onto the outer belt, far lane
                else: put(FAST, 1.5, y0 + 1.5, mirror, direction=E, pickup_position=[1, 0], drop_position=[-.8, 0])   # near lane
        prow = [py for py in (5.5, 17.5, 29.5) if py < hp + 1]
        if prow[-1] + 3.5 < hp: prow.append(hp - 1.5)                       # short column: one more pole so the last machine is in a supply area
        for py in prow: put(POLE, 5.5, py, False)
    return {'blueprint': {'item': 'blueprint', 'label': 'tesi v2 wafer slice 3', 'entities': ents, 'version': 562949954076673}}, height


sizes = load_sizes(a.all_items); protos, recipes = load_protos(a.merged); supply, consumers = load_power(a.all_items)
rate = protos[MACH]['crafting_speed'] / recipes['bob-silicon-wafer'].get('energy_required', .5)
rates = {'bob-silicon-wafer': rate, 'bob-silicon-powder': protos[MACH]['crafting_speed'] / recipes['bob-silicon-powder'].get('energy_required', .5)}
pw, pe = (int(v) for v in a.powder.split(','))
wpairs = [tuple(int(v) for v in q.split(',')) for q in a.wafers.split(';')]
pairs = [('bob-silicon-wafer', w_, e_) for w_, e_ in wpairs] + [('bob-silicon-powder', pw, pe)]
bp, H = build(pairs)
e1 = validate(bp, sizes); bp['blueprint']['wires'] = bp['blueprint'].get('wires', []) + wire_poles(bp, reach); e2 = validate_power(bp, sizes, supply, consumers, substation=POLE) + validate_wires(bp, reach); r = check(bp, protos, sizes, recipes, rates)
ents = bp['blueprint']['entities']; cnt = {}
for e in ents: cnt[e['name']] = cnt.get(e['name'], 0) + 1
xs = [x for e in ents for x in (e['position']['x'] - sizes[e['name']][0] / 2, e['position']['x'] + sizes[e['name']][0] / 2)]
ys = [y for e in ents for y in (e['position']['y'] - sizes[e['name']][1] / 2, e['position']['y'] + sizes[e['name']][1] / 2)]
waf = [e for e in ents if e.get('recipe') == 'bob-silicon-wafer']; pod = [e for e in ents if e.get('recipe') == 'bob-silicon-powder']
kw = float(protos[MACH]['energy_usage'].replace('kW', ''))
rep = dict(validate_errors=e1, power_errors=e2, connect_errors=r['errors'], connect_warnings=r['warnings'], info=r['info'],
           machines=len(waf) + len(pod), wafer_machines=len(waf), powder_machines=len(pod), bbox_tiles=round((max(xs) - min(xs)) * (max(ys) - min(ys))),
           bbox=[round(max(xs) - min(xs)), round(max(ys) - min(ys))], machine_tiles=9 * (len(waf) + len(pod)), belts=cnt[BELT], inserters=cnt[FAST], poles=cnt[POLE],
           machine_mw=round((len(waf) + len(pod)) * kw / 1000, 2), wafer_out_per_s=round(len(waf) * rates['bob-silicon-wafer'] * 8, 1),
           powder_out_per_s=round(len(pod) * rates['bob-silicon-powder'], 1), plate_in_per_s=round((len(waf) * rates['bob-silicon-wafer'] + len(pod) * rates['bob-silicon-powder']), 1),
           wafer_out_belts=2 * len(wpairs), wafer_per_out_belt_max=round(max(max(q) for q in wpairs) * rates['bob-silicon-wafer'] * 8, 1))
json.dump(bp, open(a.out + '.json', 'w')); open(a.out + '.txt', 'w').write(encode(bp)); json.dump(rep, open(a.out + '_report.json', 'w'), indent=1)
print({k: v for k, v in rep.items() if k not in ('validate_errors', 'power_errors', 'connect_errors', 'connect_warnings', 'info')})
print('errors validate/power/connect', len(e1), len(e2), len(r['errors']), 'warnings', len(r['warnings']), r['info'])
for m in (e1 + e2 + r['errors'] + r['warnings'])[:20]: print('  ', m)
