#!/usr/bin/env python3
"""Hand-overs between the v2 slices: what every intermediate item has to do between the belts that make it and the belts that use it, at 1.0/s.

1. Flow table (flows.py): every output and input belt of slices 1a to 8 with its items/s at the need rate.
2. Lane packers: a consumer belt that carries two items (one per lane) is filled by inserters from two single-item belts, never by a side-load
   (milestone 90 rule: no lane merges). P belt | inserters | packed belt | inserters | Q belt: the inserters drop on the far lane, so P fills the
   east lane and Q the west lane. Fast inserters at <= 80% of the measured 12.4 /s, express when one lane needs more than 4 fast ones.
3. Distributors: per item, N producer belts in (top) to M belts out (bottom): the item's single-item consumer belts plus one source belt per lane
   packer. Only south belts and splitters: a brick wall of splitters spreads the items over max(N, M) columns; when N > M, the right-most columns
   end in merge splitters, each followed by two more brick rows. A max-flow check over the module's belt and splitter graph proves that the
   module can carry every output's demand from the producers' rates (belts 75 /s), and a simulation of the splitters as the game runs them
   (splitsim.py: even split, no steering, back-pressure) must give every output at least 99.5% of its demand. The max-flow alone passed the resin
   distributor that held the whole-chain run of 2026-12-13 at 0.696/s. Inputs enter where the outputs' cumulative demand matches their supply.
Outputs: handover.json, handover-plan.md, modules/dist_<item>.json/.txt, modules/pack_<n>.json/.txt.
Usage (from v2/handover): gen_handover.py --all-items ../../data/all-items.json --merged ../merged.json --tesi-path ../../agent"""
import argparse, json, math, os, sys, collections
ap = argparse.ArgumentParser(); ap.add_argument('--all-items', required=True); ap.add_argument('--merged', required=True)
ap.add_argument('--tesi-path', required=True); ap.add_argument('--linesheet', default='../data/linesheet-v2.json'); a = ap.parse_args()
sys.path.insert(0, a.tesi_path); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tesi.validate import load_sizes, validate, load_power, validate_power
from tesi.blueprint import encode
from tesi.connect import check, load_protos
from tesi.wires import load_wire_reach, wire_poles, validate_wires
import flows as F
import splitsim as SIM
import distlib as DL
from distlib import inserters_for, packer, stages, maxflow, input_columns, distributor, distributor_k
SIM_TOL = 0.995                                                          # every output gets at least 99.5% of its demand at 1.0/s
BELT, SPLIT, POLE, FAST, EXP = 'bob-ultimate-transport-belt', 'bob-ultimate-splitter', 'bob-medium-electric-pole-4', 'fast-inserter', 'bob-express-inserter'
S, E, W = 8, 4, 12
# Per inserter design rates of a lane packer (belt to belt). The whole-chain rerun of 2026-12-13 (v2/measured/final2/diag2) saw packer 7's fast
# inserters top out at about 8.5 /s each in the factory (never short of items, 21% waiting for room on the packed belt), below the 10.25 /s of the
# harness test: the design rate is now 7.5 /s (88% of 8.5); express scaled the same way (0.7 x 26.1).
CAP, PER_FAST, PER_EXP = 75.0, 7.5, 0.7 * 26.1
sizes = load_sizes(a.all_items); protos, recipes = load_protos(a.merged); supply, consumers = load_power(a.all_items); reach = load_wire_reach(a.all_items)
F.SIZES = sizes
_LS = json.load(open(a.linesheet)); need = {r['recipe']: r['crafts_per_s'] for r in _LS['recipes']}
MIXED = json.load(open('../data/design.json')).get('mixed_groups', {})      # items whose balancer groups may mix consumers of any rate, with their minimum spare supply
SCALE = _LS['params'].get('scale', 1.0)   # line sheet sized for SCALE x 1.0 robot brains/s (1.05 since 2026-12-13): the splitter simulation checks the
                                          # 1.0/s demand (design demand / SCALE) against the producers' full capacity, as before; an item whose machines
                                          # fit the 1.05 demand exactly (tinned cable 864 vs 863.6) cannot be split evenly to 99.5% at 1.05
DL.ctx(sizes, protos, recipes, supply, consumers, reach, SCALE)
units = F.load(sizes, protos, recipes)
rows, util, count = F.belt_flows(units, protos, recipes, need)
cap_rows, _, _ = F.belt_flows(units, protos, recipes, {r: 1e9 for r in need})          # every machine at full speed: what a producer belt can give
capacity = {(r['slice'], r['block'], r['x'], it): v for r in cap_rows if r['dir'] == 'out' for it, v in r['rate'].items()}
os.makedirs('modules', exist_ok=True)
made = {r['dir'] for r in rows}
producers, consumers_ = collections.defaultdict(list), collections.defaultdict(list)
for r in rows:
    if r.get('fluid'): continue
    for it, v in r['rate'].items():
        (producers if r['dir'] == 'out' else consumers_)[it].append(dict(slice=r['slice'], block=r['block'], x=r['x'], rate=round(v, 2), split=r['split'], items=r['items']))
inter = sorted(i for i in producers if i in consumers_)
boundary = sorted(i for i in consumers_ if i not in producers)


def bp_of(ents, label, wires=False):
    for i, e in enumerate(ents): e['entity_number'] = i + 1
    bp = {'blueprint': {'item': 'blueprint', 'label': label, 'entities': ents, 'version': 562949954076673}}
    if wires: bp['blueprint']['wires'] = wire_poles(bp, reach)
    return bp


# ---- lane packers
packers = []
for i in range(len(rows)):
    r = rows[i]
    if r['dir'] == 'in' and r['split'] and not r.get('fluid'):
        p_, q_ = r['items']; packers.append(dict(slice=r['slice'], block=r['block'], x=r['x'], P=p_, Q=q_, rP=r['rate'].get(p_, 0), rQ=r['rate'].get(q_, 0)))


# Game tests 2026-12-12 (v2/measured/slices): every packer meets its design. Packer 5 (28.17 /s per lane on 3 fast inserters) first looked 10.8% short,
# but that was the test sink: one mdrn-ultimate-loader + void chest takes only 56-59 /s from a belt. Split to 2 sinks, 3 + 3 gave 30.73 /s on both lanes.
# A fast inserter moves 10.25 /s belt to belt; the design keeps 9.92 (80% of 12.4).


pack_types = {}
for pk in packers:
    key = (pk['P'], pk['Q'], round(pk['rP'], 1), round(pk['rQ'], 1))
    if key not in pack_types:
        n = len(pack_types) + 1
        bp, rep = packer(pk['P'], pk['Q'], pk['rP'], pk['rQ'], f'tesi v2 lane packer {n}: {pk["P"]} | {pk["Q"]}')
        json.dump(bp, open(f'modules/pack_{n}.json', 'w')); open(f'modules/pack_{n}.txt', 'w').write(encode(bp))
        pack_types[key] = dict(rep, id=n, file=f'modules/pack_{n}.txt', used_by=[])
    pack_types[key]['used_by'].append(f"slice {pk['slice']} {pk['block']} x={pk['x']}")


# lane of every packer input: copy j of a kind is plain (P left lane 0, Q right lane 1) when j is even, mirrored (P lane 1, Q lane 0) when odd, as in assembly/model.py
LANE = {}
for pt in pack_types.values():
    for j, u in enumerate(pt['used_by']):
        _, s_, b_, xs_ = u.split(' '); k_ = (s_, b_, int(xs_.split('=')[1])); LANE[(k_, pt['P'])] = 1 if j % 2 else 0; LANE[(k_, pt['Q'])] = 0 if j % 2 else 1
dists, plan = {}, {}
unknown = sorted(set(MIXED) - set(inter))
if unknown: raise SystemExit(f'design.json: mixed_groups for items without a hand-over: {unknown}')
for it in inter:
    P = producers[it]; C = consumers_[it]
    ins = [capacity[(p['slice'], p['block'], p['x'], it)] for p in P]; outs = [c['rate'] for c in C]
    entry = dict(item=it, producers=P, consumers=C, made=round(sum(ins), 2), used=round(sum(outs), 2))
    if len(P) == 1 and len(C) == 1: entry['module'] = 'direct belt'
    else:
        safe = it.replace('bob-', '').replace('-', '_')
        bp, rep = distributor(it, ins, outs, f'tesi v2 hand-over {it}: {len(P)} belts in, {len(C)} out', lanes=[LANE.get(((str(c['slice']), str(c['block']), c['x']), it)) if c['split'] else None for c in C],
                              min_spare=MIXED.get(it))
        json.dump(bp, open(f'modules/dist_{safe}.json', 'w')); open(f'modules/dist_{safe}.txt', 'w').write(encode(bp))
        rep['file'] = f'modules/dist_{safe}.txt'; dists[it] = rep; entry['module'] = rep['file']
    plan[it] = entry
bnd = {it: dict(item=it, consumers=consumers_[it], used=round(sum(c['rate'] for c in consumers_[it]), 2)) for it in boundary}
out = dict(params=dict(linesheet=a.linesheet, belt_cap=CAP, fast_per_lane_inserter=PER_FAST, express=PER_EXP), utilization={k: round(v, 4) for k, v in util.items()},
           intermediate=plan, boundary=bnd, distributors=dists, packers=list(pack_types.values()))
json.dump(out, open('handover.json', 'w'), indent=1)

# ---- report
nm = lambda s: s.replace('bob-', '')
L = ['# Hand-overs between the v2 slices', '', 'Generated by `gen_handover.py` from the slice blueprints (do not edit by hand). Rates are items/s at the need rate of 1.0 robot brain 4/s.', '',
     'What a hand-over is here: the belts that make an item and the belts that use it, the module that joins them, and the lane packers that build the '
     'belts carrying two items (one per lane). Where the modules stand and the belts to and from them is the final assembly (not designed yet).', '',
     '## Intermediate items', '', '| Item | Made /s | Producer belts (slice: count) | Used /s | Consumer belts (slice block: count) | Module |', '|---|---|---|---|---|---|']
for it, e in plan.items():
    pc = collections.Counter(f"{p['slice']}" for p in e['producers']); cc = collections.Counter(f"{c['slice']} {c['block']}{' (lane)' if c['split'] else ''}" for c in e['consumers'])
    mod = e['module'] if e['module'] == 'direct belt' else f"[{os.path.basename(e['module'])}]({e['module']})"
    L.append(f"| {nm(it)} | {e['made']:g} | {', '.join(f'{k}: {v}' for k, v in sorted(pc.items()))} | {e['used']:g} | {'; '.join(f'{k}: {v}' for k, v in sorted(cc.items()))} | {mod} |")
L += ['', 'Made = what the producer belts carry with every producing machine at full speed (the supply side of the distributor check); used = what the consumer belts take at the need rate.', '',
      '## Distributors', '', 'Supply = what the producer belts carry with every producing machine at full speed; demand = what the consumer belts take at the need rate. '
      'Brick rows = the fewest splitter rows that pass both the max-flow check and the splitter simulation (0 = the belts are joined by merges only, or just passed through). Sim = the lowest share of its demand any output gets in the simulation.', '',
      '| Item | Belts in | Belts out | Brick rows | Size (w x h) | Splitters | Supply /s | Demand /s | Max flow /s | Sim | Feasible | Errors |', '|---|---|---|---|---|---|---|---|---|---|---|---|']
for it, d in dists.items():
    L.append(f"| {nm(it)} | {d['inputs']} | {d['outputs']} | {d['brick_rows']} | {d['width']} x {d['height']} | {d['splitters']} | {d['supply']:g} | {d['demand']:g} | {'-' if d['maxflow'] is None else format(d['maxflow'], 'g')} | {d['sim']['min_ratio']:.1%} | {'yes' if d['feasible'] and d['sim_pass'] else '**no**'} | {len(d['errors'])} |")
L += ['', f"{len(dists)} distributors, {sum(d['splitters'] for d in dists.values())} splitters, {sum(d['belts'] for d in dists.values())} belt tiles, "
      f"{sum(d['width'] * d['height'] for d in dists.values())} tiles in their boxes. Max flow = the most the module can pass from the producer rates to the consumer demands with 75 /s per belt; "
      'feasible = it passes all the demand.', '',
      '## Lane packers', '', '| # | East lane (P) /s | West lane (Q) /s | Inserters P | Inserters Q | Used by | Errors |', '|---|---|---|---|---|---|---|']
for pk in pack_types.values():
    L.append(f"| [{pk['id']}]({pk['file']}) | {nm(pk['P'])} {pk['rate_P']:g} | {nm(pk['Q'])} {pk['rate_Q']:g} | {pk['inserters_P'][1]} {pk['inserters_P'][0]} | {pk['inserters_Q'][1]} {pk['inserters_Q'][0]} | {len(pk['used_by'])} belts | {len(pk['errors'])} |")
npk = sum(len(p['used_by']) for p in pack_types.values())
L += ['', f"{npk} packed belts of {len(pack_types)} kinds, {sum((p['inserters_P'][1] + p['inserters_Q'][1]) * len(p['used_by']) for p in pack_types.values())} inserters in all.", '',
      '## Boundary items (from the wall)', '', '| Item | Used /s | Consumer belts |', '|---|---|---|']
for it, b in bnd.items():
    cc = collections.Counter(f"{c['slice']} {c['block']}{' (lane)' if c['split'] else ''}" for c in b['consumers'])
    L.append(f"| {nm(it)} | {b['used']:g} | {'; '.join(f'{k}: {v}' for k, v in sorted(cc.items()))} |")
L += ['', 'Copper, tin, silver and gold reach some consumers as one lane of a packed belt; the wall delivers single-item belts, so those go through a lane packer too (listed above).', '']
open('handover-plan.md', 'w').write('\n'.join(L) + '\n')
print(f"{len(inter)} intermediate items, {len(dists)} distributors ({sum(1 for d in dists.values() if not (d['feasible'] and d['sim_pass']))} infeasible, errors {sum(len(d['errors']) for d in dists.values())}, warnings {sum(len(d['warnings']) for d in dists.values())}), "
      f"{npk} packed belts of {len(pack_types)} kinds (errors {sum(len(p['errors']) for p in pack_types.values())}), {len(boundary)} boundary items")
for it, d in dists.items():
    if d['errors'] or not d['feasible']: print('  ', it, d['maxflow'], d['demand'], d['errors'][:3])
for p in pack_types.values():
    if p['errors']: print('  pack', p['id'], p['errors'][:3])
