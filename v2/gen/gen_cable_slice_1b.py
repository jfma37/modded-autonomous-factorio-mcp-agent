#!/usr/bin/env python3
"""Layout generator, slice 1b: plain copper cable (for belts) and gilded copper cable at 1.0/s.
Gilded column: cell A = C G C G C (2 gilded), cell B = C G C (1 gilded); direct insertion cable->gilded, gold plate over the copper belt by a long inserter.\nCell A outputs onto OUT-a (x -1.5), cell B by long inserters onto OUT-b (x -2.5): lanes 24 and 12 /s (one belt for all 3 had 36/s = 96% per lane).
Plain cable pair block: 2 columns of 4 copper-cable machines around one shared copper-plate belt; each side has its own output belt, both lanes filled by a default and a custom (near lane) drop vector.
Usage: gen_cable_slice_1b.py --all-items ../../data/all-items.json --merged ../merged.json --tesi-path ../../agent --out cable_slice_1b"""
import argparse, json, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--all-items', required=True); ap.add_argument('--merged', required=True)
ap.add_argument('--tesi-path', required=True); ap.add_argument('--out', default='cable_slice_1b')
ap.add_argument('--pair-blocks', type=int, default=3); ap.add_argument('--half', default='4,1', help='machines in each half block (one column)')
ap.add_argument('--gilded', type=int, default=4, choices=(3, 4), help='gilded machines: 3 = C G C G C + C G C (1.0/s), 4 = C G C G C G C G C (1.05/s)'); a = ap.parse_args()
sys.path.insert(0, a.tesi_path)
from tesi.validate import load_sizes, validate, load_power, validate_power
from tesi.blueprint import encode
from tesi.connect import check, load_protos
from tesi.wires import load_wire_reach, wire_poles, validate_wires          # copper wires in the blueprint (slice 3 game test: a script import leaves poles unwired)
reach = load_wire_reach(a.all_items)
MACH, BELT, POLE = 'bob-electronics-machine-3', 'bob-ultimate-transport-belt', 'bob-medium-electric-pole-4'
FAST, EXP, LEXP = 'fast-inserter', 'bob-express-inserter', 'long-bob-express-inserter'
E, W = 4, 12

def build(pair_blocks, halves, gilded):
    ents = []
    def add(name, x, y, **k): ents.append(dict(entity_number=len(ents) + 1, name=name, position=dict(x=x, y=y), **k))
    # ---- gilded column at ox=0: belts OUT -1.5, copper 3.5, gold 4.5
    H = 23 if gilded == 3 else 26
    for bx in (-1.5, 3.5, 4.5):
        for y in range(H + 1): add(BELT, bx, y + .5, direction=8)
    for y in range(15 if gilded == 3 else 14, H + 1): add(BELT, -2.5, y + .5, direction=8)          # OUT-b for cell B: one belt with 3 gilded machines had lanes at 96% (rule: <= 80%)
    seq = [('copper-cable', 0), ('bob-gilded-copper-cable', 3), ('copper-cable', 6), ('bob-gilded-copper-cable', 9), ('copper-cable', 12)]
    if gilded == 3: seq += [('copper-cable', 15), ('bob-gilded-copper-cable', 18), ('copper-cable', 21)]
    else: seq += [('bob-gilded-copper-cable', 15), ('copper-cable', 18), ('bob-gilded-copper-cable', 21), ('copper-cable', 24)]   # one column, 5 C feed 4 G (C12 feeds G9 and G15)
    for rec, top in seq:
        add(MACH, 1, top + 1, recipe=rec)
        if rec == 'copper-cable': add(FAST, 2.5, top + .5, direction=E)
        elif top < 15:
            add(LEXP, 2.5, top + .5, direction=E)                                   # gold plate over the copper belt
            add(EXP, -.5, top + .5, direction=E)                                    # far lane
            add(EXP, -.5, top + 1.5, direction=E, pickup_position=[1, 0], drop_position=[-.8, 0])  # near lane
        else:                                                                       # cell B: long inserters over OUT-a onto OUT-b (x -2.5)
            add(LEXP, 2.5, top + .5, direction=E)
            add(LEXP, -.5, top + .5, direction=E, pickup_position=[2, 0], drop_position=[-2.2, 0])  # far lane
            add(LEXP, -.5, top + 1.5, direction=E, pickup_position=[2, 0], drop_position=[-1.8, 0])  # near lane
    gins = ((2.5, 0), (5.5, 8), (8.5, 0), (11.5, 8)) + (((17.5, 0), (20.5, 8)) if gilded == 3 else ((14.5, 0), (17.5, 8), (20.5, 0), (23.5, 8)))
    for gy, up in gins: add(EXP, .5, gy, direction=up)
    for py in ((5.5, 11.5, 17.5) if gilded == 3 else (5.5, 11.5, 17.5, 23.5)): add(POLE, 1.5, py)
    # ---- plain cable blocks to the east of the gilded column
    ox = 12; oy = H - 8  # plain blocks sit at the bottom so their belts leave the blueprint at the same edge as the gilded belts
    def column(ox, side, n=4):  # side 'W': machines at ox..ox+2 output to the west; 'E': machines at ox+5..ox+7 output east
        mx = ox + 1 if side == 'W' else ox + 6
        for k in range(n):
            top = oy + 2 * k
            add(MACH, mx, top + 1, recipe='copper-cable')
            if side == 'W':
                add(FAST, ox + 2.5, top + .5, direction=E)
                add(EXP, ox - .5, top + .5, direction=E); add(EXP, ox - .5, top + 1.5, direction=E, pickup_position=[1, 0], drop_position=[-.8, 0])
            else:
                add(FAST, ox + 4.5, top + .5, direction=W)
                add(EXP, ox + 7.5, top + .5, direction=W); add(EXP, ox + 7.5, top + 1.5, direction=W, pickup_position=[-1, 0], drop_position=[.8, 0])
    for b in range(pair_blocks + len(halves)):
        both = b < pair_blocks
        belts = [ox - 1.5, ox + 3.5] + ([ox + 8.5] if both else [])
        for bx in belts:
            for y in range(9): add(BELT, bx, oy + y + .5, direction=8)
        column(ox, 'W', 4 if both else halves[b - pair_blocks]); 
        if both: column(ox, 'E')
        add(POLE, ox + 2.5, oy + 3.5)
        ox += 11
    return {'blueprint': {'item': 'blueprint', 'label': 'tesi v2 cable slice 1b', 'entities': ents, 'version': 562949954076673}}

sizes = load_sizes(a.all_items); protos, recipes = load_protos(a.merged); supply, consumers = load_power(a.all_items)
rates = {r: protos[MACH]['crafting_speed'] / recipes[r].get('energy_required', .5) for r in ('copper-cable', 'bob-gilded-copper-cable')}
bp = build(a.pair_blocks, [int(v) for v in a.half.split(',') if v], a.gilded)
e1 = validate(bp, sizes); bp['blueprint']['wires'] = bp['blueprint'].get('wires', []) + wire_poles(bp, reach); e2 = validate_power(bp, sizes, supply, consumers, substation=POLE) + validate_wires(bp, reach); r = check(bp, protos, sizes, recipes, rates)
ents = bp['blueprint']['entities']; cnt = {}
for e in ents: cnt[e['name']] = cnt.get(e['name'], 0) + 1
xs = [x for e in ents for x in (e['position']['x'] - sizes[e['name']][0] / 2, e['position']['x'] + sizes[e['name']][0] / 2)]
ys = [y for e in ents for y in (e['position']['y'] - sizes[e['name']][1] / 2, e['position']['y'] + sizes[e['name']][1] / 2)]
cab = [e for e in ents if e.get('recipe') == 'copper-cable']; gil = [e for e in ents if e.get('recipe') == 'bob-gilded-copper-cable']
plain = len(cab) - 5; kw = float(protos[MACH]['energy_usage'].replace('kW', ''))
rep = dict(validate_errors=e1, power_errors=e2, connect_errors=r['errors'], connect_warnings=r['warnings'], info=r['info'], machines=len(cab) + len(gil),
           cable_machines=len(cab), gilded_machines=len(gil), plain_cable_machines=plain, bbox_tiles=round((max(xs) - min(xs)) * (max(ys) - min(ys))),
           machine_tiles=4 * (len(cab) + len(gil)), belts=cnt[BELT], inserters=sum(v for k, v in cnt.items() if 'inserter' in k), poles=cnt[POLE],
           machine_mw=round((len(cab) + len(gil)) * kw / 1000, 2), plain_cable_out_per_s=round(plain * rates['copper-cable'] * 2, 1),
           gilded_out_per_s=round(len(gil) * rates['bob-gilded-copper-cable'] * 3, 1), copper_in_per_s=round(len(cab) * rates['copper-cable'], 1), gold_in_per_s=round(len(gil) * rates['bob-gilded-copper-cable'], 1))
json.dump(bp, open(a.out + '.json', 'w')); open(a.out + '.txt', 'w').write(encode(bp)); json.dump(rep, open(a.out + '_report.json', 'w'), indent=1)
print({k: v for k, v in rep.items() if k not in ('validate_errors', 'power_errors', 'connect_errors', 'connect_warnings', 'info')})
print('errors validate/power/connect', len(e1), len(e2), len(r['errors']), 'warnings', len(r['warnings']), r['info'])
for m in (e1 + e2 + r['errors'] + r['warnings'])[:8]: print('  ', m)
