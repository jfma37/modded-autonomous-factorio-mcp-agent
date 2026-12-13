#!/usr/bin/env python3
"""Layout generator, slice 2: solder alloy (mixing furnaces) and solder (electronics machines) at 1.0 robot brain/s.

Cell (one column, 31 tiles tall): F S F S F S F S F  = 5 alloy furnaces (3x3) and 4 solder machines (2x2) stacked along y.
  Furnace -> solder machine by direct insertion (one fast inserter in the 1-tile gap above and one below every solder machine),
  so alloy never touches a belt. 5 furnaces make 31.4 alloy/s, 4 solder machines use up to 32/s: the furnaces are the limit.
Pair block (16 tiles wide) = two mirrored columns around two shared input belts:
  x tile:  0 solder out | 1 resin | 2 inserters | 3-5 machines | 6 inserters | 7 tin | 8 copper+silver | 9 inserters | 10-12 machines | 13 inserters | 14 resin | 15 solder out
  Furnaces take tin (short inserter) and copper+silver (long inserter, one item per lane on that belt) from the middle belts.
  Solder machines take resin from the outer belt next to them (short) and put solder on the outer-most belt (long inserter, alternating far/near lane,
  so one belt carries 4 x 10 = 40 solder/s on both lanes).
Default (sized for 1.05 robot brains/s): 3 pair blocks of 5 F + 4 S per column and 1 pair block of 6 F + 5 S per column = 42 furnaces + 34 solder machines
(line sheet at 1.05: 42 + 33). Before (1.0/s): 4 pair blocks of 5 F + 4 S = 40 + 32. All belts run south; inputs enter at the top edge, solder leaves at the bottom edge.
Usage: gen_solder_slice.py --all-items ../../data/all-items.json --merged ../merged.json --tesi-path ../../agent --out solder_slice [--cols '4,4;5,5']"""
import argparse, json, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--all-items', required=True); ap.add_argument('--merged', required=True)
ap.add_argument('--tesi-path', required=True); ap.add_argument('--out', default='solder_slice'); ap.add_argument('--cols', default='4,4;4,4;4,4;5,5', help='solder machines in the west,east column of each pair block (a column with k solder machines has k + 1 furnaces)'); a = ap.parse_args()
sys.path.insert(0, a.tesi_path)
from tesi.validate import load_sizes, validate, load_power, validate_power
from tesi.blueprint import encode
from tesi.connect import check, load_protos
from tesi.wires import load_wire_reach, wire_poles, validate_wires          # copper wires in the blueprint (slice 3 game test: a script import leaves poles unwired)
reach = load_wire_reach(a.all_items)
FURN, MACH = 'bob-electric-chemical-mixing-furnace-2', 'bob-electronics-machine-3'
BELT, POLE = 'bob-ultimate-transport-belt', 'bob-medium-electric-pole-4'
FAST, LFAST = 'fast-inserter', 'long-fast-inserter'
N, E, S, W = 0, 4, 8, 12
PITCH, H, WIDTH = 7, 31, 16          # row pitch of the cell, cell height, pair block width
MIRROR_DIR = {E: W, W: E, N: N, S: S}


def build(cols):
    ents = []
    Hb = 7 * max(max(c) for c in cols) + 3                       # block height: every belt runs to the bottom

    def add(name, x, y, **k):
        ents.append(dict(entity_number=len(ents) + 1, name=name, position=dict(x=x, y=y), **k))

    for p, (kw, ke) in enumerate(cols):
        ox = p * WIDTH

        def put(name, x, y, mirror, **k):
            """x is given for the west column; mirror=True puts it in the east column (x -> 16 - x, east/west swapped, vectors mirrored)."""
            if mirror:
                x = WIDTH - x
                if 'direction' in k: k['direction'] = MIRROR_DIR[k['direction']]
                for key in ('pickup_position', 'drop_position'):
                    if key in k: k[key] = [-k[key][0], k[key][1]]
            add(name, ox + x, y, **k)

        # belts, all flowing south
        for bx in (0.5, 1.5, 7.5, 8.5, 14.5, 15.5):
            for y in range(Hb): add(BELT, ox + bx, y + .5, direction=S)
        for mirror, k in ((False, kw), (True, ke)):
            for i in range(k + 1):                                   # furnaces
                r = i * PITCH
                put(FURN, 4.5, r + 1.5, mirror, recipe='bob-solder-alloy')
                put(FAST, 6.5, r + .5, mirror, direction=E)      # tin from the middle belt next to the furnace
                put(LFAST, 6.5, r + 1.5, mirror, direction=E)    # copper + silver from the far middle belt
            for i in range(k):                                   # solder machines
                s = i * PITCH + 4
                put(MACH, 4.0, s + 1.0, mirror, recipe='bob-solder')
                put(FAST, 2.5, s + .5, mirror, direction=W)      # resin from the outer belt next to it
                if i % 2 == 0: put(LFAST, 2.5, s + 1.5, mirror, direction=E)                                          # solder onto the outer-most belt, far lane
                else: put(LFAST, 2.5, s + 1.5, mirror, direction=E, pickup_position=[2, 0], drop_position=[-1.8, 0])   # near lane
                put(FAST, 3.5, s - .5, mirror, direction=N)      # alloy from the furnace above
                put(FAST, 3.5, s + 2.5, mirror, direction=S)     # alloy from the furnace below
            for py in (6.5, 17.5, 27.5, 34.5, 41.5)[:k - 1]: put(POLE, 5.5, py, mirror)
    return {'blueprint': {'item': 'blueprint', 'label': 'tesi v2 solder slice 2', 'entities': ents, 'version': 562949954076673}}


sizes = load_sizes(a.all_items); protos, recipes = load_protos(a.merged); supply, consumers = load_power(a.all_items)
rates = {'bob-solder-alloy': protos[FURN]['crafting_speed'] / recipes['bob-solder-alloy'].get('energy_required', .5),
         'bob-solder': protos[MACH]['crafting_speed'] / recipes['bob-solder'].get('energy_required', .5)}
cols = [tuple(int(v) for v in q.split(',')) for q in a.cols.split(';')]
bp = build(cols)
e1 = validate(bp, sizes); bp['blueprint']['wires'] = bp['blueprint'].get('wires', []) + wire_poles(bp, reach); e2 = validate_power(bp, sizes, supply, consumers, substation=POLE) + validate_wires(bp, reach); r = check(bp, protos, sizes, recipes, rates)
ents = bp['blueprint']['entities']; cnt = {}
for e in ents: cnt[e['name']] = cnt.get(e['name'], 0) + 1
xs = [x for e in ents for x in (e['position']['x'] - sizes[e['name']][0] / 2, e['position']['x'] + sizes[e['name']][0] / 2)]
ys = [y for e in ents for y in (e['position']['y'] - sizes[e['name']][1] / 2, e['position']['y'] + sizes[e['name']][1] / 2)]
nf = cnt[FURN]; ns = cnt[MACH]
kw_f = float(protos[FURN]['energy_usage'].replace('kW', '')); kw_s = float(protos[MACH]['energy_usage'].replace('kW', ''))
alloy_cap = nf * rates['bob-solder-alloy'] * 11                       # items/s the furnaces can make
alloy_need = ns * rates['bob-solder'] * 4                             # items/s the solder machines can use
solder_out = min(alloy_cap / 4 * 5, ns * rates['bob-solder'] * 5)
rep = dict(validate_errors=e1, power_errors=e2, connect_errors=r['errors'], connect_warnings=r['warnings'], info=r['info'],
           machines=nf + ns, furnaces=nf, solder_machines=ns, bbox_tiles=round((max(xs) - min(xs)) * (max(ys) - min(ys))),
           bbox=[round(max(xs) - min(xs)), round(max(ys) - min(ys))], machine_tiles=9 * nf + 4 * ns, belts=cnt[BELT],
           inserters=sum(v for k, v in cnt.items() if 'inserter' in k), poles=cnt[POLE], machine_mw=round((nf * kw_f + ns * kw_s) / 1000, 2),
           alloy_capacity_per_s=round(alloy_cap, 1), alloy_demand_per_s=round(alloy_need, 1), solder_out_per_s=round(solder_out, 1),
           tin_in_per_s=round(nf * rates['bob-solder-alloy'] * 9, 1), copper_in_per_s=round(nf * rates['bob-solder-alloy'], 1), silver_in_per_s=round(nf * rates['bob-solder-alloy'], 1),
           resin_in_per_s=round(solder_out / 5, 1))
json.dump(bp, open(a.out + '.json', 'w')); open(a.out + '.txt', 'w').write(encode(bp)); json.dump(rep, open(a.out + '_report.json', 'w'), indent=1)
print({k: v for k, v in rep.items() if k not in ('validate_errors', 'power_errors', 'connect_errors', 'connect_warnings', 'info')})
print('errors validate/power/connect', len(e1), len(e2), len(r['errors']), 'warnings', len(r['warnings']), r['info'])
for m in (e1 + e2 + r['errors'] + r['warnings'])[:20]: print('  ', m)
