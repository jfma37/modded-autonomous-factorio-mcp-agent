#!/usr/bin/env python3
"""Game-test harness for the 13 lane packer kinds (modules/pack_<n>.json from gen_handover.py).
Each packer sits 8 tiles from the next: ee-infinity-loader sources on its P and Q belts, a loader + void chest at the end of the packed belt,
so the inserters run flat out. Measured per packer: items/s on each lane of the packed belt (P lands on the east lane, Q on the west lane)
against the design rate in handover.json, and so the belt-to-belt rate of one fast inserter (design assumes 9.92 /s = 80% of 12.4).
Output: pack_harness.json/.txt and pack_harness_report.json (per packer: x offset, items, design rates, inserters).
Usage (from v2/handover): pack_harness.py --all-items ../../data/all-items.json --merged ../merged.json --tesi-path ../../agent [--only 5 --out pack5_harness]"""
import argparse, json, pathlib, sys
ap = argparse.ArgumentParser(); ap.add_argument('--all-items', required=True); ap.add_argument('--merged', required=True)
ap.add_argument('--tesi-path', required=True); ap.add_argument('--out', default='pack_harness')
ap.add_argument('--only', type=int, action='append', default=[], help='packer ids to include (default all)'); a = ap.parse_args()
H = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, a.tesi_path); sys.path.insert(0, str(H.parent / 'gen'))
from tesi.validate import load_sizes, validate, load_power, validate_power
from tesi.blueprint import encode
from tesi.connect import check, load_protos
from tesi.wires import load_wire_reach, wire_poles, validate_wires
import harnesslib as HL
sizes = load_sizes(a.all_items); protos, recipes = load_protos(a.merged); supply, consumers = load_power(a.all_items); reach = load_wire_reach(a.all_items)
HO = json.load(open(H / 'handover.json'))
SP = 8
ents, ports, rows = [], [], []
hmax = max(p['height'] for p in HO['packers'] if not a.only or p['id'] in a.only)
for i, p in enumerate(p for p in HO['packers'] if not a.only or p['id'] in a.only):
    m = json.load(open(H / p['file'].replace('.txt', '.json')))
    ox, oy = i * SP, hmax - p['height']                      # bottoms aligned, so every sink sits on the same row
    for e in m['blueprint']['entities']:
        e = dict(e, entity_number=len(ents) + 1, position=dict(x=e['position']['x'] + ox, y=e['position']['y'] + oy)); ents.append(e)
    ports += [dict(dir='in', kind='belt', x=ox + .5, y=oy + .5, items=[p['P']]), dict(dir='in', kind='belt', x=ox + 4.5, y=oy + .5, items=[p['Q']]),
              dict(dir='out', kind='belt', x=ox + 2.5, y=oy + p['height'] - .5, items=[p['P'], p['Q']])]
    rows.append(dict(id=p['id'], x0=ox, P=p['P'], Q=p['Q'], design_P=p['rate_P'], design_Q=p['rate_Q'], inserters_P=p['inserters_P'], inserters_Q=p['inserters_Q'],
                     packed_belt_x=ox + 2.5, lanes='P on the east lane, Q on the west lane (belt flows south)'))
whole = {'blueprint': {'item': 'blueprint', 'label': 'tesi v2 lane packers', 'entities': ents, 'version': 562949954076673}}
ctx = dict(sizes=sizes, protos=protos, recipes=recipes, supply=supply, consumers=consumers, reach=reach, rates={}, validate=validate,
           validate_power=validate_power, check=check, wire_poles=wire_poles, validate_wires=validate_wires)
bp, rep = HL.build_harness(whole, ports, 'tesi v2 lane packers test harness', ctx)
rep['packers'] = rows
json.dump(bp, open(H / (a.out + '.json'), 'w')); open(H / (a.out + '.txt'), 'w').write(encode(bp)); json.dump(rep, open(H / (a.out + '_report.json'), 'w'), indent=1)
print({k: v for k, v in rep.items() if k not in ('packers',)})
