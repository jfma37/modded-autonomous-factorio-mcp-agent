#!/usr/bin/env python3
"""Layout generator, slice 1: copper cable + tinned copper cable at 1.0/s (boundary: copper plate, tin plate).
Cell = column of 5 machines C1 T1 C2 T2 C3 (3 copper-cable, 2 tinned) with direct insertion C->T (no belt for cable).
Run = RUN_CELLS cells stacked along 2 input belts (east: copper, tin) and 2 output belts (west: one per T row).
Default 9 runs x 2 cells: 2 tinned machines per output belt = 48/s, 24/s per lane (6 runs x 3 cells put 72/s on a belt, 96% per lane; rule <= 80%).
Output tinned cable lands on both lanes of each output belt via a custom near-lane drop vector (adjustable inserter).
Usage: gen_cable_slice.py --all-items ../../data/all-items.json --merged ../merged.json --tesi-path ../../agent --out cable_slice
"""
import argparse, json, math, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--all-items', required=True); ap.add_argument('--merged', required=True)
ap.add_argument('--tesi-path', required=True); ap.add_argument('--out', default='cable_slice'); ap.add_argument('--runs', type=int, default=9)
ap.add_argument('--run-cells', type=int, default=2); a = ap.parse_args()
sys.path.insert(0, a.tesi_path)
from tesi.validate import load_sizes, validate, load_power, validate_power
from tesi.blueprint import encode
from tesi.connect import check, load_protos
from tesi.wires import load_wire_reach, wire_poles, validate_wires          # copper wires in the blueprint (slice 3 game test: a script import leaves poles unwired)
reach = load_wire_reach(a.all_items)
MACH, BELT, POLE = 'bob-electronics-machine-3', 'bob-ultimate-transport-belt', 'bob-medium-electric-pole-4'
FAST, EXP, LEXP = 'fast-inserter', 'bob-express-inserter', 'long-bob-express-inserter'
PITCH, CELL_H, RUN_W = 15, 14, 9

def build(runs, cells):
    ents = []
    def add(name, x, y, **k): ents.append(dict(entity_number=len(ents) + 1, name=name, position=dict(x=x, y=y), **k))
    H = PITCH * cells - 1
    for r in range(runs):
        ox = r * RUN_W
        for bx in (-2.5, -1.5, 3.5, 4.5):  # OUT-b, OUT-a, copper, tin: flow south
            for y in range(H + 1): add(BELT, ox + bx, y + .5, direction=8)
        for c in range(cells):
            oy = c * PITCH
            for i, rec in enumerate(['copper-cable', 'bob-tinned-copper-cable', 'copper-cable', 'bob-tinned-copper-cable', 'copper-cable']):
                top = oy + 3 * i; tin = rec.startswith('bob-')
                add(MACH, ox + 1, top + 1, recipe=rec)
                if not tin: add(FAST, ox + 2.5, top + .5, direction=4)                  # copper plate from east belt
                else:
                    add(LEXP, ox + 2.5, top + .5, direction=4)                          # tin plate, reach 2 over the copper belt
                    out_belt_far = (i == 1)
                    if out_belt_far:                                                    # T1 -> OUT-a (x -1.5): far lane default, near lane custom drop
                        add(EXP, ox - .5, top + .5, direction=4)
                        add(EXP, ox - .5, top + 1.5, direction=4, pickup_position=[1, 0], drop_position=[-.8, 0])
                    else:                                                               # T2 -> OUT-b (x -2.5): long inserters over OUT-a
                        add(LEXP, ox - .5, top + .5, direction=4)
                        add(LEXP, ox - .5, top + 1.5, direction=4, pickup_position=[2, 0], drop_position=[-1.8, 0])
            for gap_y, up in ((oy + 2.5, 0), (oy + 5.5, 8), (oy + 8.5, 0), (oy + 11.5, 8)):  # cable machine -> tinned machine
                add(EXP, ox + .5, gap_y, direction=up)
            add(POLE, ox + 1.5, oy + 5.5); add(POLE, ox + 1.5, oy + 11.5)
    return {'blueprint': {'item': 'blueprint', 'label': f'tesi v2 cable slice {runs}x{cells} cells', 'entities': ents, 'version': 562949954076673}}

sizes = load_sizes(a.all_items); protos, recipes = load_protos(a.merged); supply, consumers = load_power(a.all_items)
rates = {}
for rec in ('copper-cable', 'bob-tinned-copper-cable'):
    rates[rec] = protos[MACH]['crafting_speed'] / recipes[rec].get('energy_required', .5)  # crafts/s at 100% machine speed
report = {}
for tag, runs in (('run', 1), ('slice', a.runs)):
    bp = build(runs, a.run_cells)
    e1 = validate(bp, sizes); bp['blueprint']['wires'] = bp['blueprint'].get('wires', []) + wire_poles(bp, reach); e2 = validate_power(bp, sizes, supply, consumers, substation=POLE) + validate_wires(bp, reach)
    r = check(bp, protos, sizes, recipes, rates)
    ents = bp['blueprint']['entities']; xs = [x for e in ents for x in (e['position']['x'] - sizes[e['name']][0] / 2, e['position']['x'] + sizes[e['name']][0] / 2)]
    ys = [y for e in ents for y in (e['position']['y'] - sizes[e['name']][1] / 2, e['position']['y'] + sizes[e['name']][1] / 2)]
    cnt = {}
    for e in ents: cnt[e['name']] = cnt.get(e['name'], 0) + 1
    mach = cnt[MACH]; c_m = sum(1 for e in ents if e.get('recipe') == 'copper-cable'); t_m = mach - c_m
    kw = protos[MACH]['energy_usage']; kw = float(kw.replace('kW', '')) if isinstance(kw, str) else kw
    report[tag] = dict(validate_errors=e1, power_errors=e2, connect_errors=r['errors'], connect_warnings=r['warnings'], info=r['info'],
                       machines=mach, copper_cable_machines=c_m, tinned_machines=t_m, bbox_tiles=round((max(xs) - min(xs)) * (max(ys) - min(ys))),
                       machine_tiles=mach * 4, entity_counts=cnt, belts=cnt[BELT], inserters=sum(v for k, v in cnt.items() if 'inserter' in k), poles=cnt[POLE], machine_mw=round(mach * kw / 1000, 2),
                       tinned_out_per_s=round(t_m * rates['bob-tinned-copper-cable'] * 3, 1), copper_in_per_s=round(c_m * rates['copper-cable'], 1), tin_in_per_s=round(t_m * rates['bob-tinned-copper-cable'], 1))
    json.dump(bp, open(f'{a.out}_{tag}.json', 'w')); open(f'{a.out}_{tag}.txt', 'w').write(encode(bp))
json.dump(report, open(a.out + '_report.json', 'w'), indent=1)
for tag, v in report.items():
    print(tag, {k: v[k] for k in ('machines', 'tinned_machines', 'bbox_tiles', 'belts', 'inserters', 'poles', 'machine_mw', 'tinned_out_per_s', 'copper_in_per_s', 'tin_in_per_s')})
    print('  errors validate/power/connect:', len(v['validate_errors']), len(v['power_errors']), len(v['connect_errors']), 'warnings', len(v['connect_warnings']), v['info'])
    for m in (v['validate_errors'] + v['power_errors'] + v['connect_errors'] + v['connect_warnings'])[:6]: print('   ', m)
