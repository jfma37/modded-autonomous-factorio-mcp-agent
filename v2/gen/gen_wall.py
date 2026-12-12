#!/usr/bin/env python3
"""Boundary wall generator for world v2 (offline).

Reads floorplan-v2.json (boundary list per block, wall x, block positions) and writes:
  <out>.json / <out>.txt      importable blueprint (infinity chests with filters, 1x1 ultimate loaders, belts, infinity pipes, pipes)
  <out>_ports.json            one row per port: item/fluid, side, tile row, belts or lines, destination block, rate, stub end
  <out>_sources.json          the same sources as calls for tesi.place_source (fallback if infinity_settings do not survive the import)
  <out>_report.json           validation result (collisions, connections)

Geometry (tile columns, wall centre column = 0, one port per tile row; east side shown, west side is the mirror image):
  item port : chest x=+1, loader x=+2 (direction east, type output: container behind, belt ahead), belt x=+3 .. +2+STUB
  fluid port: infinity pipe x=+1, pipes x=+2 .. +1+STUB; fluid rows are 2 tiles apart so different fluids never touch
Rows on each side: item belts sorted by destination block y, one blank row, then fluid lines sorted by destination block y.
Number of fluid lines per (fluid, block) = ceil(rate / PIPECAP). PIPECAP is a placeholder (1000/s) until the t3 calibration gives the measured value.

Usage: gen_wall.py --floorplan ../floorplan/floorplan-v2.json --all-items ../../data/all-items.json --merged ../merged.json --tesi-path ../../agent --out wall [--pipecap 1000] [--stub 8]
"""
import argparse, json, math, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--floorplan', required=True); ap.add_argument('--all-items', required=True); ap.add_argument('--merged', required=True)
ap.add_argument('--tesi-path', required=True); ap.add_argument('--out', default='wall'); ap.add_argument('--pipecap', type=float, default=1000.0)
ap.add_argument('--stub', type=int, default=8); ap.add_argument('--feed', choices=['eeloader', 'mdrn'], default='eeloader'); ap.add_argument('--chest-count', type=int, default=200); a = ap.parse_args()
sys.path.insert(0, a.tesi_path)
from tesi.validate import load_sizes, validate, load_power, validate_power
from tesi.blueprint import encode
from tesi.connect import check, load_protos
from tesi.wires import load_wire_reach, wire_poles, validate_wires          # copper wires in the blueprint (slice 3 game test: a script import leaves poles unwired)
reach = load_wire_reach(a.all_items)

CHEST, LOADER, BELT, IPIPE, PIPE = 'infinity-chest', 'mdrn-ultimate-loader', 'bob-ultimate-transport-belt', 'infinity-pipe', 'pipe'
EELOADER, POLE = 'ee-infinity-loader', 'bob-medium-electric-pole-4'
E, W = 4, 12
FP = json.load(open(a.floorplan)); wall_x = FP['wall_x']
ports = []   # dicts; one port group per (item, block): rates of all consuming recipes of the block are added before rounding up to belts
agg = {}
for b in FP['boundary']:
    k = (b['item'], b['dst'], b['type']); agg[k] = agg.get(k, 0.0) + b['rate']
for (item, dst, ty), rate in agg.items():
    blk = FP['blocks'][dst]; cx = blk['x'] + blk['w'] / 2
    side = 'east' if cx >= wall_x else 'west'
    if ty == 'fluid':
        n = max(1, math.ceil(rate / a.pipecap - 1e-9)); kind = 'fluid'
    else:
        n = max(1, math.ceil(rate / 75 - 1e-9)); kind = 'item'
    ports.append(dict(item=item, kind=kind, dst=dst, side=side, rate=rate, lines=n, dst_y=blk['y'] + blk['h'] / 2))

ents = []; nums = {}
def add(name, x, y, **k):
    ents.append(dict(entity_number=len(ents) + 1, name=name, position=dict(x=x, y=y), **k))
    return ents[-1]

rows_out = []; sources = []
for side in ('east', 'west'):
    sg = 1 if side == 'east' else -1
    d = E if side == 'east' else W
    xc = lambda t: (t + 0.5) if sg > 0 else (-t - 0.5)       # tile offset t (0 = first tile next to the centre column) -> centre x
    items = sorted([p for p in ports if p['side'] == side and p['kind'] == 'item'], key=lambda p: (p['dst_y'], p['item']))
    fluids = sorted([p for p in ports if p['side'] == side and p['kind'] == 'fluid'], key=lambda p: (p['dst_y'], p['item']))
    row = 0
    for p in items:
        for k in range(p['lines']):
            y = row + 0.5
            if a.feed == 'mdrn':      # powered loader (2 kW + 4 kJ per item) with an infinity chest behind it
                add(CHEST, xc(1), y, infinity_settings=dict(remove_unfiltered_items=False, filters=[dict(name=p['item'], count=a.chest_count, mode='exactly', index=1)]))
                add(LOADER, xc(2), y, direction=d, type='output')
            else:                     # Editor Extensions infinity loader: no chest, no power; one filter per lane (measured 74/s on a belt, both lanes full)
                add(EELOADER, xc(1), y, direction=d, type='output', filters=[dict(index=1, name=p['item']), dict(index=2, name=p['item'])])
            for t in range(3 if a.feed == 'mdrn' else 2, 3 + a.stub): add(BELT, xc(t), y, direction=d)
            rows_out.append(dict(item=p['item'], kind='item', side=side, row=row, dst=p['dst'], rate_share=round(p['rate'] / p['lines'], 1), stub_end_x=xc(2 + a.stub), y=y))
            sources.append(dict(kind='item', name=p['item'], x=xc(1), y=y, count=a.chest_count, entity=(CHEST if a.feed == 'mdrn' else EELOADER)))
            row += 1
    row += 1
    for p in fluids:
        for k in range(p['lines']):
            y = row + 0.5
            add(IPIPE, xc(1), y, infinity_settings=dict(name=p['item'], percentage=1, mode='at-least'))
            for t in range(2, 2 + a.stub): add(PIPE, xc(t), y)
            rows_out.append(dict(item=p['item'], kind='fluid', side=side, row=row, dst=p['dst'], rate_share=round(p['rate'] / p['lines'], 1), stub_end_x=xc(1 + a.stub), y=y))
            sources.append(dict(kind='fluid', name=p['item'], x=xc(1), y=y, count=None))
            row += 2

if a.feed == 'mdrn':
    ymax = max(e['position']['y'] for e in ents)
    py = 6.5
    while True:
        add(POLE, 0.5, min(py, ymax)); 
        if py >= ymax: break
        py += 12
bp = {'blueprint': {'item': 'blueprint', 'label': 'tesi v2 boundary wall', 'entities': ents, 'version': 562949954076673,
                    'description': 'Boundary wall v2: infinity chests + ultimate loaders (items), infinity pipes (fluids). Generated by gen_wall.py from floorplan-v2.json.'}}
sizes = load_sizes(a.all_items); protos, recipes = load_protos(a.merged)
e1 = validate(bp, sizes)
ee_nums = {e['entity_number'] for e in ents if e['name'] == EELOADER}
e1 = [m for m in e1 if not any(m.startswith(f'loader#{n} has nothing') for n in ee_nums)]     # the EE loader has its container built in (container_distance 0)
if a.feed == 'mdrn':
    supply, consumers = load_power(a.all_items); bp['blueprint']['wires'] = bp['blueprint'].get('wires', []) + wire_poles(bp, reach); e1 += validate_power(bp, sizes, supply, consumers, substation=POLE) + validate_wires(bp, reach)
r = check(bp, protos, sizes, recipes, {})
xs = [x for e in ents for x in (e['position']['x'] - sizes[e['name']][0] / 2, e['position']['x'] + sizes[e['name']][0] / 2)]
ys = [y for e in ents for y in (e['position']['y'] - sizes[e['name']][1] / 2, e['position']['y'] + sizes[e['name']][1] / 2)]
cnt = {}
for e in ents: cnt[e['name']] = cnt.get(e['name'], 0) + 1
rep = dict(validate_errors=e1, connect_errors=r['errors'], connect_warnings=r['warnings'], info=r['info'], entities=len(ents), counts=cnt,
           bbox=[min(xs), min(ys), max(xs), max(ys)], width=max(xs) - min(xs), height=max(ys) - min(ys),
           item_belts=sum(1 for p in rows_out if p['kind'] == 'item'), fluid_lines=sum(1 for p in rows_out if p['kind'] == 'fluid'),
           feed=a.feed, rows={s: sum(1 for p in rows_out if p['side'] == s and p['kind'] == 'item') for s in ('east', 'west')}, pipecap=a.pipecap)
json.dump(bp, open(a.out + '.json', 'w')); open(a.out + '.txt', 'w').write(encode(bp))
json.dump(rows_out, open(a.out + '_ports.json', 'w'), indent=1); json.dump(sources, open(a.out + '_sources.json', 'w'), indent=1)
json.dump(rep, open(a.out + '_report.json', 'w'), indent=1)
print({k: v for k, v in rep.items() if k not in ('validate_errors', 'connect_errors', 'connect_warnings', 'info')})
print('errors validate/connect', len(e1), len(r['errors']), 'warnings', len(r['warnings']), r['info'])
for m in (e1 + r['errors'] + r['warnings'])[:10]: print('  ', m)
