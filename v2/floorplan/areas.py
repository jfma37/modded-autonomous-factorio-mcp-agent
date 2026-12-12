#!/usr/bin/env python3
"""Block footprints for floorplan v3 = strip area x kappa, kappa calibrated on the two generated slices.

strip area : PC session's strip construction (strips.py), the optimistic floor (no poles, no belts crossing, no cell gaps)
kappa      : real built bounding box / strip area on the blocks that really exist
             slice 1a (CAB-T): 2,385 / 1,420 = 1.68;  slice 1b (CAB-P): 1,224 / 524 = 2.34;  slice 2 (SOL): 1,984 / 1,380 = 1.44;  slice 3 (WAF): 2,574 / 2,859 = 0.90;
             slice 4 (PLA, WOOD, GLS glass only, NIT, CRB): see areas-v3-calibration.json; all slices together: see the line below the table
Built blocks use their real bounding boxes (REAL below); all others strip area x kappa. Since slices 5-8 every block is built, so kappa only shows how far the strips were off.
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
REAL = {'CAB-T': 2400, 'CAB-P': 1248, 'SOL': 1984, 'WAF': 2574,   # generated slices 1a (9 runs x 2 cells) / 1b / 2 / 3: bounding boxes, 0 validator errors
        'PLA': 800, 'WOOD': 546 + 462, 'NIT': 546, 'CRB': 468,    # slice 4 (gen/gen_slice4.py): plastic 32x25, WOOD = resin 26x21 + synthetic wood 22x21 side by side, nitride 26x21, carbon 26x18
        'GLS': 390 + 48,                                          # slice 4 glass 13x30 + slice 6 fibreglass board 12x4
        # slices 5-8 (gen/gen_slices.py, <slice>_report.json bbox_tiles): one block = its sub-blocks side by side
        'BEC': 1152, 'EC': 1848, 'IE': 2376, 'PE': 756,
        'BRD-E': 88 + 360 + 490 + 192,                            # wooden board, basic circuit board, cp electronic board, electronic circuit
        'BRD-A': 48 + 2160 + 1232 + 728,                          # phenolic board, circuit board, cp advanced board, advanced circuit
        'BRD-P': 1080 + 616 + 540,                                # superior board, cp processing board, processing unit
        'BRD-X': 648 + 392 + 216,                                 # multi-layer board, cp advanced processing board, advanced processing unit
        'FIN': 98 + 48}                                           # robot brain 4, module case
PART = {}                                                         # every block is built now (was: GLS glass only)
st = S.build(S.split_cable(ls['recipes']), reg)
agg = {}
for s in st:
    x = agg.setdefault(B_OF[s['recipe']], dict(machines=0, machine_tiles=0, strip_area=0, strips=0, by_recipe={}))
    x['machines'] += s['machines']; x['machine_tiles'] += s['machines'] * s['w'] ** 2; x['strip_area'] += s['W'] * s['L']; x['strips'] += 1
    x['by_recipe'][s['recipe']] = x['by_recipe'].get(s['recipe'], 0) + s['W'] * s['L']
# calibration pairs: (built bounding box, strip area of what was built)
CAL = {b: (REAL[b], agg[b]['strip_area']) for b in REAL}
for b, (built, recs) in PART.items(): CAL[b] = (built, sum(agg[b]['by_recipe'].get(r, 0) for r in recs))
kappa_slices = sum(v[0] for v in CAL.values()) / sum(v[1] for v in CAL.values())
kappa = a.kappa or round(kappa_slices, 2)
areas = {}
for b, x in agg.items():
    if b in REAL: x['area'] = REAL[b]; x['basis'] = 'built slice'
    elif b in PART:
        rest = x['strip_area'] - CAL[b][1]; x['area'] = PART[b][0] + round(rest * kappa); x['basis'] = f"built {', '.join(PART[b][1])} + rest strip x {kappa}"
    else: x['area'] = round(x['strip_area'] * kappa); x['basis'] = f'strip x {kappa}'
    areas[b] = x['area']
json.dump(areas, open(H / (a.out + '.json'), 'w'), indent=1)
tot_strip = sum(x['strip_area'] for x in agg.values()); tot = sum(areas.values()); mt = sum(x['machine_tiles'] for x in agg.values())
md = ['# Block footprints for floorplan v3', '',
      f'Strip area (PC construction, optimistic floor): {tot_strip:,} tiles. Built/strip factor per slice: ' + ', '.join(f'{b} {CAL[b][0] / CAL[b][1]:.2f}' for b in CAL) + f'; together {kappa_slices:.2f}; used {kappa}.',
      f'Block footprint total {tot:,} tiles = {tot / mt:.1f} per machine tile (old estimate: 7.2 per machine tile = {round(7.2 * mt):,}).', '',
      '| Block | Machines | Machine tiles | Strips | Strip area | Footprint | Basis |', '|---|---|---|---|---|---|---|']
for b, x in agg.items():
    md.append(f"| {b} | {x['machines']} | {x['machine_tiles']} | {x['strips']} | {x['strip_area']} | {x['area']} | {x['basis']} |")
open(H / (a.out + '.md'), 'w').write('\n'.join(md) + '\n')
print('\n'.join(md))

cal = dict(real={b: dict(built_bbox=CAL[b][0], strip_area=CAL[b][1], ratio=round(CAL[b][0] / CAL[b][1], 3), machines_in_model=agg[b]['machines']) for b in CAL},
           kappa_together=round(kappa_slices, 3), kappa_used=kappa, machines_calibrated=sum(agg[b]['machines'] for b in REAL) + sum(sum(1 for s_ in st if s_['recipe'] in PART[b][1] for _ in range(s_['machines'])) for b in PART), machines_total=sum(x['machines'] for x in agg.values()),
           block_total=tot, strip_total=tot_strip, per_machine_tile=round(tot / mt, 2))
json.dump(cal, open(H / (a.out + '-calibration.json'), 'w'), indent=1)
