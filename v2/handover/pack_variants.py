#!/usr/bin/env python3
"""Game experiment for lane packer 5 (P = basic electronic components, Q = electronic components, 28.17 /s each).

Game tests 2026-12-12 (v2/measured/slices): the P side (inserters west of the packed belt, dropping on its east lane) reached 30.73 /s with
3 fast inserters and 35.85 with 4; the Q side (inserters east, dropping on the west lane) gave 25.14 with 3 and 23.42 with 4, its downstream
inserters waiting for room 75-85% of the time. Three things differ between the sides: inserter side, lane, item (packer 12 with gold plate on Q
is slow too, so not the item). Each variant below changes one thing; all sit side by side with their own sources and sink, belts flow south.

  V1 swap lanes: same sides, but each side drops on its NEAR lane (custom drop vector): P -> west lane, Q -> east lane. Tells side from lane.
  V2 spaced Q:  3 Q inserters on every second row (rows 0, 2, 4), P as built (3 on rows 0, 1, 2).
  V3 express Q: 2 bob-express-inserter on Q, 3 fast on P.
  V4 Q edge:    3 Q inserters with a custom drop 0.1 tile further into the west lane ([-1.3, 0] instead of the default 1.2).
Usage (from v2/handover): pack_variants.py --all-items ../../data/all-items.json --merged ../merged.json --tesi-path ../../agent
Writes pack5_variants_harness.json/.txt and pack5_variants_report.json (variant, x offset, packed belt x, lanes); --set 2 writes pack5_variants2_* (W1-W4), --set 3 pack5_variants3_* (S1-S3, sink test).
Result of set 1 (game, 2026-12-12, v2/measured/slices/pack5_variants.md): none passes; the west lane takes 25.6 /s with 3 adjacent fast inserters
whatever the item or side, the east lane 30.7; spacing Q on every second row gave 27.32 (closest)."""
import argparse, json, pathlib, sys
ap = argparse.ArgumentParser(); ap.add_argument('--all-items', required=True); ap.add_argument('--merged', required=True)
ap.add_argument('--tesi-path', required=True); ap.add_argument('--set', default='1', choices=['1', '2', '3']); a = ap.parse_args()
H = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, a.tesi_path); sys.path.insert(0, str(H.parent / 'gen'))
from tesi.validate import load_sizes, validate, load_power, validate_power
from tesi.blueprint import encode
from tesi.connect import check, load_protos
from tesi.wires import load_wire_reach, wire_poles, validate_wires
import harnesslib as HL
sizes = load_sizes(a.all_items); protos, recipes = load_protos(a.merged); supply, consumers = load_power(a.all_items); reach = load_wire_reach(a.all_items)
BELT, FAST, EXP, POLE, SPLIT = 'bob-ultimate-transport-belt', 'fast-inserter', 'bob-express-inserter', 'bob-medium-electric-pole-4', 'bob-ultimate-splitter'
P, Q = 'bob-basic-electronic-components', 'bob-electronic-components'
E, S, W = 4, 8, 12
VARIANTS = {
    'V1 swap lanes': dict(p_rows=[0, 1, 2], q_rows=[0, 1, 2], p_kw=dict(pickup_position=[-1, 0], drop_position=[.8, 0]), q_kw=dict(pickup_position=[1, 0], drop_position=[-.8, 0]),
                          lanes='P on the WEST lane, Q on the EAST lane (near lanes)'),
    'V2 spaced Q': dict(p_rows=[0, 1, 2], q_rows=[0, 2, 4], lanes='P east lane, Q west lane (as built)'),
    'V3 express Q': dict(p_rows=[0, 1, 2], q_rows=[0, 1], q_name=EXP, lanes='P east lane, Q west lane (as built)'),
    'V4 Q edge': dict(p_rows=[0, 1, 2], q_rows=[0, 1, 2], q_kw=dict(pickup_position=[1, 0], drop_position=[-1.3, 0]), lanes='P east lane, Q west lane, Q drop at x+0.2 of the packed belt tile'),
}
if a.set == '2':   # second experiment: the west lane takes less (V1 showed it follows the lane, not the item or side); V2 spacing came closest (27.32)
    VARIANTS = {
        'W1 Q 4 spaced 2': dict(p_rows=[0, 1, 2], q_rows=[0, 2, 4, 6], lanes='P east lane, Q west lane; 4 Q fast on every second row'),
        'W2 Q 3 spaced 3': dict(p_rows=[0, 1, 2], q_rows=[0, 3, 6], lanes='P east lane, Q west lane; 3 Q fast on every third row'),
        'W3 Q express spaced': dict(p_rows=[0, 1, 2], q_rows=[0, 2, 4], q_name=EXP, lanes='P east lane, Q west lane; 3 Q express on every second row'),
        'W4 Q 4 spaced + edge': dict(p_rows=[0, 1, 2], q_rows=[0, 2, 4, 6], q_kw=dict(pickup_position=[1, 0], drop_position=[-1.3, 0]), lanes='as W1 with the Q drop [-1.3, 0]'),
    }
if a.set == '3':   # third experiment: round 2 showed the west lane backing up FROM THE SINK (3.45-4.0 items per tile, 66-75% speed) while the east lane
    # moved freely; lane totals were always 56-59 /s, so one loader + void chest seems to drain about 58 /s, east lane first. Test the packer with 2 sinks.
    VARIANTS = {
        'S1 3+3, splitter to 2 sinks': dict(p_rows=[0, 1, 2], q_rows=[0, 1, 2], split=True, lanes='packer 5 as first built; packed belt -> splitter -> 2 belts -> 2 sinks'),
        'S2 4+4, splitter to 2 sinks': dict(p_rows=[0, 1, 2, 3], q_rows=[0, 1, 2, 3], split=True, lanes='packer 5 with the extra inserters; splitter -> 2 sinks'),
        'S3 3+3, one sink (control)': dict(p_rows=[0, 1, 2], q_rows=[0, 1, 2], lanes='packer 5 as first built, one sink as in every earlier test'),
    }
SP = 8
hmax = max(max(v['p_rows'] + v['q_rows']) + 2 + (2 if v.get('split') else 0) for v in VARIANTS.values())
ents, ports, rows = [], [], []
def add(name, x, y, **k): ents.append(dict(entity_number=len(ents) + 1, name=name, position=dict(x=x + .5, y=y + .5), **k))
for i, (vn, v) in enumerate(VARIANTS.items()):
    ox = i * SP; h = max(v['p_rows'] + v['q_rows']) + 2; oy = hmax - h - (2 if v.get('split') else 0)
    for x in (0, 2, 4):
        for y in range(h): add(BELT, ox + x, oy + y, direction=S)
    for y in v['p_rows']: add(v.get('p_name', FAST), ox + 1, oy + y, direction=W, **v.get('p_kw', {}))
    for y in v['q_rows']: add(v.get('q_name', FAST), ox + 3, oy + y, direction=E, **v.get('q_kw', {}))
    free = [(x, oy + y) for y in range(h - 1, -1, -1) for x in (1, 3) if not (x == 1 and y in v['p_rows']) and not (x == 3 and y in v['q_rows'])]
    add(POLE, ox + free[0][0], free[0][1])
    if h > 6: add(POLE, ox + free[-1][0], free[-1][1])     # tall variants: a second pole near the top (supply reaches 6.5 tiles)
    ports += [dict(dir='in', kind='belt', x=ox + .5, y=oy + .5, items=[P]), dict(dir='in', kind='belt', x=ox + 4.5, y=oy + .5, items=[Q])]
    if v.get('split'):                                   # splitter under the packed belt (tiles x 2 and 3), then one short belt and one sink per side
        ents.append(dict(entity_number=len(ents) + 1, name=SPLIT, position=dict(x=ox + 3.0, y=oy + h + .5), direction=S))
        for x in (2, 3): add(BELT, ox + x, oy + h + 1, direction=S)
        ports += [dict(dir='out', kind='belt', x=ox + 2.5, y=oy + h + 1.5, items=[P, Q]), dict(dir='out', kind='belt', x=ox + 3.5, y=oy + h + 1.5, items=[P, Q])]
    else:
        ports += [dict(dir='out', kind='belt', x=ox + 2.5, y=oy + h - .5, items=[P, Q])]
    rows.append(dict(variant=vn, x0=ox, packed_belt_x=ox + 2.5, need_P=28.174, need_Q=28.174, inserters_P=[v.get('p_name', FAST), len(v['p_rows'])],
                     inserters_Q=[v.get('q_name', FAST), len(v['q_rows'])], lanes=v['lanes']))
whole = {'blueprint': {'item': 'blueprint', 'label': 'tesi v2 packer 5 variants', 'entities': ents, 'version': 562949954076673}}
r = check(whole, protos, sizes, recipes, {})
ctx = dict(sizes=sizes, protos=protos, recipes=recipes, supply=supply, consumers=consumers, reach=reach, rates={}, validate=validate,
           validate_power=validate_power, check=check, wire_poles=wire_poles, validate_wires=validate_wires)
bp, rep = HL.build_harness(whole, ports, 'tesi v2 packer 5 variants test harness', ctx)
rep['variants'] = rows; rep['module_check'] = dict(errors=r['errors'], warnings=[w for w in r['warnings'] if 'belt to belt' not in w])
tag = '' if a.set == '1' else a.set
json.dump(bp, open(H / f'pack5_variants{tag}_harness.json', 'w')); open(H / f'pack5_variants{tag}_harness.txt', 'w').write(encode(bp))
json.dump(rep, open(H / f'pack5_variants{tag}_report.json', 'w'), indent=1)
print({k: v for k, v in rep.items() if k not in ('variants',)})
