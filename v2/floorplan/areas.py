#!/usr/bin/env python3
"""Block footprints for floorplan v3 = strip area x kappa, kappa calibrated on the two generated slices.

strip area : PC session's strip construction (strips.py), the optimistic floor (no poles, no belts crossing, no cell gaps)
kappa      : real built bounding box / strip area on the blocks that really exist
             slice 1a (CAB-T): 2,385 / 1,420 = 1.68;  slice 1b (CAB-P): 1,224 / 524 = 2.34;  slice 2 (SOL): 1,984 / 1,380 = 1.44;  slice 3 (WAF): 2,574 / 2,859 = 0.90;  all four together 1.32
Built blocks use their real bounding boxes (REAL below); all others strip area x kappa.
Writes areas-v3.json (+ areas-v3.md, areas-v3-calibration.json). Usage: areas.py [--kappa K] [--out name]
"""
import argparse, json, pathlib, sys
H = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(H))
import strips as S

ap = argparse.ArgumentParser(); ap.add_argument('--kappa', type=float, default=None); ap.add_argument('--out', default='areas-v3'); a = ap.parse_args()
reg = json.load(open(H.parent / 'data' / 'registry-v2.json')); ls = json.load(open(H.parent / 'data' / 'linesheet-v2.json'))
BLOCKS = {
    'CAB-T': ['cc-T', 'bob-tinned-copper-cable'], 'CAB-P': ['cc-P', 'bob-gilded-copper-cable'],
    'SOL': ['bob-solder', 'bob-solder-alloy'], 'WAF': ['bob-silicon-wafer', 'bob-silicon-powder'],
    'PLA': ['plastic-bar'], 'WOOD': ['bob-synthetic-wood', 'bob-resin-wood'], 'GLS': ['bob-glass', 'bob-fibreglass-board'],
    'NIT': ['bob-silicon-nitride'], 'CRB': ['carbon'], 'BEC': ['bob-basic-electronic-components'],
    'EC': ['bob-electronic-components'], 'IE': ['bob-integrated-electronics'], 'PE': ['bob-processing-electronics'],
    'BRD-E': ['bob-wooden-board', 'bob-basic-circuit-board', 'cp-electronic-circuit-board', 'electronic-circuit'],
    'BRD-A': ['bob-phenolic-board', 'bob-circuit-board', 'cp-advanced-circuit-board', 'advanced-circuit'],
    'BRD-P': ['bob-superior-circuit-board', 'cp-processing-board', 'processing-unit'],
    'BRD-X': ['bob-multi-layer-circuit-board', 'cp-advanced-processing-board', 'bob-advanced-processing-unit'],
    'FIN': ['bob-robot-brain-4', 'bob-module-case']}
B_OF = {r: b for b, rs in BLOCKS.items() for r in rs}
REAL = {'CAB-T': 2385, 'CAB-P': 1224, 'SOL': 1984, 'WAF': 2574}   # generated slices 1a / 1b / 2 / 3: bounding boxes, 0 validator errors
st = S.build(S.split_cable(ls['recipes']), reg)
agg = {}
for s in st:
    x = agg.setdefault(B_OF[s['recipe']], dict(machines=0, machine_tiles=0, strip_area=0, strips=0))
    x['machines'] += s['machines']; x['machine_tiles'] += s['machines'] * s['w'] ** 2; x['strip_area'] += s['W'] * s['L']; x['strips'] += 1
kappa_slices = sum(REAL.values()) / sum(agg[b]['strip_area'] for b in REAL)
kappa = a.kappa or round(kappa_slices, 2)
areas = {}
for b, x in agg.items():
    x['area'] = REAL[b] if b in REAL else round(x['strip_area'] * kappa)
    x['basis'] = 'built slice' if b in REAL else f'strip x {kappa}'
    areas[b] = x['area']
json.dump(areas, open(H / (a.out + '.json'), 'w'), indent=1)
tot_strip = sum(x['strip_area'] for x in agg.values()); tot = sum(areas.values()); mt = sum(x['machine_tiles'] for x in agg.values())
md = ['# Block footprints for floorplan v3', '',
      f'Strip area (PC construction, optimistic floor): {tot_strip:,} tiles. Built/strip factor per slice: ' + ', '.join(f'{b} {REAL[b] / agg[b]["strip_area"]:.2f}' for b in REAL) + f'; together {kappa_slices:.2f}; used {kappa}.',
      f'Block footprint total {tot:,} tiles = {tot / mt:.1f} per machine tile (old estimate: 7.2 per machine tile = {round(7.2 * mt):,}).', '',
      '| Block | Machines | Machine tiles | Strips | Strip area | Footprint | Basis |', '|---|---|---|---|---|---|---|']
for b, x in agg.items():
    md.append(f"| {b} | {x['machines']} | {x['machine_tiles']} | {x['strips']} | {x['strip_area']} | {x['area']} | {x['basis']} |")
open(H / (a.out + '.md'), 'w').write('\n'.join(md) + '\n')
print('\n'.join(md))

cal = dict(real={b: dict(built_bbox=REAL[b], strip_area=agg[b]['strip_area'], ratio=round(REAL[b] / agg[b]['strip_area'], 3), machines_in_model=agg[b]['machines']) for b in REAL},
           kappa_together=round(kappa_slices, 3), kappa_used=kappa, machines_calibrated=sum(agg[b]['machines'] for b in REAL), machines_total=sum(x['machines'] for x in agg.values()),
           block_total=tot, strip_total=tot_strip, per_machine_tile=round(tot / mt, 2))
json.dump(cal, open(H / (a.out + '-calibration.json'), 'w'), indent=1)
