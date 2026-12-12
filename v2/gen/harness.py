#!/usr/bin/env python3
"""Game-test harness for a finished slice blueprint (slices 1a, 1b, 2 and 4; slices 5 to 8 get theirs from gen_slices.py).
Ports are read from the blueprint (harnesslib.infer_ports). Where the recipes alone cannot tell which of two shared belts carries which item,
--hint X=item[,item2] names the items of the belt in tile column X (the generator's layout; X as in the blueprint). The assignment is then checked
by celllib.slot_check: every machine must get each ingredient from a belt that carries it (or by direct insertion), within 80% of each inserter's
measured rate. Output: <out>.json/.txt and <out>_report.json.
Usage: harness.py --slice solder_slice.json --out solder_slice_harness --all-items ../../data/all-items.json --merged ../merged.json --tesi-path ../../agent [--hint 7+16=bob-tin-plate --hint 8+16=copper-plate,bob-silver-plate]"""
import argparse, json, math, sys
ap = argparse.ArgumentParser(); ap.add_argument('--slice', required=True); ap.add_argument('--out', required=True); ap.add_argument('--all-items', required=True)
ap.add_argument('--merged', required=True); ap.add_argument('--tesi-path', required=True); ap.add_argument('--hint', action='append', default=[])
ap.add_argument('--label', default=None); a = ap.parse_args()
sys.path.insert(0, a.tesi_path)
from tesi.validate import load_sizes, validate, load_power, validate_power
from tesi.blueprint import encode
from tesi.connect import check, load_protos
from tesi.wires import load_wire_reach, wire_poles, validate_wires
import harnesslib as HL, celllib as L
sizes = load_sizes(a.all_items); protos, recipes = load_protos(a.merged); supply, consumers = load_power(a.all_items); reach = load_wire_reach(a.all_items)
bp = json.load(open(a.slice)); ents = bp['blueprint']['entities']
cps = {e['recipe']: protos[e['name']]['crafting_speed'] / recipes[e['recipe']].get('energy_required', .5) for e in ents if e.get('recipe')}
ports, notes = HL.infer_ports(bp, sizes, protos, recipes)
hints = {}
for h in a.hint:                                    # X=items or X+STEP=items (every STEP tiles from X, for repeated pair blocks)
    k, its = h.split('='); x, _, step = k.partition('+'); hints[(int(x), int(step or 0))] = its.split(',')
for p in ports:
    if p['dir'] == 'in' and p['kind'] == 'belt':
        for (x, step), its in hints.items():
            px = math.floor(p['x'])
            if px == x or (step and px >= x and (px - x) % step == 0): p['items'] = its
unresolved = [p for p in ports if p['kind'] == 'belt' and p['dir'] == 'in' and not p['items']]
slots = L.slot_check(ents, ports, protos, recipes, cps, sizes)
ctx = dict(sizes=sizes, protos=protos, recipes=recipes, supply=supply, consumers=consumers, reach=reach, rates=cps, validate=validate,
           validate_power=validate_power, check=check, wire_poles=wire_poles, validate_wires=validate_wires)
out, rep = HL.build_harness(bp, [p for p in ports if p['items']], a.label or (bp['blueprint'].get('label', 'slice') + ' test harness'), ctx)
notes = [n for n in notes if not any(f'x={math.floor(p["x"])}:' in n for p in ports if p['kind'] == 'belt' and p['items'])]
rep.update(ports=ports, infer_notes=notes, unresolved=[p['x'] for p in unresolved], slot_errors=slots)
json.dump(out, open(a.out + '.json', 'w')); open(a.out + '.txt', 'w').write(encode(out)); json.dump(rep, open(a.out + '_report.json', 'w'), indent=1)
ins = {}
for p in ports:
    if p['kind'] == 'belt': ins.setdefault((p['dir'], tuple(p['items'] or ['?'])), []).append(math.floor(p['x']))
for (d, its), xs in sorted(ins.items()): print(f"  {d:3s} {'/'.join(its):60s} {len(xs):3d} belts  x={xs[:12]}")
print(f"  fluids: {sorted({p['items'][0] for p in ports if p['kind'] == 'pipe'})} ({sum(1 for p in ports if p['kind'] == 'pipe')} feeds)")
print(f"{a.out}: {rep['entities']} entities, {rep['sources']} sources, {rep['sinks']} sinks, errors {len(rep['validate_errors'])}/{len(rep['power_errors'])}/{len(rep['connect_errors'])}, "
      f"slot check {len(slots)}, unresolved belts {len(unresolved)}, notes {len(notes) + len(rep['notes'])}")
for m in (rep['validate_errors'] + rep['power_errors'] + rep['connect_errors'] + slots + rep['notes'] + notes)[:10]: print('   ', m)
