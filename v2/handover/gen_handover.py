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
SCALE = _LS['params'].get('scale', 1.0)   # line sheet sized for SCALE x 1.0 robot brains/s (1.05 since 2026-12-13): the splitter simulation checks the
                                          # 1.0/s demand (design demand / SCALE) against the producers' full capacity, as before; an item whose machines
                                          # fit the 1.05 demand exactly (tinned cable 864 vs 863.6) cannot be split evenly to 99.5% at 1.05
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


def inserters_for(rate):
    n = max(1, math.ceil(rate / PER_FAST - 1e-9))
    return (FAST, n) if n <= 4 else (EXP, max(1, math.ceil(rate / PER_EXP - 1e-9)))


def packer(P, Q, rP, rQ, label):
    (kp, nP), (kq, nQ) = inserters_for(rP), inserters_for(rQ); H = max(nP, nQ) + 1; ents = []
    t = lambda name, x, y, **k: ents.append(dict(entity_number=0, name=name, position=dict(x=x + .5, y=y + .5), **k))
    for x in (0, 2, 4):
        for y in range(H): t(BELT, x, y, direction=S)
    for y in range(nP): t(kp, 1, y, direction=W)          # picks P from the west belt, drops on the far (east) lane of the packed belt
    for y in range(nQ): t(kq, 3, y, direction=E)          # picks Q from the east belt, drops on the far (west) lane
    t(POLE, 1 if nP < H else 3, H - 1)
    bp = bp_of(ents, label, wires=True)
    e1 = validate(bp, sizes); e2 = validate_power(bp, sizes, supply, consumers, substation=POLE); r = check(bp, protos, sizes, recipes, {})
    lane = dict(P=round(rP / nP, 2), Q=round(rQ / nQ, 2))
    errs = e1 + e2 + r['errors'] + [f'{k} inserter carries {v}/s' for k, v in lane.items() if v > (PER_EXP if (kp if k == 'P' else kq) == EXP else PER_FAST) + 1e-6]
    return bp, dict(P=P, Q=Q, rate_P=rP, rate_Q=rQ, inserters_P=[kp, nP], inserters_Q=[kq, nQ], height=H, entities=len(ents), errors=errs, warnings=r['warnings'])


pack_types = {}
for pk in packers:
    key = (pk['P'], pk['Q'], round(pk['rP'], 1), round(pk['rQ'], 1))
    if key not in pack_types:
        n = len(pack_types) + 1
        bp, rep = packer(pk['P'], pk['Q'], pk['rP'], pk['rQ'], f'tesi v2 lane packer {n}: {pk["P"]} | {pk["Q"]}')
        json.dump(bp, open(f'modules/pack_{n}.json', 'w')); open(f'modules/pack_{n}.txt', 'w').write(encode(bp))
        pack_types[key] = dict(rep, id=n, file=f'modules/pack_{n}.txt', used_by=[])
    pack_types[key]['used_by'].append(f"slice {pk['slice']} {pk['block']} x={pk['x']}")


# ---- distributors
def stages(N, M, k):
    Wd = max(N, M); out, active = [], Wd
    for s in range(k): out.append(('brick', [c for c in range(s % 2, active - 1, 2)], active))
    while active > M:
        out.append(('merge', [active - 2], active)); active -= 1
        for s in range(2): out.append(('brick', [c for c in range(s % 2, active - 1, 2)], active))
    return out, Wd


def maxflow(cap, s, t):
    flow = 0; adj = collections.defaultdict(dict)
    for (u, v), c in cap.items(): adj[u][v] = adj[u].get(v, 0) + c; adj[v].setdefault(u, 0)
    while True:
        par = {s: None}; q = collections.deque([s])
        while q and t not in par:
            u = q.popleft()
            for v, c in adj[u].items():
                if c > 1e-9 and v not in par: par[v] = u; q.append(v)
        if t not in par: return flow
        f, v = float('inf'), t
        while par[v] is not None: f = min(f, adj[par[v]][v]); v = par[v]
        v = t
        while par[v] is not None: adj[par[v]][v] -= f; adj[v][par[v]] += f; v = par[v]
        flow += f


def input_columns(ins, outs, Wd):
    """Each input belt enters above the column where the outputs' cumulative demand reaches the middle of that input's share of the supply,
    so that, left to right, supply and demand stay matched and the splitters need to carry items only a short way sideways."""
    M = len(outs); D = sum(outs); S_ = sum(ins); cols = []; acc = 0.0; cum = [0.0]
    for v in outs: cum.append(cum[-1] + v)
    for v in ins:
        target = (acc + v / 2) / S_ * D; acc += v
        j = next((i for i in range(M) if cum[i + 1] >= target - 1e-9), M - 1)          # output column holding that demand point
        frac = (target - cum[j]) / outs[j] if outs[j] else 0.5
        cols.append(min(Wd - 1, max(0, int(round(j + frac - 0.5)))))
    for i in range(1, len(cols)):                                                     # distinct, increasing
        cols[i] = max(cols[i], cols[i - 1] + 1)
    for i in range(len(cols) - 1, -1, -1):
        cols[i] = min(cols[i], Wd - 1 - (len(cols) - 1 - i))
        if i < len(cols) - 1: cols[i] = min(cols[i], cols[i + 1] - 1)
    return cols


def distributor(item, ins, outs, label):
    """The smallest number of brick rows (0, 1, 2, ...) for which both the max-flow check and the splitter simulation pass.
    The max-flow alone is not enough (whole-chain run 2026-12-13: the resin distributor passed it and fed the phenolic board at 70%):
    splitters split evenly and cannot steer items, which splitsim.py models."""
    Wd = max(len(ins), len(outs)); cols = input_columns(ins, outs, Wd)
    for k in range(0, 4 * Wd + 1):
        bp, rep = distributor_k(item, ins, outs, label, k, cols)
        if not rep['feasible']: continue
        T = max(240.0, 6 * rep['width'] * rep['height'] * 8 / max(1e-9, sum(outs)))     # long enough to fill every tile several times
        outs_t = [v / SCALE for v in outs]
        res = SIM.simulate(bp['blueprint']['entities'], {c: v for c, v in zip(cols, ins)}, {c: v for c, v in zip(rep['output_columns'], outs_t)}, T=T)
        ratio = min(res[c] / v for c, v in zip(rep['output_columns'], outs_t) if v > 0)
        rep['sim'] = dict(T=T, demand_scale=round(1 / SCALE, 4), min_ratio=round(ratio, 4), delivered=[round(res[c], 2) for c in rep['output_columns']])
        if ratio >= SIM_TOL: break
    rep['brick_rows'] = k; rep['sim_pass'] = rep['sim']['min_ratio'] >= SIM_TOL
    return bp, rep


def distributor_k(item, ins, outs, label, k, col_in=None):
    N, M = len(ins), len(outs); st, Wd = stages(N, M, k); ents = []; cap = {}
    col_in = col_in or [math.floor(i * Wd / N) for i in range(N)]       # inputs spread over the width
    t = lambda name, x, y, **k: ents.append(dict(entity_number=0, name=name, position=dict(x=x, y=y), **k))
    node = lambda c, r: ('b', c, r)                                      # belt tile at column c, row r
    for c in range(Wd): t(BELT, c + .5, .5, direction=S)                 # row 0: plain belts (inputs enter at the columns col_in, the others start empty)
    r = 1
    for kind, cols, active in st:
        covered = set()
        for c in cols:
            t(SPLIT, c + 1.0, r + .5, direction=S); covered |= {c, c + 1}
            ok = [c, c + 1] if kind == 'brick' else [c]                   # merge: column c+1 ends here
            for src in (c, c + 1):
                for dst in ok: cap[(node(src, r - 1), ('s', c, r))] = CAP
            for dst in ok: cap[(('s', c, r), node(dst, r))] = CAP
        for c in range(active if kind == 'brick' else active - 1):
            if c not in covered: t(BELT, c + .5, r + .5, direction=S); cap[(node(c, r - 1), node(c, r))] = CAP
        r += 1
    last = r
    for c in range(M): t(BELT, c + .5, last + .5, direction=S); cap[(node(c, last - 1), node(c, last))] = CAP
    for i, v in enumerate(ins): cap[('src', node(col_in[i], -1))] = v; cap[(node(col_in[i], -1), node(col_in[i], 0))] = CAP
    for i, v in enumerate(outs): cap[(node(i, last), 'snk')] = v
    # row 0 belts of inputs are fed from 'src' through node(i,-1); belts 0..Wd-1 at row 0 connect down only via the stage edges
    mf = maxflow(cap, 'src', 'snk')
    bp = bp_of(ents, label)
    e1 = validate(bp, sizes); r_ = check(bp, protos, sizes, recipes, {})
    return bp, dict(item=item, inputs=N, outputs=M, input_columns=col_in, output_columns=list(range(M)), width=Wd, height=last + 1, splitters=sum(1 for e in ents if e['name'] == SPLIT), belts=sum(1 for e in ents if e['name'] == BELT),
                    supply=round(sum(ins), 2), demand=round(sum(outs), 2), maxflow=round(mf, 2), feasible=mf + 0.01 >= sum(outs),
                    errors=e1 + r_['errors'], warnings=r_['warnings'])


dists, plan = {}, {}
for it in inter:
    P = producers[it]; C = consumers_[it]
    ins = [capacity[(p['slice'], p['block'], p['x'], it)] for p in P]; outs = [c['rate'] for c in C]
    entry = dict(item=it, producers=P, consumers=C, made=round(sum(ins), 2), used=round(sum(outs), 2))
    if len(P) == 1 and len(C) == 1: entry['module'] = 'direct belt'
    else:
        safe = it.replace('bob-', '').replace('-', '_')
        bp, rep = distributor(it, ins, outs, f'tesi v2 hand-over {it}: {len(P)} belts in, {len(C)} out')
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
    L.append(f"| {nm(it)} | {d['inputs']} | {d['outputs']} | {d['brick_rows']} | {d['width']} x {d['height']} | {d['splitters']} | {d['supply']:g} | {d['demand']:g} | {d['maxflow']:g} | {d['sim']['min_ratio']:.1%} | {'yes' if d['feasible'] and d['sim_pass'] else '**no**'} | {len(d['errors'])} |")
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
