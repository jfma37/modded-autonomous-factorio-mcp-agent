"""Hand-over modules as functions (moved out of gen_handover.py on 2026-12-13 so that stage 2 can build its own): lane packers and
distributors with the max-flow check and the splitter simulation. ctx(...) sets the prototypes and the line sheet scale once."""
import math, collections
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


def distributor(item, ins, outs, label):
    """The smallest number of brick rows (0, 1, 2, ...) for which both the max-flow check and the splitter simulation pass.
    The max-flow alone is not enough (whole-chain run 2026-12-13: the resin distributor passed it and fed the phenolic board at 70%):
    splitters split evenly and cannot steer items, which splitsim.py models."""
    Wd = max(len(ins), len(outs)); cols = input_columns(ins, outs, Wd)
    for k in range(0, 4 * Wd + 1):
        bp, rep = distributor_k(item, ins, outs, label, k, cols)
        if not rep['feasible']: continue
        T = max(240.0, 6 * rep['width'] * rep['height'] * 8 / max(1e-9, sum(outs)))     # long enough to fill every tile several times
        outs_t = [v / C['scale'] for v in outs]
        res = SIM.simulate(bp['blueprint']['entities'], {c: v for c, v in zip(cols, ins)}, {c: v for c, v in zip(rep['output_columns'], outs_t)}, T=T)
        ratio = min(res[c] / v for c, v in zip(rep['output_columns'], outs_t) if v > 0)
        rep['sim'] = dict(T=T, demand_scale=round(1 / C['scale'], 4), min_ratio=round(ratio, 4), delivered=[round(res[c], 2) for c in rep['output_columns']])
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
    e1 = validate(bp, C['sizes']); r_ = check(bp, C['protos'], C['sizes'], C['recipes'], {})
    return bp, dict(item=item, inputs=N, outputs=M, input_columns=col_in, output_columns=list(range(M)), width=Wd, height=last + 1, splitters=sum(1 for e in ents if e['name'] == SPLIT), belts=sum(1 for e in ents if e['name'] == BELT),
                    supply=round(sum(ins), 2), demand=round(sum(outs), 2), maxflow=round(mf, 2), feasible=mf + 0.01 >= sum(outs),
                    errors=e1 + r_['errors'], warnings=r_['warnings'])


