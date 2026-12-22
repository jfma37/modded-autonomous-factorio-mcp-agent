"""Hand-over modules as functions (moved out of gen_handover.py on 2026-12-13 so that stage 2 can build its own): lane packers and
distributors with the max-flow check and the splitter simulation. ctx(...) sets the prototypes and the line sheet scale once."""
import collections, functools, itertools, math
import numpy as np
from tesi.validate import validate, validate_power
from tesi.connect import check
from tesi.wires import wire_poles
import splitsim as SIM
SIM_TOL = 0.995
BELT, SPLIT, POLE, FAST, EXP = 'bob-ultimate-transport-belt', 'bob-ultimate-splitter', 'bob-medium-electric-pole-4', 'fast-inserter', 'bob-express-inserter'
S, E, W = 8, 4, 12
CAP, PER_FAST, PER_EXP = 75.0, 7.5, 0.7 * 26.1
C = {}


def ctx(sizes, protos, recipes, supply, consumers, reach, scale):
    C.update(sizes=sizes, protos=protos, recipes=recipes, supply=supply, consumers=consumers, reach=reach, scale=scale)


def bp_of(ents, label, wires=False):
    for i, e in enumerate(ents): e['entity_number'] = i + 1
    bp = {'blueprint': {'item': 'blueprint', 'label': label, 'entities': ents, 'version': 562949954076673}}
    if wires: bp['blueprint']['wires'] = wire_poles(bp, C['reach'])
    return bp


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
    e1 = validate(bp, C['sizes']); e2 = validate_power(bp, C['sizes'], C['supply'], C['consumers'], substation=POLE); r = check(bp, C['protos'], C['sizes'], C['recipes'], {})
    lane = dict(P=round(rP / nP, 2), Q=round(rQ / nQ, 2))
    errs = e1 + e2 + r['errors'] + [f'{k} inserter carries {v}/s' for k, v in lane.items() if v > (PER_EXP if (kp if k == 'P' else kq) == EXP else PER_FAST) + 1e-6]
    return bp, dict(P=P, Q=Q, rate_P=rP, rate_Q=rQ, inserters_P=[kp, nP], inserters_Q=[kq, nQ], height=H, entities=len(ents), errors=errs, warnings=r['warnings'])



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


def distributor_bricks(item, ins, outs, label):
    """The smallest number of brick rows (0, 1, 2, ...) for which both the max-flow check and the splitter simulation pass.
    The max-flow alone is not enough (whole-chain run 2026-12-13: the resin distributor passed it and fed the phenolic board at 70%):
    splitters split evenly and cannot steer items, which splitsim.py models."""
    Wd = max(len(ins), len(outs)); cols = input_columns(ins, outs, Wd); tried = None
    for k in range(0, 4 * Wd + 1):
        bp, rep = distributor_k(item, ins, outs, label, k, cols)
        if not rep['feasible']: continue
        T = max(240.0, 6 * rep['width'] * rep['height'] * 8 / max(1e-9, sum(outs)))     # long enough to fill every tile several times
        outs_t = [v / C['scale'] for v in outs]
        res = SIM.simulate(bp['blueprint']['entities'], {c: v for c, v in zip(cols, ins)}, {c: v for c, v in zip(rep['output_columns'], outs_t)}, T=T)
        ratio = min(res[c] / v for c, v in zip(rep['output_columns'], outs_t) if v > 0)
        rep['sim'] = dict(T=T, demand_scale=round(1 / C['scale'], 4), min_ratio=round(ratio, 4), delivered=[round(res[c], 2) for c in rep['output_columns']])
        tried = (bp, rep, k)
        if ratio >= SIM_TOL: break
    if tried: bp, rep, k = tried
    else:            # no size passes the max-flow check (the supply is short): report it as failed, do not simulate
        rep['sim'] = dict(T=0, demand_scale=round(1 / C['scale'], 4), min_ratio=0.0, delivered=[])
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
    e1 = validate(bp, C['sizes']); r_ = check(bp, C['protos'], C['sizes'], C['recipes'], {})
    return bp, dict(item=item, inputs=N, outputs=M, input_columns=col_in, output_columns=list(range(M)), width=Wd, height=last + 1, splitters=sum(1 for e in ents if e['name'] == SPLIT), belts=sum(1 for e in ents if e['name'] == BELT),
                    supply=round(sum(ins), 2), demand=round(sum(outs), 2), maxflow=round(mf, 2), feasible=mf + 0.01 >= sum(outs),
                    errors=e1 + r_['errors'], warnings=r_['warnings'])




# ---- balancer-based distributors (2026-12-17): proven balancer designs from the Belt Balancer Compendium, belts/splitters/undergrounds in the ultimate tier
import os, json as _json
import balsim as BSIM
_BAL = None
def balancers():
    global _BAL
    if _BAL is None: _BAL = _json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'balancers', 'balancers.json')))
    return _BAL


def best_design(n, m, banned=()):
    """Smallest balancer (tiles) with at least n inputs and m outputs; an unused port costs 6 tiles so the exact size wins when it exists."""
    best = None
    for d in balancers():
        if d['n'] < n or d['m'] < m or (d['label'], n, m) in banned: continue
        c = d['W'] * d['H'] + 6 * (d['n'] - n + d['m'] - m)
        if best is None or c < best[0]: best = (c, d)
    return best


def plan_groups(ins, outs, scale, margin=1.0005, hom=1.03, banned=()):
    """Cut the (sorted) inputs and outputs into contiguous groups, each served by one balancer. A group's producers must supply its consumers (demand at
    1.0/s = demand / scale, times `margin`) and its consumers must want nearly the same (largest / smallest <= `hom`): a balancer shares its input
    evenly over its outputs, so outputs wanting very different amounts are only served when there is slack. Dynamic programme over (inputs used,
    outputs used); minimises balancer tiles."""
    N, M = len(ins), len(outs); pi = [0.0]; po = [0.0]
    for v in ins: pi.append(pi[-1] + v)
    for v in outs: po.append(po[-1] + v / scale)
    dp = {(0, 0): (0.0, None)}
    for i in range(N + 1):
        for j in range(M + 1):
            if (i, j) not in dp: continue
            c0 = dp[(i, j)][0]
            for j2 in range(j + 1, M + 1):
                if max(outs[j:j2]) > hom * min(outs[j:j2]): break
                for i2 in range(i + 1, N + 1):
                    if pi[i2] - pi[i] < (po[j2] - po[j]) * margin: continue
                    bd = best_design(i2 - i, j2 - j, banned)
                    if bd is None: continue
                    c = c0 + bd[0]
                    if (i2, j2) not in dp or c < dp[(i2, j2)][0]: dp[(i2, j2)] = (c, (i, j, bd[1]))
    if (N, M) not in dp: return None
    groups, k = [], (N, M)
    while k != (0, 0):
        c, (i, j, d) = dp[k]; groups.append((i, k[0], j, k[1], d)); k = (i, j)
    return groups[::-1]


def plan_mixed(ins, outs, scale, min_spare, lanes=None, max_out=12):
    """Groups of any mix of consumers, for a distributor whose sorted plan (plan_groups) leaves some groups with almost no spare supply while others
    have more than they can use. Every group must get at least (1 + min_spare) x the need of its consumers from its producers, each belt lane (half
    the supply) must cover what that lane is asked for, and the group's balancer must pass (1 + min_spare) x the need on to every consumer in the
    simulation (balancer_passes). Of all such plans: the fewest balancer tiles, then the largest smallest spare. lanes: as in distributor().
    Consumers of one rate and lane are interchangeable, and so are producers of one rate, so the search runs over how many of each kind are left.
    Returns [(producer indices, consumer indices, design)] or None."""
    lanes = lanes or [None] * len(outs)
    ki = [round(v, 2) for v in ins]; ko = [(round(v / scale, 2), 2 if l is None else l) for v, l in zip(outs, lanes)]
    kin, kout = sorted(set(ki), reverse=True), sorted(set(ko), reverse=True); nin, nout = tuple(map(ki.count, kin)), tuple(map(ko.count, kout))
    supply = lambda c: sum(k * n for k, n in zip(kin, c))
    need = lambda c: sum(k * n for (k, _), n in zip(kout, c))
    lane_need = lambda c, lane: sum(n * (k if l == lane else k / 2 if l == 2 else 0) for (k, l), n in zip(kout, c))
    mixes = lambda c: itertools.product(*(range(n + 1) for n in c))
    expand = lambda c: [i for i, n in enumerate(c) for _ in range(n)]
    slack = supply(nin) - (1 + min_spare) * need(nout)                     # supply all groups together may leave unused
    prod_mixes = sorted((supply(gi), gi) for gi in mixes(nin) if any(gi)); options = collections.defaultdict(list)
    for go in mixes(nout):                                                 # every group that could be part of a plan, by its largest kind of consumer
        if not 0 < sum(go) <= max_out: continue
        want = (1 + min_spare) * need(go); lane = max(lane_need(go, 0), lane_need(go, 1))
        for sup, gi in prod_mixes:
            if want - 1e-9 <= sup <= want + slack + 1e-9 and lane <= sup / 2 + 1e-9: options[expand(go)[0]].append((gi, go, sup / need(go) - 1))
    table = {k: (np.array([gi for gi, _, _ in v]), np.array([go for _, go, _ in v])) for k, v in options.items()}
    kin_, kout_ = np.array(kin), np.array([k for k, _ in kout]) * (1 + min_spare)
    banned = collections.defaultdict(set); passed = set()
    while True:
        memo = {}; design = functools.cache(lambda gi, go: best_design(sum(gi), sum(go), banned[(gi, go)]))
        def best(ri, ro):
            """Cheapest (tiles, -smallest spare, groups) that serves the consumers ro with the producers ri."""
            if not any(ro): return (0, -1e9, ())
            if (ri, ro) not in memo:
                b = None; lead = expand(ro)[0]; fits = []
                if lead in table:                                              # groups that fit in what is left and leave enough supply for the rest
                    li, lo = np.array(ri) - table[lead][0], np.array(ro) - table[lead][1]
                    fits = np.flatnonzero((li >= 0).all(1) & (lo >= 0).all(1) & (li @ kin_ >= lo @ kout_ - 1e-9))
                for q in fits:
                    gi, go, spare = options[lead][q]; d = design(gi, go)
                    if d is None or b is not None and d[0] > b[0]: continue
                    t = best(tuple(li[q].tolist()), tuple(lo[q].tolist()))
                    if t and (b is None or (d[0] + t[0], max(-spare, t[1])) < b[:2]): b = (d[0] + t[0], max(-spare, t[1]), ((gi, go, d[1]),) + t[2])
                memo[(ri, ro)] = b
            return memo[(ri, ro)]
        plan = best(nin, nout)
        if plan is None: return None
        for gi, go, d in plan[2]:
            if (gi, go, d['label']) in passed: continue
            if balancer_passes(d, [kin[i] for i in expand(gi)], [kout[i][0] for i in expand(go)], 1 + min_spare): passed.add((gi, go, d['label']))
            else: banned[(gi, go)].add((d['label'], sum(gi), sum(go)))
        if all((gi, go, d['label']) in passed for gi, go, d in plan[2]): break
    # groups in the order of their consumers, which stand in the caller's order in the factory: fewer belts cross on the way to them
    middle = lambda k: sum(j for j, v in enumerate(ko) if v == k) / ko.count(k)
    plan = sorted(plan[2], key=lambda g: sum(middle(kout[i]) for i in expand(g[1])) / sum(g[1]))
    left_i, left_o = {k: [i for i, v in enumerate(ki) if v == k] for k in kin}, {k: [j for j, v in enumerate(ko) if v == k] for k in kout}
    return [([left_i[kin[i]].pop(0) for i in expand(gi)], [left_o[kout[i]].pop(0) for i in expand(go)], d) for gi, go, d in plan]


def balancer_passes(d, ins, outs, factor):
    """One balancer alone, first ports used: does it pass on `factor` x every consumer's need from the producers' rates?"""
    res = BSIM.simulate(d['ents'], {(c, 0): v for c, v in zip(d['in_cols'], ins)}, {(c, d['H'] - 1): v * factor for c, v in zip(d['out_cols'], outs)}, T=40.0, measure=15.0)
    return min(res[(c, d['H'] - 1)] / (v * factor) for c, v in zip(d['out_cols'], outs)) >= SIM_TOL


def distributor_mixed(item, ins, outs, label, min_spare, lanes=None):
    """Distributor from plan_mixed, or None when no plan passes the simulation, the lane simulation and the blueprint checks."""
    plan = plan_mixed(ins, outs, C['scale'], min_spare, lanes)
    if plan is None: return None
    oi, oo, groups = [], [], []
    for gi, go, d in plan:
        groups.append((len(oi), len(oi) + len(gi), len(oo), len(oo) + len(go), d)); oi += gi; oo += go
    r = build_balanced(item, ins, outs, label, groups, oi, oo)
    if r is None: return None
    bp, rep = r; rep['group_margin'] = round(min(sum(ins[i] for i in gi) / (sum(outs[j] for j in go) / C['scale']) for gi, go, _ in plan) - 1, 4)
    rep['order'] = 'mixed groups'; rep['min_spare'] = min_spare
    if lanes is not None and any(l is not None for l in lanes):
        rep['lane_sim'] = lane_sim(bp['blueprint']['entities'], rep, ins, outs, lanes)
        if rep['lane_sim']['min_ratio'] < LANE_TOL: return None
    return r


def distributor(item, ins, outs, label, lanes=None, min_spare=None):
    """lanes: per consumer None (takes both lanes) or 0/1 (a lane packer that empties only that lane): the result is also simulated per lane and
    the splitter rows used when the balancer fails it (a balancer is lane-blind and may move items between lanes).
    min_spare: search mixed groups with at least this spare supply each (plan_mixed); None keeps the sorted plan. No quiet fall-back: an item
    for which the search is asked and finds nothing stops the build."""
    if min_spare is not None:
        r = distributor_mixed(item, ins, outs, label, min_spare, lanes)
        if r is None: raise SystemExit(f'{item}: no mixed grouping gives every group {min_spare:.1%} spare supply; lower it in design.json (mixed_groups)')
        return r
    if item in BRICK_ITEMS: return distributor_bricks(item, ins, outs, label)
    r = _distributor(item, ins, outs, label, lanes)
    if lanes is None or all(l is None for l in lanes): return r
    bp, rep = r; rep['lane_sim'] = lane_sim(bp['blueprint']['entities'], rep, ins, outs, lanes)
    if rep['lane_sim']['min_ratio'] < LANE_TOL and rep.get('groups'):
        print(f'  {item}: balancer fails the lane simulation ({rep["lane_sim"]["min_ratio"]}), using splitter rows')
        bp2, rep2 = distributor_bricks(item, ins, outs, label); rep2['lane_sim'] = lane_sim(bp2['blueprint']['entities'], rep2, ins, outs, lanes)
        if rep2['lane_sim']['min_ratio'] > rep['lane_sim']['min_ratio']: return bp2, rep2
    return bp, rep


LANE_TOL = 0.99
SPREAD = os.environ.get('SPREAD', '0') != '0'           # spread the supply slack over all balancer groups (see _distributor)
MIN_GROUP_MARGIN = float(os.environ.get('MIN_GROUP_MARGIN', '0.02'))
# Factory run with balancers (2026-12-17, v2/measured/balancers): the solder balancers passed every offline check (lane simulation 0.998) but the game gave 294.9 of
# 309 /s (0.9765 brains/s overall); splitter rows passed run 5 (1.000). Items listed here keep splitter rows until the balancer shortfall is understood.
BRICK_ITEMS = set(os.environ.get('BRICK_ITEMS', 'bob-solder').split(','))
def lane_sim(ents, rep, ins, outs, lanes):
    """Simulation per belt lane (each lane half the belt): producers fill both lanes evenly, a lane packer takes what it needs from one lane (what its lane leaves short is asked of the other)."""
    scale = C['scale']; H = rep['height']; need, dem = {}, {0: {}, 1: {}}
    inr = {c: v / 2 for c, v in zip(rep['input_columns'], ins)}; bal = bool(rep.get('groups'))
    for c, v, lo in zip(rep['output_columns'], outs, lanes):
        v = v / scale; need[c] = v
        for ln in (0, 1): dem[ln][c] = v / 2 if lo is None else (v if lo == ln else 0.0)
    def run(ln):
        if bal:
            old = BSIM.CAP_ITEMS, BSIM.RATE; BSIM.CAP_ITEMS, BSIM.RATE = old[0] / 2, old[1] / 2
            try:
                r = BSIM.simulate(ents, {(c, 0): v for c, v in inr.items()}, {(c, H - 1): max(v, 1e-6) for c, v in dem[ln].items()}, T=60.0, measure=20.0)
                return {c: r[(c, H - 1)] for c in dem[ln]}
            finally: BSIM.CAP_ITEMS, BSIM.RATE = old
        old = SIM.CAP_ITEMS, SIM.RATE; SIM.CAP_ITEMS, SIM.RATE = old[0] / 2, old[1] / 2
        try: return SIM.simulate(ents, inr, {c: max(v, 1e-6) for c, v in dem[ln].items()}, T=600.0)
        finally: SIM.CAP_ITEMS, SIM.RATE = old
    res = {0: run(0), 1: run(1)}
    for _ in range(3):
        moved = False
        for c, lo in zip(rep['output_columns'], lanes):
            if lo is None: continue
            short = dem[lo][c] - res[lo][c]
            if short > 0.01 * need[c]: dem[lo][c] -= short; dem[1 - lo][c] += short; moved = True
        if not moved: break
        res = {0: run(0), 1: run(1)}
    got = collections.Counter()
    for ln in (0, 1):
        for c, v in res[ln].items(): got[c] += v
    return dict(min_ratio=round(min(got[c] / v for c, v in need.items() if v > 0), 4), delivered=[round(got[c], 2) for c in rep['output_columns']])


def _distributor(item, ins, outs, label, lanes=None):
    """Balancer-based distributor: groups of compendium balancers side by side (north-flowing designs turned to flow south); inputs enter at the top row,
    outputs leave at the bottom row. Producers and consumers are sorted by rate so that each balancer serves similar consumers; the ports are returned
    in the caller's order. Tries tighter supply margins and looser grouping until the simulation passes; falls back to splitter rows."""
    scale = C['scale']; oi = sorted(range(len(ins)), key=lambda k: -ins[k]); oo_sorted = sorted(range(len(outs)), key=lambda k: -outs[k])
    # Consumer order: sorted (similar consumers share a balancer) or mixed (largest, smallest, 2nd largest, 2nd smallest ...: every balancer gets one big and one
    # small consumer, so the supply slack is spread over all groups instead of piling up in one). A balancer cannot move items between groups, so a group with
    # 0.2% margin starves under inserter jitter while its neighbour has 16% (game, 2026-12-18: bob-circuit-board pack3@28/@42).
    oo_mixed = []; a, b = 0, len(oo_sorted) - 1
    while a <= b:
        oo_mixed.append(oo_sorted[a]); a += 1
        if a <= b: oo_mixed.append(oo_sorted[b]); b -= 1
    tiers = [(1.0005, 1.03, 'sorted'), (1.01, 1.03, 'sorted'), (1.0005, 1.1, 'sorted'), (1.01, 1.1, 'sorted'), (1.0005, 1e9, 'sorted')]
    legacy_n = len(tiers)         # the old tiers are tried first; the spread tiers (mixed pairing, larger margin) only when the old plan leaves a group thinner than MIN_GROUP_MARGIN
    tiers += [(m, h_, o) for m in (1.03, 1.02, 1.01) for h_, o in ((1.03, 'sorted'), (1e9, 'mixed'))] if SPREAD else []
    best = None
    n_ = 0
    while n_ < len(tiers):
        margin, hom, order = tiers[n_]; n_ += 1
        oo = oo_sorted if order == 'sorted' else oo_mixed
        si, so = [ins[k] for k in oi], [outs[k] for k in oo]
        banned = set()
        for _ in range(60):
            groups = plan_groups(si, so, scale, margin, hom, banned)
            if groups is None: break
            bad = [(d['label'], i2 - i, j2 - j) for (i, i2, j, j2, d) in groups if not group_ok(d, si[i:i2], [v / scale for v in so[j:j2]])]
            if bad: banned |= set(bad); continue                       # a design that cannot carry these rates with that many ports used: ask for another one
            r = build_balanced(item, ins, outs, label, groups, oi, oo)
            if r is None: break
            gm = min(sum(si[i:i2]) / (sum(so[j:j2]) / scale) for (i, i2, j, j2, d) in groups) - 1
            r[1]['group_margin'] = round(gm, 4); r[1]['order'] = order
            if not SPREAD: return r
            lok = True                                             # lane packers: the plan must also pass the per-lane simulation, else another pairing is tried
            if lanes is not None and any(l is not None for l in lanes):
                r[1]['lane_sim'] = lane_sim(r[0]['blueprint']['entities'], r[1], ins, outs, lanes); lok = r[1]['lane_sim']['min_ratio'] >= LANE_TOL
            if lok and gm >= MIN_GROUP_MARGIN: return r
            key = (lok, gm)
            if best is None or key > best[2]: best = (r[0], r[1], key)
            if n_ <= legacy_n: n_ = legacy_n               # legacy plan found with a thin group: skip the other legacy tiers, go on to the spread tiers
            break
    if best is not None:
        print(f'  {item}: best plan has group margin {best[1]["group_margin"]} (< {MIN_GROUP_MARGIN}), lane simulation ok {best[2][0]}'); return best[0], best[1]
    print(f'  {item}: no balancer grouping passes ({len(ins)} in, {len(outs)} out), splitter rows used')
    return distributor_bricks(item, ins, outs, label)


_GOK = {}
def group_ok(d, ins, outs):
    """One balancer alone, first ports used: does every consumer get its demand from the producers' rates?"""
    key = (d['label'], tuple(round(v, 2) for v in ins), tuple(round(v, 2) for v in outs))
    if key not in _GOK:
        res = BSIM.simulate(d['ents'], {(c, 0): v for c, v in zip(d['in_cols'], ins)}, {(c, d['H'] - 1): v for c, v in zip(d['out_cols'], outs)}, T=40.0, measure=15.0)
        _GOK[key] = min(res[(c, d['H'] - 1)] / v for c, v in zip(d['out_cols'], outs) if v > 0) >= SIM_TOL
    return _GOK[key]


def build_balanced(item, ins, outs, label, groups, oi, oo):
    scale = C['scale']
    H = max(d['H'] for *_, d in groups); ents = []; cin, cout = [], []; x0 = 0
    for (i, i2, j, j2, d) in groups:
        for e in d['ents']:
            e2 = _json.loads(_json.dumps(e)); e2['position']['x'] += x0; ents.append(e2)
        cin += [x0 + c for c in d['in_cols'][:i2 - i]]
        outc = [x0 + c for c in d['out_cols'][:j2 - j]]; cout += outc
        for c in outc:
            for y in range(d['H'], H): ents.append(dict(name=BELT, position=dict(x=c + .5, y=y + .5), direction=S))        # pull this group's outputs down to the module's bottom row
        x0 += d['W']
    col_in = [0] * len(ins); col_out = [0] * len(outs)
    for k, c in enumerate(cin): col_in[oi[k]] = c
    for k, c in enumerate(cout): col_out[oo[k]] = c
    bp = bp_of(ents, label)
    e1 = validate(bp, C['sizes']); r_ = check(bp, C['protos'], C['sizes'], C['recipes'], {})
    outs_t = [v / scale for v in outs]
    res = BSIM.simulate(bp['blueprint']['entities'], {(c, 0): v for c, v in zip(col_in, ins)}, {(c, H - 1): v for c, v in zip(col_out, outs_t)}, T=60.0, measure=20.0)
    ratio = min(res[(c, H - 1)] / v for c, v in zip(col_out, outs_t) if v > 0)
    if ratio < SIM_TOL or e1 or r_['errors']:
        if os.environ.get('BAL_DEBUG'): print('   try', item, [(i2 - i, j2 - j, d['label'].split(' ')[0] + d['label'].split('[')[1][:5] if '[' in d['label'] else d['label'][:5]) for (i, i2, j, j2, d) in groups], 'ratio', round(ratio, 3), e1[:1], r_['errors'][:1], [(round(res[(c, H - 1)], 1), round(v, 1)) for c, v in zip(col_out, outs_t) if res[(c, H - 1)] < v * SIM_TOL])
        return None
    cnt = collections.Counter(e['name'] for e in ents)
    rep = dict(item=item, inputs=len(ins), outputs=len(outs), input_columns=col_in, output_columns=col_out, width=x0, height=H, splitters=cnt[SPLIT], belts=cnt[BELT], undergrounds=cnt['bob-ultimate-underground-belt'],
               supply=round(sum(ins), 2), demand=round(sum(outs), 2), maxflow=None, feasible=True, errors=e1 + r_['errors'], warnings=r_['warnings'], balancers=[d['label'] for *_, d in groups],
               groups=[dict(inputs=[oi[k] for k in range(i, i2)], outputs=[oo[k] for k in range(j, j2)], design=d['label']) for (i, i2, j, j2, d) in groups],
               sim=dict(T=60.0, demand_scale=round(1 / scale, 4), min_ratio=round(ratio, 4), delivered=[round(res[(c, H - 1)], 2) for c in col_out]), brick_rows=0, sim_pass=True)
    return bp, rep
