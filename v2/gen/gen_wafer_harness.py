#!/usr/bin/env python3
"""Test harness for slice 3 (offline): wafer_slice.json + a silicon plate source at the top of every plate belt and a sink
(ultimate loader into a void chest) at the bottom of every product belt, plus poles for the sinks.
It lets the slice run on its own in the game: plates are infinite, products vanish, and the machines' finished crafts can be counted.
Sources: ee-infinity-loader (no power, no chest; both lane filters set), as in the boundary wall.
Sinks: mdrn-ultimate-loader type input + void-chest, as agent/mod/tesi-bridge add_item_sink (the loader is electric: 2 kW + 4 kJ per item).
Usage: gen_wafer_harness.py --slice wafer_slice.json --all-items ../../data/all-items.json --merged ../merged.json --tesi-path ../../agent --out wafer_slice_harness"""
import argparse, json, sys
ap = argparse.ArgumentParser(); ap.add_argument('--slice', default='wafer_slice.json'); ap.add_argument('--all-items', required=True)
ap.add_argument('--merged', required=True); ap.add_argument('--tesi-path', required=True); ap.add_argument('--out', default='wafer_slice_harness'); a = ap.parse_args()
sys.path.insert(0, a.tesi_path)
from tesi.validate import load_sizes, validate, load_power, validate_power
from tesi.blueprint import encode
from tesi.connect import check, load_protos
from tesi.wires import load_wire_reach, wire_poles, validate_wires          # copper wires in the blueprint (slice 3 game test: a script import leaves poles unwired)
reach = load_wire_reach(a.all_items)
BELT, POLE, EELOADER, LOADER, VOID, S = 'bob-ultimate-transport-belt', 'bob-medium-electric-pole-4', 'ee-infinity-loader', 'mdrn-ultimate-loader', 'void-chest', 8
bp = json.load(open(a.slice)); ents = bp['blueprint']['entities']
belts = [e for e in ents if e['name'] == BELT]
cols = {}
for e in belts: cols.setdefault(e['position']['x'], []).append(e['position']['y'])
sources, sinks = [], []
for x, ys in sorted(cols.items()):
    top, bot = min(ys), max(ys)
    if abs((x - 6.5) % 13) < 1e-9: sources.append((x, top - 1))        # shared plate belt of a pair block (x = 6.5 + 13 k)
    else: sinks.append((x, bot + 1))                                   # outer product belts
def add(name, x, y, **k):
    ents.append(dict(entity_number=len(ents) + 1, name=name, position=dict(x=x, y=y), **k))
for x, y in sources:
    add(EELOADER, x, y, direction=S, type='output', filters=[dict(index=1, name='bob-silicon-plate'), dict(index=2, name='bob-silicon-plate')])
for x, y in sinks:
    add(LOADER, x, y, direction=S, type='input'); add(VOID, x, y + 1)
ymax = max(y for _, y in sinks)
for x in sorted({xx for xx, _ in sources}): add(POLE, x, ymax + 2)
bp['blueprint']['label'] = 'tesi v2 wafer slice 3 test harness'
sizes = load_sizes(a.all_items); protos, recipes = load_protos(a.merged); supply, consumers = load_power(a.all_items)
e1 = validate(bp, sizes)
ee = {e['entity_number'] for e in ents if e['name'] == EELOADER}
e1 = [m for m in e1 if not any(m.startswith(f'loader#{n} has nothing') for n in ee)]
bp['blueprint']['wires'] = bp['blueprint'].get('wires', []) + wire_poles(bp, reach); e2 = validate_power(bp, sizes, supply, consumers, substation=POLE) + validate_wires(bp, reach); r = check(bp, protos, sizes, recipes, {})
json.dump(bp, open(a.out + '.json', 'w')); open(a.out + '.txt', 'w').write(encode(bp))
rep = dict(validate_errors=e1, power_errors=e2, connect_errors=r['errors'], connect_warnings=r['warnings'], info=r['info'], entities=len(ents),
           sources=len(sources), sinks=len(sinks), source_x=[x for x, _ in sources], sink_x=[x for x, _ in sinks])
json.dump(rep, open(a.out + '_report.json', 'w'), indent=1)
print({k: v for k, v in rep.items() if k not in ('validate_errors', 'power_errors', 'connect_errors', 'connect_warnings', 'info')})
print('errors validate/power/connect', len(e1), len(e2), len(r['errors']), 'warnings', len(r['warnings']), r['info'])
for m in (e1 + e2 + r['errors'] + r['warnings'])[:20]: print('  ', m)
