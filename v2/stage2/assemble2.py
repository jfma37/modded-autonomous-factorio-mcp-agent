#!/usr/bin/env python3
"""Stage 2 assembly (offline): the tested factory (v2/assembly/final.json, unchanged) with every wall source replaced by real supply.

  factory   final.json minus its wall sources (64 infinity loaders, 34 infinity pipes) and minus its own steam plant: one static block whose
            former source tiles become input ports (a belt or pipe must arrive there moving the same way the source faced)
  stage 2   the 38 processing blocks of gen_stage2.py, ore fields, a pumpjack field, a water works, 3 steam plants with their own offshore
            pumps, and per item a distributor (splitter simulation) or lane packer, per fluid a manifold (bob-pump-4 on every output)
  layout    ore fields on the north edge, processing bands under them, the factory at the bottom with free corridors on its west, east and south
            sides for the feeds the factory takes there; water works, oil field and plants in a column west of everything
  routing   the factory's own assembler: fluids by A* (pipe-to-ground chains), belts by router.cpp (negotiated congestion)
Usage (from v2/stage2): assemble2.py [--out final_s2]"""
import argparse, collections, json, math, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); V2 = os.path.normpath(os.path.join(HERE, '..')); REPO = os.path.normpath(os.path.join(V2, '..'))
for p in (os.path.join(V2, 'assembly'), os.path.join(V2, 'handover'), os.path.join(V2, 'gen'), os.path.join(REPO, 'agent'), HERE):
    if p not in sys.path: sys.path.insert(0, p)
import numpy as np
import model as Mo
import assemble as A1
import routecache as RC
import distlib as DL
import extract as X
from model import Block, ent_tiles, BELT, PIPE, PTG, IPIPE, EELOADER
from tesi.blueprint import load as load_blueprint  # reads the committed .txt string

D4 = [0, 4, 8, 12]
VEC4 = [(0, -1), (1, 0), (0, 1), (-1, 0)]
DESIGN = json.load(open(os.path.join(V2, 'data', 'design.json')))
SCALE = DESIGN['scale']


def load():
    A = os.path.join(REPO, 'data', 'all-items.json'); M = os.path.join(V2, 'merged.json'); LS = os.path.join(V2, 'data', 'linesheet-v2.json')
    sizes, protos, recipes, fblocks, util = Mo.load_all(A, M, LS)
    for rc in recipes.values():
        for k in ('ingredients', 'results'):
            if isinstance(rc.get(k), dict): rc[k] = list(rc[k].values())
    fnets, _ = Mo.build_netlist(fblocks, sizes, os.path.join(V2, 'handover'))
    return A, M, LS, sizes, protos, recipes, fnets


def factory_block(sizes, fnets, lp):
    """The factory as one static block; ports at its former wall sources."""
    bp = load_blueprint(os.path.join(V2, 'assembly', 'final.json'))['blueprint']
    R = json.load(open(os.path.join(V2, 'assembly', 'final_routes.json')))
    drop, ports = set(), []
    nfeeds = collections.Counter()
    for n in fnets:
        if n['src'][0] == 'wall' and n['kind'] == 'fluid': nfeeds[n['items'][0]] += 1
    for n in fnets:
        if n['src'][0] != 'wall': continue
        if n['kind'] == 'belt':
            x, y, d, _ = R['belts'][str(n['id'])][0]
            rate = n['rate'] if isinstance(n['rate'], dict) else {n['items'][0]: n['rate']}
            ports.append(dict(dir='in', kind='belt', x=x, y=y, acc=[x, y, D4[d]], items=list(n['items']), rate=rate, key=f"w{n['id']}"))
        else:
            _, (x, y), d = R['fluids'][str(n['id'])][0]
            f = n['items'][0]; r = lp['wall'].get(f, 0) / nfeeds[f]
            ports.append(dict(dir='in', kind='pipe', x=x, y=y, acc=[x, y, D4[d]], items=[f], rate={f: r}, key=f"w{n['id']}"))
        drop.add((x, y))
    keep, num = [], {}
    for e in bp['entities']:
        t = (math.floor(e['position']['x']), math.floor(e['position']['y']))
        if e['position']['x'] < 0: continue                                       # the factory's own plant and its link poles
        if t in drop and e['name'] in (EELOADER, IPIPE): continue
        keep.append(e); num[e['entity_number']] = e
    wires = [w for w in bp.get('wires', []) if w[0] in num and w[2] in num]
    b = Block('factory', 'factory', keep, ports, sizes, label='v2 factory (tested, unchanged)', wires=wires)
    return b, len(bp['entities']) - len(keep)


def stage2_blocks(sizes):
    rep = json.load(open(os.path.join(HERE, 'blocks', 'stage2_report.json')))
    out = {}
    for name, r in rep.items():
        bp = json.load(open(os.path.join(HERE, 'blocks', f'{name}.json')))['blueprint']
        ports = []
        for p in r['ports']:
            q = dict(p); q['key'] = f"{p['dir']}{'F' if p['kind'] == 'pipe' else ''}{math.floor(p['x'])}"; ports.append(q)
        if len({q['key'] for q in ports}) != len(ports): raise SystemExit(f'{name}: two ports in one column')
        out[f's2:{name}'] = Block(f's2:{name}', 'unit', bp['entities'], ports, sizes, label=f'stage 2 {name}', wires=bp.get('wires'))
        out[f's2:{name}'].recipe = name; out[f's2:{name}'].machines = r['machines']
    return out


def numbered(ents, start=1):
    for i, e in enumerate(ents):
        if 'entity_number' not in e: e['entity_number'] = 100000 + i
    return ents


LANE_TOL = float(os.environ.get('LANE_TOL', 0.99))                    # lowest lane-simulation ratio accepted (the splitter rows reached 0.995; the balancer for sodium hydroxide 0.9944)
LANE_OF, LANE_WARN = {}, []                     # (packer id, 'P'|'Q') -> lane it empties (0 left, 1 right); distributors failing the lane check


def lane_sim(ents, rep, P, Cn):
    """The splitter simulation per belt lane (splitters and belts keep lanes; each lane carries 37.5 /s). Producers fill both lanes evenly
    (pair blocks alternate far and near drops); a packer input takes all it needs from its near lane, any other consumer half from each lane
    (a packer takes the far lane too where its near lane runs dry: whatever its near lane leaves short is asked of the far lane in a second pass)."""
    SIM = DL.SIM; need, dem = {}, {0: {}, 1: {}}
    ins = {c: p[2] / 2 for c, p in zip(rep['input_columns'], P)}
    for c, cn in zip(rep['output_columns'], Cn):
        v = cn[2] / SCALE; lo = LANE_OF.get((cn[0], cn[1])); need[c] = v
        for ln in (0, 1): dem[ln][c] = v / 2 if lo is None else (v if lo == ln else 0.0)
    bal = bool(rep.get('groups'))                                         # balancer module (any belt direction, undergrounds): generic simulator, ports are tiles
    if bal: BS = DL.BSIM; H = rep['height']
    def run(ln):
        if bal:
            old = BS.CAP_ITEMS, BS.RATE; BS.CAP_ITEMS, BS.RATE = old[0] / 2, old[1] / 2
            try:
                r = BS.simulate(ents, {(c, 0): v for c, v in ins.items()}, {(c, H - 1): max(v, 1e-6) for c, v in dem[ln].items()}, T=60.0, measure=20.0)
                return {c: r[(c, H - 1)] for c in dem[ln]}
            finally: BS.CAP_ITEMS, BS.RATE = old
        old = SIM.CAP_ITEMS, SIM.RATE; SIM.CAP_ITEMS, SIM.RATE = old[0] / 2, old[1] / 2
        try: return SIM.simulate(ents, ins, {c: max(v, 1e-6) for c, v in dem[ln].items()}, T=600.0)
        finally: SIM.CAP_ITEMS, SIM.RATE = old
    res = {0: run(0), 1: run(1)}
    for _ in range(3):
        moved = False
        for c, cn in zip(rep['output_columns'], Cn):
            lo = LANE_OF.get((cn[0], cn[1]))
            if lo is None: continue
            short = dem[lo][c] - res[lo][c]
            if short > 0.01 * need[c]: dem[lo][c] -= short; dem[1 - lo][c] += short; moved = True
        if not moved: break
        res = {0: run(0), 1: run(1)}
    got = collections.Counter()
    for ln in (0, 1):
        for c, v in res[ln].items(): got[c] += v
    pl = [round(sum(cn[2] for cn in Cn if LANE_OF.get((cn[0], cn[1])) == ln), 2) for ln in (0, 1)]
    return dict(min_ratio=round(min(got[c] / v for c, v in need.items() if v > 0), 4), delivered=[round(got[c], 2) for c in rep['output_columns']], packer_lanes=pl)


INCIN, INC_INS = 'electric-incinerator', 'bob-express-inserter'


def burn_rate(item, protos, recipes):
    """Items/s of one incinerator with one super speed module (+250%). Its crafting speed is a startup setting of the Flare Stack mod, so it is read from the export."""
    return protos[INCIN]['crafting_speed'] * (1 + 2.5) / recipes[f'item-{item}-incineration']['energy_required']


def overflow_head(ents, ports, rep, burn, rate):
    """Item overflow in front of a distributor (stage 2 run on balancers, 2026-12-18: with alumina idle at the start, sodium hydroxide had no
    taker, the brine electrolysers blocked and chlorine stopped). Each input belt meets a splitter whose output_priority sends everything on
    to the distributor; only when the distributor's input backs up do items go to the other side, a dead-end stub with electric incinerators
    (one bob-express-inserter each). Head per input k, columns a..a+4 (a = 5k + first input column): belt, stub, inserters, incinerators, pole.
    The priority belts then turn (curves only, lanes kept) to the distributor's input columns. burn = items/s all incinerators together must take,
    rate = items/s of one. Returns (entities, ports, summary)."""
    ic = rep['input_columns']; n = len(ic)
    if ic != list(range(ic[0], ic[0] + n)): raise SystemExit(f'overflow head: input columns {ic} not adjacent')
    L = math.ceil(burn / n / rate)                                        # incinerators per input
    a = [ic[0] + 5 * k for k in range(n)]; T = list(ic)
    Y0 = 2 + L + n                                                        # distributor top row
    out = []
    def add(nm, x, y, **kw): out.append(dict(name=nm, position=dict(x=x, y=y), **kw))
    mod = [dict(id=dict(name=X.MODULE), items=dict(in_inventory=[dict(inventory=4, stack=0)]))]
    for k in range(n):
        c = a[k]
        add(BELT, c + .5, .5, direction=8)
        add('bob-ultimate-splitter', c + 1.0, 1.5, direction=8, output_priority='right')     # facing south, right = west = column c
        for r in range(2, 2 + L):
            add(BELT, c + 1.5, r + .5, direction=8)                                           # overflow stub (dead end)
            add(INC_INS, c + 2.5, r + .5, direction=12)                                       # picks from the west (stub), drops east
            add(INCIN, c + 3.5, r + .5, items=mod)
        add('bob-medium-electric-pole-4', c + 4.5, 2 + L // 2 + .5)
        rk = 2 + L + k                                                    # turning row of the priority belt
        for r in range(2, rk): add(BELT, c + .5, r + .5, direction=8)
        if k == 0:
            for r in range(rk, Y0): add(BELT, c + .5, r + .5, direction=8)
            continue
        for x in range(T[k] + 1, c + 1): add(BELT, x + .5, rk + .5, direction=12)
        for r in range(rk, Y0): add(BELT, T[k] + .5, r + .5, direction=8)
    for e in ents:
        e2 = dict(e); e2['position'] = dict(x=e['position']['x'], y=e['position']['y'] + Y0); out.append(e2)
    for i, e in enumerate(out): e['entity_number'] = i + 1
    ports2 = []
    for q in ports:
        q = dict(q)
        if q['dir'] == 'in': q['x'] = a[int(q['key'][1:])]
        else: q['y'] += Y0
        ports2.append(q)
    rep['input_columns'] = a; rep['height'] += Y0
    return out, ports2, dict(incinerators=n * L, per_input=L, capacity=round(n * L * rate, 1), rows=Y0)


def build(sizes, protos, recipes, fnets, lp, log):
    blocks, nets = {}, []
    fb, ndrop = factory_block(sizes, fnets, lp); blocks['factory'] = fb
    log(f'factory: {len(fb.ents)} entities kept, {ndrop} removed (wall sources, own plant), {len(fb.ports)} feed ports')
    blocks.update(stage2_blocks(sizes))
    # plants: total power = factory + stage 2 (program) + extraction; 3 plants of 810 MW (one collapses at exactly 810 MW: keep below 805)
    mw = lp['stage2_mw'] + 498 * SCALE
    nplants = math.ceil(mw * 1.08 / 790.0)
    coal_pp = mw * 1.08 / nplants / 810.0 * 201.7                    # coal for 8% more than the program's power (pumps, inserters, estimate)
    pe, pp, pm = X.plant()
    for i in range(nplants):
        ports = [dict(q, rate={'coal': coal_pp / 3}) for q in pp]
        b = Block(f'plant{i}', 'plant', numbered([dict(e) for e in pe]), ports, sizes, label=f'810 MW steam plant {i + 1}', wires=pm['wires'],
                  reserve=[tuple(w) for w in pm['water']])
        b.meta = dict(pm, wires=None); blocks[b.id] = b
    log(f'plants: {nplants} x 810 MW for {mw:.0f} MW expected ({mw / nplants:.0f} MW each), coal {coal_pp:.1f}/s per plant')

    def net(kind, items, rate, src, dst, note=''):
        nets.append(dict(id=len(nets), kind=kind, items=items, rate=rate, src=src, dst=dst, note=note))
    prod, cons = collections.defaultdict(list), collections.defaultdict(list)          # item -> [(bid, key, rate)]
    pk_need = []
    for bid, b in blocks.items():
        for p in b.ports:
            if p['dir'] == 'out': prod[p['items'][0]].append((bid, p['key'], p.get('cap', p['rate'])[p['items'][0]], p['kind']))
            elif p['kind'] == 'belt' and len(p['items']) == 2: pk_need.append((bid, p))
            else: cons[p['items'][0]].append((bid, p['key'], p['rate'].get(p['items'][0], 0), p['kind']))
    # lane packers for two-item belts. A packer's inserters stand on one side of each input belt and empty its near lane first (factory run 4):
    # a plain packer takes P from the left lane (belts run south, east = left) and Q from the right lane, a mirrored one (P east, Q west) the
    # other way round. Stage 2 run 5 (2026-12-17) had no mirrored packer: the 4 iron packers drained one lane of the iron distributor, that lane
    # ran short at factory feed 542 (53 of 62 /s) while the other lane backed up into the furnaces (0.982 /s). Each packer, largest first, takes
    # the orientation that keeps its two items' packer demand most even over the two lanes.
    lane_load = collections.defaultdict(lambda: [0.0, 0.0]); LANE_OF.clear()
    for bid, p in sorted(pk_need, key=lambda t: (-sum(t[1]['rate'].values()), t[0], t[1]['key'])):
        P, Q = p['items']; rP, rQ = p['rate'][P], p['rate'][Q]
        def after(mir):
            lP, lQ = (1, 0) if mir else (0, 1)
            a, b = list(lane_load[P]), list(lane_load[Q]); a[lP] += rP; b[lQ] += rQ
            return abs(a[0] - a[1]) + abs(b[0] - b[1])
        mir = after(True) < after(False) - 1e-9
        lP, lQ = (1, 0) if mir else (0, 1); lane_load[P][lP] += rP; lane_load[Q][lQ] += rQ
        bp, rep = DL.packer(P, Q, rP, rQ, f'tesi v2 stage 2 lane packer {P} | {Q}')
        if rep['errors']: raise SystemExit(f'packer {P}|{Q}: {rep["errors"][:3]}')
        pid = f'pack2@{bid}:{p["key"]}'; H = rep['height']; LANE_OF[(pid, 'P')] = lP; LANE_OF[(pid, 'Q')] = lQ
        ents_ = Mo.mirror_packer(bp['blueprint']['entities']) if mir else bp['blueprint']['entities']
        xP, xQ = (4, 0) if mir else (0, 4)
        ports = [dict(dir='in', kind='belt', x=xP, y=0, items=[P], rate={P: rP}, key='P'), dict(dir='in', kind='belt', x=xQ, y=0, items=[Q], rate={Q: rQ}, key='Q'),
                 dict(dir='out', kind='belt', x=2, y=H - 1, items=[P, Q], rate=dict(p['rate']), key='O')]
        blocks[pid] = Block(pid, 'packer', ents_, ports, sizes, label=f"lane packer for {bid}{' (mirrored)' if mir else ''}", wires=bp['blueprint'].get('wires'))
        assert blocks[pid].w == 5 and blocks[pid].h == H
        net('belt', [P, Q], dict(p['rate']), ('block', pid, 'O'), ('block', bid, p['key']), 'packer out')
        cons[P].append((pid, 'P', rP, 'belt')); cons[Q].append((pid, 'Q', rQ, 'belt'))
    # ore fields, oil field, water works
    for it in list(cons):
        if it in prod or cons[it][0][3] != 'belt': continue
        need = sum(c[2] for c in cons[it]); k = math.ceil(need / X.BELT_RATE - 1e-9)
        e, ps, meta = X.mine(it, k)
        for i, q in enumerate(ps): q['key'] = f'o{i}'
        b = Block(f'mine:{it}', 'mine', numbered(e), ps, sizes, label=f'{it} field, {k} belts', reserve=None); b.meta = meta
        b.meta['res_offset'] = None; blocks[b.id] = b
        for q in b.ports: prod[it].append((b.id, q['key'], X.BELT_RATE, 'belt'))
        log(f'  field {it}: need {need:.1f}/s -> {k} belts, {2 * k} drills')
    for fl, unit in (('water', X.OFFSHORE_RATE), ('crude-oil', 675.0)):
        cs = cons[fl]; need = sum(c[2] for c in cs); n_src = math.ceil(need * (1.0 if fl == "water" else 1.05) / unit - 1e-9)     # oil 5% spare; water none (a pump is 1.2 wide, one per 2 tiles)
        e, ps, meta = X.source_manifold(fl, [c[2] for c in cs], n_src)
        bid = 'waterworks' if fl == 'water' else 'oilfield'
        b = Block(bid, 'source', numbered(e), ps, sizes, label=f'{fl} source, {n_src} {"offshore pumps" if fl == "water" else "pumpjacks"}',
                  reserve=[tuple(w) for w in meta.get('water', [])]); b.meta = meta; blocks[bid] = b
        for j, (cb, ck, r, _) in enumerate(cs): net('fluid', [fl], r, ('block', bid, f'o{j}'), ('block', cb, ck), f'{fl} source')
        log(f'  {bid}: {need:.0f}/s for {len(cs)} consumers -> {n_src} sources ({n_src * unit:.0f}/s)')
        del cons[fl]
    # distributors and manifolds
    bal = []
    for it in sorted(set(cons) | set(prod)):
        P, Cn = prod.get(it, []), cons.get(it, [])
        if not Cn: bal.append(f'{it}: made but not used ({len(P)} ports)'); continue
        if not P: bal.append(f'{it}: used but not made'); continue
        sup, dem = sum(p[2] for p in P), sum(c[2] for c in Cn)
        if sup + 1e-6 < dem / SCALE: bal.append(f'{it}: supply {sup:.1f} < demand {dem / SCALE:.1f} at 1.0/s')
        kind = P[0][3]
        if len(P) == 1 and len(Cn) == 1 and not (kind != 'belt' and it in X.OVERFLOW):   # an overflow fluid always gets a manifold (its valve)
            net(kind if kind == 'belt' else 'fluid', [it], Cn[0][2], ('block', P[0][0], P[0][1]), ('block', Cn[0][0], Cn[0][1]), 'direct'); continue
        if kind == 'belt':
            bp, rep = DL.distributor(it, [p[2] for p in P], [c[2] for c in Cn], f'tesi v2 stage 2 distributor {it}', min_spare=DESIGN['stage2_mixed_groups'].get(it))
            if not (rep['feasible'] and rep['sim_pass']) or rep['errors']: bal.append(f"{it}: distributor fails (maxflow {rep['maxflow']}, sim {rep['sim']['min_ratio']})")
            rep['lane_sim'] = lane_sim(bp['blueprint']['entities'], rep, P, Cn)
            if rep['lane_sim']['min_ratio'] < LANE_TOL and rep.get('groups'):      # lane-blind balancers can move items between lanes; where the packers' lanes need them kept, use splitter rows
                log(f'  {it}: balancer fails the lane simulation ({rep["lane_sim"]["min_ratio"]}), trying splitter rows')
                bp2, rep2 = DL.distributor_bricks(it, [p[2] for p in P], [c[2] for c in Cn], f'tesi v2 stage 2 distributor {it}'); rep2['lane_sim'] = lane_sim(bp2['blueprint']['entities'], rep2, P, Cn)
                if rep2['lane_sim']['min_ratio'] > rep['lane_sim']['min_ratio']: bp, rep = bp2, rep2
            if rep['lane_sim']['min_ratio'] < LANE_TOL: LANE_WARN.append(f"{it}: lane simulation {rep['lane_sim']['min_ratio']} (left/right packer demand {rep['lane_sim']['packer_lanes']})")
            did = f'dist2:{it}'
            ports = [dict(dir='in', kind='belt', x=c, y=0, items=[it], rate={it: p[2]}, key=f'i{i}') for i, (c, p) in enumerate(zip(rep['input_columns'], P))]
            ports += [dict(dir='out', kind='belt', x=c, y=rep['height'] - 1, items=[it], rate={it: cn[2]}, key=f'o{i}') for i, (c, cn) in enumerate(zip(rep['output_columns'], Cn))]
            dents = bp['blueprint']['entities']
            if it in DESIGN['item_overflow']: dents, ports, rep['overflow'] = overflow_head(dents, ports, rep, DESIGN['item_overflow'][it], burn_rate(it, protos, recipes)); log(f"  {it}: overflow head {rep['overflow']}")
            b = Block(did, 'dist', dents, ports, sizes, label=f'distributor {it}', wires=bp['blueprint'].get('wires')); b.rep = rep
        else:
            e, ports, meta = X.manifold(it, [p[2] for p in P], [c[2] for c in Cn])
            did = f'manif:{it}'
            b = Block(did, 'manifold', numbered(e), ports, sizes, label=f'manifold {it}'); b.meta = meta
            over = [c for c in Cn if c[2] > X.PUMP_RATE]
            if over: bal.append(f'{it}: {len(over)} outputs above one pump ({X.PUMP_RATE:.0f}/s)')
        blocks[did] = b
        for i, p in enumerate(P): net(kind if kind == 'belt' else 'fluid', [it], p[2], ('block', p[0], p[1]), ('block', did, f'i{i}'), 'to hand-over')
        for i, c in enumerate(Cn): net(kind if kind == 'belt' else 'fluid', [it], c[2], ('block', did, f'o{i}'), ('block', c[0], c[1]), 'from hand-over')
    unknown = [it for it in DESIGN['stage2_mixed_groups'] if f'dist2:{it}' not in blocks]
    if unknown: raise SystemExit(f'design.json: stage2_mixed_groups for items without a distributor: {unknown}')
    used = collections.Counter()
    for n in nets:
        for end in (n['src'], n['dst']): used[(end[1], end[2])] += 1
    missing = [(bid, p['key']) for bid, b in blocks.items() for p in b.ports if used[(bid, p['key'])] == 0]
    double = [k for k, v in used.items() if v > 1]
    return blocks, nets, dict(balance=bal, missing=missing, double=double, nplants=nplants, mw=mw)



BANDS = [
    ['s2:copper-plate', 's2:bob-tin-plate', 's2:iron-plate', 's2:bob-silver-plate', 's2:bob-gold-plate', 's2:bob-limestone', 's2:carbon',
     's2:bob-salt', 's2:bob-pure-water'],
    ['waterworks', 's2:bob-brine', 's2:bob-brine-electrolysis', 's2:bob-hydrogen-chloride', 's2:bob-calcium-chloride', 's2:bob-silicon-plate', 's2:bob-titanium-plate',
     's2:bob-alumina', 's2:bob-aluminium-plate', 's2:bob-ferric-chloride-solution', 's2:bob-water-electrolysis', 's2:bob-liquid-air', 's2:bob-nitrogen',
     's2:steel-plate'],
    ['oilfield', 's2:advanced-oil-processing', 's2:bob-carbon-dioxide-oil-processing', 's2:light-oil-cracking', 's2:bob-petroleum-gas-sweetening', 's2:sulfur',
     's2:bob-sulfur-3', 's2:sulfuric-acid', 's2:bob-sodium-hydroxide-sink', 's2:ammonia', 's2:bob-nitric-oxide', 's2:bob-nitrogen-dioxide',
     's2:bob-hydrogen-peroxide', 's2:bob-nitric-acid', 's2:void-steam', 's2:void-bob-carbon-dioxide', 's2:void-bob-hydrogen'],
]


def place(blocks, nets, side_gap, channel, corr, margin=4, pk_gap=int(os.environ.get('S2_PK', 3)), dist_gap=int(os.environ.get('S2_DIST', 2)), west_gap=int(os.environ.get('S2_WEST', 12))):
    """Bands of units left to right (packers above their consumer, hand-overs under their first producer), the ore fields on top above
    the centre of what they feed, the factory under the last band with free corridors around it, the source column on the west."""
    feeds, makes = {}, {}
    for n in nets:
        if n['src'][0] == 'block' and n['dst'][0] == 'block':
            feeds[(n['dst'][1], n['dst'][2])] = n['src'][1]
            if blocks[n['dst'][1]].kind in ('dist', 'manifold'): makes.setdefault(n['dst'][1], n['src'][1])
    def hang(units, y):
        """Place units at row y (x already set) with packers above; returns the bottom incl. hand-overs made by these units."""
        pk = []
        for u in units:
            for p in u.ports:
                if p['dir'] == 'in' and p['kind'] == 'belt':
                    s_ = feeds.get((u.id, p['key']))
                    if s_ and blocks[s_].kind == 'packer': pk.append((u, p, blocks[s_]))
        PK = max((b.h for _, _, b in pk), default=0)
        right = -10 ** 9; shifts = 0
        for u, p, b in sorted(pk, key=lambda t: t[0].ox + t[1]['x']):
            want = u.ox + p['x'] - 2; bx = max(want, right + 1); shifts = max(shifts, bx - want); b.ox = bx; right = bx + b.w - 1
        top = y + (PK + pk_gap + min(shifts, 12) if pk else 0)
        for b in [b for _, _, b in pk]: b.oy = top - pk_gap - b.h
        for u in units: u.oy = top
        bottom = max(u.oy + u.h for u in units)
        ids = {u.id for u in units}
        ds = sorted([blocks[d] for d, src in makes.items() if src in ids], key=lambda d: d.id)
        cen = {}
        for d in ds:
            src = blocks[makes[d.id]]; xs = [src.ox + p['x'] for p in src.ports if p['dir'] == 'out'] or [src.ox + src.w / 2]
            nin = sum(1 for p in d.ports if p['dir'] == 'in')
            cen[d.id] = (sum(xs) / len(xs), src.oy + src.h + dist_gap + math.ceil(0.7 * nin) + 2 + (4 if d.kind == 'manifold' else 0))
        right = -10 ** 9
        for d in sorted(ds, key=lambda d: cen[d.id][0]):
            bx = max(round(cen[d.id][0] - d.w / 2), right + 3); d.ox = bx; right = bx + d.w - 1; d.oy = cen[d.id][1]
        for d in ds:
            over = [u for u in units if u.ox <= d.ox + d.w - 1 and d.ox <= u.ox + u.w - 1]
            d.oy = max([d.oy] + [u.oy + u.h + dist_gap + 2 for u in over])
        return max([bottom] + [d.oy + d.h for d in ds]), pk, ds
    # bands
    y = 0; rows = []
    for band in BANDS:
        x = 0
        for bid in band: blocks[bid].ox = x; x += blocks[bid].w + side_gap
        bottom, pk, ds = hang([blocks[b] for b in band], y)
        rows.append(dict(band=band[0], top=y, bottom=bottom, width=x - side_gap, packers=len(pk), handovers=len(ds)))
        y = bottom + channel
    # ore fields above, each over the centre of the consumers of its hand-over (or its single consumer)
    mines = [b for b in blocks.values() if b.kind == 'mine']
    want = {}
    for m in mines:
        xs = []
        for n in nets:
            if n['src'][0] == 'block' and n['src'][1] == m.id:
                dst = blocks[n['dst'][1]]
                if dst.kind == 'dist':
                    xs += [blocks[n2['dst'][1]].ox + blocks[n2['dst'][1]].port(n2['dst'][2])['x'] for n2 in nets if n2['src'][0] == 'block' and n2['src'][1] == dst.id
                           and blocks[n2['dst'][1]].ox is not None]
                elif dst.ox is not None: xs.append(dst.ox + dst.port(n['dst'][2])['x'])
        want[m.id] = (sum(xs) / len(xs) if xs else 0) - m.w / 2
    right = -10 ** 9
    for m in sorted(mines, key=lambda m: want[m.id]):
        m.ox = max(round(want[m.id]), right + side_gap + 1); right = m.ox + m.w - 1; m.oy = 0
    mb, _, ods = hang(mines, 0)
    shift = mb + channel
    for b in blocks.values():
        if b.ox is not None and b.kind not in ('mine',) and b not in ods and b.oy is not None: b.oy += shift
    for r in rows: r['top'] += shift; r['bottom'] += shift
    rows.insert(0, dict(band='ore fields', top=0, bottom=mb, width=right, packers=0, handovers=len(ods)))
    # factory under the last band, centred under the bands
    placed = [b for b in blocks.values() if b.ox is not None and b.id != 'factory']
    x0 = min(b.ox for b in placed); x1 = max(b.ox + b.w for b in placed)
    f = blocks['factory']; f.ox = round((x0 + x1) / 2 - f.w / 2); f.oy = rows[-1]['bottom'] + channel + corr // 2
    # source column west of everything: water works, oil field, plants
    col = sorted([b for b in blocks.values() if b.kind == 'plant'], key=lambda b: b.id)
    cw = max(b.w for b in col); yy = f.oy
    for b in col:                                                       # plants beside the factory's west corridor, coal arriving from below
        b.ox = f.ox - corr - west_gap - cw; b.oy = yy; yy += b.h + channel + 8
    for b in blocks.values():
        if b.ox is None: raise SystemExit(f'not placed: {b.id}')
    minx = min(b.ox for b in blocks.values()); miny = min(b.oy for b in blocks.values())
    for b in blocks.values(): b.ox += margin - minx; b.oy += margin - miny
    W = max(max(b.ox + b.w for b in blocks.values()), f.ox + f.w + corr) + margin
    H = max(max(b.oy + b.h for b in blocks.values()), f.oy + f.h + corr) + margin
    return W, H, rows


HW = 0.7                                                                  # weighted A*: faster on a big grid, paths a little longer


def route_fluids(G, nets, blocks, log, max_exp=int(os.environ.get('S2_MAXEXP', 6000000))):
    """Surface pipes first; a net that gets walled in moves to the front and everything is routed again. FLUID_CACHE (a directory) keeps the result."""
    cache, cf = RC.cache_dir(), None
    if cache:
        cf = os.path.join(cache, 's2_fluids_%s.npz' % RC.key(G, nets, blocks, (A1.PTG_PEN, A1.PTG_GAP, Mo.PTG_REACH, HW, VEC4, max_exp),
                                                             (route_fluids, _route_fluids, A1.ptg_inside_own_span)))
        hit = RC.load(cf, G, log)
        if hit: log(f'fluids: reused {cf}'); return hit
    snap = (G.owner.copy(), G.blk.copy(), {k: set(v) for k, v in G.pax.items()}, {k: set(v) for k, v in G.ptg_line.items()}); first = []
    while True:
        out, failed = _route_fluids(G, nets, blocks, log, max_exp, first)
        miss = [i for i in failed if i not in first]
        if not miss or len(first) > 10:
            if cf: RC.save(cf, G, out, failed)
            return out, failed
        first += miss; log(f'fluid nets {miss} could not get through: routing them first and starting again')
        G.owner[:], G.blk[:] = snap[0], snap[1]; G.pax.update({k: set(v) for k, v in snap[2].items()}); G.ptg_line.update({k: set(v) for k, v in snap[3].items()})


def _route_fluids(G, nets, blocks, log, max_exp, first=()):
    """route_fluids of the factory assembler, for nets that start at a block's output port (the first piece goes on the tile under it) and
    end at a port whose access tile may face any way (the factory's former sources)."""
    import heapq
    fl = [n for n in nets if n['kind'] == 'fluid']
    plain, used, out = {}, set(), {}
    def ends(n):
        sb = blocks[n['src'][1]]; sp = sb.port(n['src'][2]); (sa, sd) = sb.access(sp)
        db = blocks[n['dst'][1]]; dp = db.port(n['dst'][2]); (da, dd) = db.access(dp)
        return (sb.ox + sp['x'], sb.oy + sp['y']), sa, D4.index(sd), da, D4.index(dd)
    dist = lambda n: abs(ends(n)[1][0] - ends(n)[3][0]) + abs(ends(n)[1][1] - ends(n)[3][1])
    # the factory's feed tiles are the tightest goals (one tile apart, pipes and belts alternating): route them first, nearest first, so each
    # later pipe passes outside the earlier ones; then everything else, longest first
    order = sorted([n for n in fl if n['dst'][1] == 'factory'], key=dist) + sorted([n for n in fl if n['dst'][1] != 'factory'], key=lambda n: -dist(n))
    order = [n for i in first for n in fl if n['id'] == i] + [n for n in order if n['id'] not in first]
    acc_owner = {}                                                     # access tiles of every fluid net: no other net's plain pipe may touch them
    for n in fl:
        _, sa, _, da, _ = ends(n); acc_owner[sa] = n['id']; acc_owner[da] = n['id']
    t0 = time.time(); failed = []
    for n in order:
        ptile, sacc, sdir, goal, gdir = ends(n); nid = n['id']; avoid = set(); pen, gap = A1.PTG_PEN, A1.PTG_GAP      # surface pipes first, cheap pipe-to-ground only for a net that cannot get through
        for attempt in range(6):
            def free(t):
                if not G.inside(*t) or t in used or t in avoid: return False
                i = G.idx(*t)
                return not (G.blk[i] & 1) and (G.owner[i] < 0 or G.owner[i] == nid)
            def plain_ok(t, prev):
                if t in G.fa and t != goal and t != sacc: return False
                for vx, vy in VEC4:
                    m = (t[0] + vx, t[1] + vy)
                    if m == prev: continue
                    if m in plain and plain[m] != nid: return False
                    if acc_owner.get(m, nid) != nid: return False
                return True
            h = lambda t: HW * (abs(t[0] - goal[0]) + abs(t[1] - goal[1]))
            s0 = (ptile, sdir); best = {s0: 0.0}; par = {s0: None}; openq = [(h(ptile), 0.0, s0)]
            found = None; exp = 0
            while openq:
                f_, g, s = heapq.heappop(openq)
                if g > best.get(s, 1e18) + 1e-9: continue
                (t, d) = s
                if t == goal and d == gdir and s != s0: found = s; break
                if t == goal and s != s0: continue                       # the goal is entered once, from the right side
                exp += 1
                if exp > max_exp: break
                vx, vy = VEC4[d]; q = (t[0] + vx, t[1] + vy)
                if not free(q) or (q == sacc and t != ptile): continue
                if plain_ok(q, t):
                    for k, d2 in ((0, d), (0.2, (d + 1) % 4), (0.2, (d + 3) % 4)):
                        s2 = (q, d2); g2 = g + 1.0 + k
                        if g2 < best.get(s2, 1e18): best[s2] = g2; par[s2] = (s, 'pipe'); heapq.heappush(openq, (g2 + h(q), g2, s2))
                ax = 'H' if d in (1, 3) else 'V'
                if q in G.pax['H'] or q in G.pax['V']: continue
                for k in range(1, Mo.PTG_REACH + 1):
                    r = (q[0] + vx * k, q[1] + vy * k)
                    if not G.inside(*r) or r in G.pax[ax] or r in G.ptg_line['H'] or r in G.ptg_line['V']: break
                    if not free(r) or r in G.pax['H'] or r in G.pax['V'] or r == sacc: continue
                    s2 = (r, d); g2 = g + pen + gap * (k - 1)
                    if g2 < best.get(s2, 1e18): best[s2] = g2; par[s2] = (s, ('ptg', q)); heapq.heappush(openq, (g2 + h(r), g2, s2))
            if found is None and (pen, gap) != (2.0, 0.25): pen, gap = 2.0, 0.25; log(f'fluid net {nid}: no surface route, allowing cheap pipe-to-ground'); continue
            if found is None:
                log(f'fluid net {nid} {n["items"]} {n["src"][1]} -> {n["dst"][1]}: no route ({exp} expansions)'); failed.append(nid)
                nb = lambda t: dict(inside=G.inside(*t), blk=int(G.blk[G.idx(*t)]), owner=int(G.owner[G.idx(*t)]), used=t in used, plain=plain.get(t), fa=t in G.fa, acc=acc_owner.get(t)) if G.inside(*t) else None
                log(f'  start {ptile} acc {sacc} dir {sdir}; goal {goal} dir {gdir}: goal {nb(goal)}'); log('  around goal: ' + str({(vx, vy): nb((goal[0] + vx, goal[1] + vy)) for vx, vy in VEC4})); log('  around start: ' + str({(vx, vy): nb((sacc[0] + vx, sacc[1] + vy)) for vx, vy in VEC4})); break
            pieces = []; s = found
            while par[s] is not None:
                ps, how = par[s]
                if how == 'pipe': pieces.append(('pipe', s[0], s[1]))
                else: pieces.append(('exit', s[0], s[1])); pieces.append(('entrance', how[1], s[1]))
                s = ps
            pieces.reverse()
            rep = [t for t, c in collections.Counter(tuple(t) for _, t, _ in pieces).items() if c > 1] + A1.ptg_inside_own_span(pieces)
            if rep:
                avoid |= set(rep) - {sacc, goal}; log(f'fluid net {nid}: path crosses itself at {rep}, retrying'); continue
            for kind, t, d in pieces:
                used.add(t); G.owner[G.idx(*t)] = nid
                if kind == 'pipe': plain[t] = nid
            for i, (kind, t, d) in enumerate(pieces):
                if kind == 'entrance':
                    ex = pieces[i + 1][1]; ax = 'H' if d in (1, 3) else 'V'
                    for x in range(min(t[0], ex[0]), max(t[0], ex[0]) + 1):
                        for y in range(min(t[1], ex[1]), max(t[1], ex[1]) + 1): G.pax[ax].add((x, y))
                    G.ptg_line[ax].add(t); G.ptg_line[ax].add(ex)
            out[nid] = pieces
            break
        if nid not in out and nid not in failed: failed.append(nid); log(f'fluid net {nid}: no route without crossing itself')
        if len(out) % 20 == 0: log(f'  fluids routed {len(out)}, failed {len(failed)} ({time.time() - t0:.0f} s)')
    for t in used: G.blk[G.idx(*t)] |= 1
    return out, failed


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--out', default='final_s2'); ap.add_argument('--side-gap', type=int, default=8)
    ap.add_argument('--channel', type=int, default=14); ap.add_argument('--corr', type=int, default=24); ap.add_argument('--iters', type=A1.positive_int, default=150); ap.add_argument('--stall-from', type=A1.positive_int, default=80)
    ap.add_argument('--netlist-only', action='store_true'); a = ap.parse_args()
    RC.cache_dir()                                                     # fail now, not after routing
    t0 = time.time(); logf = open(a.out + '.log', 'w')
    def log(m):
        print(m, flush=True); logf.write(m + '\n'); logf.flush()
    A, M, LS, sizes, protos, recipes, fnets = load()
    lp = json.load(open(os.path.join(V2, 'extraction', 'lp.json')))
    from tesi.validate import load_power, validate
    from tesi.wires import load_wire_reach, validate_wires
    from tesi.connect import check
    from tesi.blueprint import encode
    supply, consumers = load_power(A); reach = load_wire_reach(A)
    DL.ctx(sizes, protos, recipes, supply, consumers, reach, SCALE)
    blocks, nets, chk = build(sizes, protos, recipes, fnets, lp, log)
    log(f"{len(blocks)} blocks {dict(collections.Counter(b.kind for b in blocks.values()))}; {len(nets)} nets "
        f"({sum(1 for n in nets if n['kind'] == 'belt')} belt, {sum(1 for n in nets if n['kind'] == 'fluid')} fluid)")
    npk = sum(1 for b in blocks.values() if b.kind == 'packer'); nmir = sum(1 for b in blocks.values() if b.kind == 'packer' and 'mirrored' in b.label)
    dl = [b.rep['lane_sim']['min_ratio'] for b in blocks.values() if b.kind == 'dist']
    log(f'packers: {npk} ({nmir} mirrored); lane simulation of {len(dl)} distributors: lowest {min(dl) if dl else None}')
    for w in LANE_WARN: log(f'  LANE WARNING {w}')
    if LANE_WARN: raise SystemExit('lane simulation fails')
    if chk['balance'] or chk['missing'] or chk['double']: raise SystemExit(f"netlist: {chk}")
    if a.netlist_only: return
    W, H, rows = place(blocks, nets, a.side_gap, a.channel, a.corr)
    log(f'placed in {W} x {H} = {W * H} tiles ({time.time() - t0:.0f} s)')
    for r in rows: log(f"  {r['band']}..: rows {r['top']}-{r['bottom']}, width {r['width']}, {r['packers']} packers, {r['handovers']} hand-overs")
    json.dump({b.id: [b.ox, b.oy, b.w, b.h] for b in blocks.values()}, open(a.out + '_place.json', 'w'))
    G = A1.static_grid(blocks, W, H, sizes, protos, recipes)
    for b in blocks.values():
        for (x, y) in b.reserve: G.blk[G.idx(b.ox + x, b.oy + y)] |= 1
    for n in nets:
        for end in (n['src'], n['dst']):
            b = blocks[end[1]]; t = b.access(b.port(end[2]))[0]; i = G.idx(*t)
            if G.blk[i] & 1: raise SystemExit(f"net {n['id']}: access tile {t} of {end[1]} {end[2]} is blocked by {G.ent.get(t)}")
            if G.owner[i] not in (-1, n['id']): raise SystemExit(f"access tile {t} shared by nets {G.owner[i]} and {n['id']}")
            G.owner[i] = n['id']
    for n in nets:                                                     # belts: also keep the tile after the start and before the goal for them,
        if n['kind'] != 'belt' and n['dst'][1] != 'factory': continue  # so that the pipes (routed first) cannot box a port in; the same for the
        ends_ = ((n['src'], 1), (n['dst'], -1)) if n['kind'] == 'belt' else ((n['dst'], -1),)   # tile in front of each factory fluid feed, where
        for end, sg in ends_:                                          # the feeds sit two tiles apart and an earlier pipe could take it
            b = blocks[end[1]]; (x, y), d = b.access(b.port(end[2])); vx, vy = VEC4[D4.index(d)]; t = (x + sg * vx, y + sg * vy)
            if G.inside(*t) and not (G.blk[G.idx(*t)] & 1) and G.owner[G.idx(*t)] == -1: G.owner[G.idx(*t)] = n['id']
    log(f'static grid: {int((G.blk & 1).sum())} blocked tiles ({time.time() - t0:.0f} s)')
    for n in nets:                                                      # belt port access tiles are reserved before any pipe is laid (surface pipes would wall them in)
        if n['kind'] != 'belt': continue
        for side in ('src', 'dst'):
            if n[side][0] == 'block':
                b = blocks[n[side][1]]; (ax, ay), _ = b.access(b.port(n[side][2]))
                if G.owner[G.idx(ax, ay)] in (-1, n['id']): G.owner[G.idx(ax, ay)] = n['id']
    fl, ffail = route_fluids(G, nets, blocks, log)
    log(f'fluids: {len(fl)} of {sum(1 for n in nets if n["kind"] == "fluid")} routed, {len(ffail)} failed ({time.time() - t0:.0f} s)')
    L = A1.lib()
    paths, failed, nover = A1.route_belts(G, nets, blocks, L, log, iters=a.iters, stall_from=a.stall_from)
    log(f'belts: {len(paths)} routed, {len(failed)} failed, {nover} overused ({time.time() - t0:.0f} s)')
    json.dump(dict(W=W, H=H, place={b.id: [b.ox, b.oy] for b in blocks.values()}, fluids={str(k): v for k, v in fl.items()},
                   belts={str(k): v for k, v in paths.items()}, failed=failed, fluid_failed=ffail, overused=nover), open(a.out + '_routes.json', 'w'))
    if failed or nover or ffail: raise SystemExit('routing incomplete')
    finish(a, blocks, nets, fl, paths, G, W, H, rows, sizes, protos, recipes, lp, A, LS, supply, consumers, reach, log, t0)


ORIG_FE = A1.fluid_entities


def fluid_entities(pieces, fluid):
    """A1.fluid_entities plus 'pump' pieces (bob-pump-4 on two tiles, pumping along the travel direction)."""
    es = []
    for kind, (x, y), d in pieces:
        if kind == 'pump':
            vx, vy = VEC4[d]; es.append(dict(name=X.PUMP, position=dict(x=x + .5 + vx * .5, y=y + .5 + vy * .5), direction=D4[d]))
        else: es += ORIG_FE([(kind, (x, y), d)], fluid)
    return es


def segments(ents, sizes, protos):
    """Fluid segments as the game (and connect.py) counts them: pipes and pipes-to-ground joined, pumps and machines split. -> list of
    (span, [entity indices])."""
    from tesi.connect import DIRV
    PT = ('pipe', 'pipe-to-ground', 'infinity-pipe')
    tp = {}
    for i, e in enumerate(ents):
        if protos.get(e['name'], {}).get('_type') in PT: tp[(math.floor(e['position']['x']), math.floor(e['position']['y']))] = i
    par = {i: i for i in tp.values()}
    def f(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    def opens(i, t):
        e = ents[i]
        if protos[e['name']]['_type'] != 'pipe-to-ground': return True
        vx, vy = DIRV[e.get('direction', 0)]; return (math.floor(e['position']['x']) + vx, math.floor(e['position']['y']) + vy) == t
    for t, i in tp.items():
        for vx, vy in DIRV.values():
            u = (t[0] + vx, t[1] + vy); j = tp.get(u)
            if j is not None and opens(i, u) and opens(j, t): par[f(i)] = f(j)
        e = ents[i]
        if protos[e['name']]['_type'] == 'pipe-to-ground':
            ud = (e.get('direction', 0) + 8) % 16; vx, vy = DIRV[ud]
            md = next((c.get('max_underground_distance', 11) for c in protos[e['name']].get('fluid_box', {}).get('pipe_connections', []) if c.get('connection_type') == 'underground'), 11)
            for k in range(1, md + 1):
                j = tp.get((t[0] + vx * k, t[1] + vy * k))
                if j is not None and protos[ents[j]['name']]['_type'] == 'pipe-to-ground' and (ents[j].get('direction', 0) + 8) % 16 == (ud + 8) % 16: par[f(i)] = f(j); break
    g = collections.defaultdict(list)
    for t, i in tp.items(): g[f(i)].append(i)
    out = []
    for k, idx in g.items():
        xs = [math.floor(ents[i]['position']['x']) for i in idx]; ys = [math.floor(ents[i]['position']['y']) for i in idx]
        out.append((max(max(xs) - min(xs) + 1, max(ys) - min(ys) + 1), idx))
    return out


def add_pumps(blocks, nets, fl, paths, G, sizes, protos, log, lim=320, margin=20):
    """Split every fluid segment longer than `lim` tiles: in the longest routed pipe of that segment, put a bob-pump-4 where the travel runs
    straight over two plain pipes, or after a pipe-to-ground exit whose next pair can start two tiles later (tiles free). Repeats until no
    segment is too long or no place is left."""
    byid = {n['id']: n for n in nets}
    def build():
        A1.fluid_entities = fluid_entities
        try: return A1.emit(blocks, nets, fl, paths, [])
        finally: A1.fluid_entities = ORIG_FE
    added = 0
    for it in range(300):
        ents, wires, tags = build()
        occ = set()
        for e in ents: occ.update(ent_tiles(e, sizes))
        def free(t): return G.inside(*t) and t not in occ and not (G.blk[G.idx(*t)] & 1)
        bad = [(sp, idx) for sp, idx in segments(ents, sizes, protos) if sp > lim - margin]
        bad = [(sp, idx) for sp, idx in bad if sp > lim]
        if not bad: return ents, wires, tags, added, []
        sp, idx = max(bad, key=lambda t: t[0])
        nids = collections.Counter(tags[i][1] for i in idx if tags[i][0] == 'net')
        done = False
        for nid, _ in nids.most_common():
            pcs = fl[nid]; n = len(pcs); best = None
            for i in range(n - 1):
                k1, t1, d1 = pcs[i]; k2, t2, d2 = pcs[i + 1]
                prev_ok = i > 0 and pcs[i - 1][2] == d1 and pcs[i - 1][0] in ('pipe', 'exit', 'pump')
                if k1 == 'pipe' and k2 == 'pipe' and d1 == d2 and prev_ok and (t2[0] - t1[0], t2[1] - t1[1]) == VEC4[d1] and i + 2 < n:
                    cand = ('pp', i)
                elif k1 == 'exit' and k2 == 'entrance' and i + 2 < n and pcs[i + 2][0] == 'exit':
                    vx, vy = VEC4[d1]; a = (t1[0] + vx, t1[1] + vy); b = (a[0] + vx, a[1] + vy); c = (b[0] + vx, b[1] + vy)
                    ex = pcs[i + 2][1]; gap = abs(ex[0] - c[0]) + abs(ex[1] - c[1])
                    other = 'V' if d1 in (1, 3) else 'H'                    # c lies in this pipe's own span; it must not lie in a crossing one
                    if not (free(b) and free(c) and gap >= 1 and c not in G.ptg_line['H'] and c not in G.ptg_line['V'] and c not in G.pax[other]): continue
                    cand = ('xe', i)
                else: continue
                score = abs(i - n / 2)
                if best is None or score < best[0]: best = (score, cand)
            if best is None: continue
            how, i = best[1]
            if how == 'pp':
                _, t1, d1 = pcs[i]; pcs[i:i + 2] = [('pump', t1, d1)]
            else:
                _, t1, d1 = pcs[i]; vx, vy = VEC4[d1]; a = (t1[0] + vx, t1[1] + vy); c = (a[0] + 2 * vx, a[1] + 2 * vy)
                pcs[i + 1:i + 2] = [('pump', a, d1), ('entrance', c, d1)]
                for t in (a, (a[0] + vx, a[1] + vy), c): G.blk[G.idx(*t)] |= 1
                G.ptg_line['H' if d1 in (1, 3) else 'V'].add(c)
            added += 1; done = True; break
        if not done:
            return ents, wires, tags, added, [f'segment of {sp} tiles: no place for a pump in nets {list(nids)}']
    ents, wires, tags = build()
    return ents, wires, tags, added, ['too many pump rounds']


def prune_substations(ents, wires, tags, sizes, supply, consumers, reach):
    """add_power puts a bob-substation-4 every 30 tiles, also in empty corridors: drop each one whose supply area holds no consumer, as long as
    the poles stay one network. Entities are renumbered and the pole wires rebuilt."""
    from tesi.wires import wire_poles
    SUB = 'bob-substation-4'
    cons = [e for e in ents if e['name'] in consumers]
    cell = 40; grid = collections.defaultdict(list)
    for e in cons: grid[(int(e['position']['x'] // cell), int(e['position']['y'] // cell))].append(e)
    def useful(p):
        r = supply[SUB]; px, py = p['position']['x'], p['position']['y']
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                for e in grid.get((int(px // cell) + dx, int(py // cell) + dy), []):
                    w, h = sizes[e['name']]
                    if abs(e['position']['x'] - px) < r + w / 2 and abs(e['position']['y'] - py) < r + h / 2: return True
        return False
    poles = [i for i, e in enumerate(ents) if e['name'] in supply]
    def groups(alive):
        pts = [(ents[i]['position']['x'], ents[i]['position']['y'], i) for i in alive]
        par = {i: i for _, _, i in pts}
        def f(x):
            while par[x] != x: par[x] = par[par[x]]; x = par[x]
            return x
        hb = collections.defaultdict(list); c = 36
        for x, y, i in pts: hb[(int(x // c), int(y // c))].append((x, y, i))
        for x, y, i in pts:
            ri = reach.get(ents[i]['name'], 7.5)
            for dx in (-1, 0, 1):
                for dy in (-1, 0, 1):
                    for x2, y2, j in hb.get((int(x // c) + dx, int(y // c) + dy), []):
                        if j > i and (x - x2) ** 2 + (y - y2) ** 2 <= min(ri, reach.get(ents[j]['name'], 7.5)) ** 2 + 1e-6: par[f(i)] = f(j)
        return len({f(i) for _, _, i in pts})
    alive = set(poles); base = groups(alive); removed = 0
    cand = [i for i in poles if ents[i]['name'] == SUB and tags[i][0] == 'power' and not useful(ents[i])]
    while True:                                                         # repeat: a chain of idle substations goes one end at a time
        n0 = removed
        for i in [i for i in cand if i in alive]:
            alive.discard(i)
            if groups(alive) > base: alive.add(i)
            else: removed += 1
        if removed == n0: break
    keep = [i for i in range(len(ents)) if i in alive or ents[i]['name'] not in supply]
    old2new = {i + 1: k + 1 for k, i in enumerate(keep)}
    ents2 = []
    for k, i in enumerate(keep):
        e = dict(ents[i]); e['entity_number'] = k + 1; ents2.append(e)
    tags2 = [tags[i] for i in keep]
    w2 = [[old2new[a], ca, old2new[b], cb] for a, ca, b, cb in wires if a in old2new and b in old2new and ents[a - 1]['name'] not in supply]
    bp = dict(blueprint=dict(entities=ents2)); w2 += wire_poles(bp, reach)
    return ents2, w2, tags2, removed


def finish(a, blocks, nets, fl, paths, G, W, H, rows, sizes, protos, recipes, lp, A, LS, supply, consumers, reach, log, t0):
    from tesi.validate import validate
    from tesi.wires import validate_wires
    from tesi.connect import check, group_rates, rot, DIRV
    from tesi.blueprint import encode
    ents, wires, tags, npump, perr = add_pumps(blocks, nets, fl, paths, G, sizes, protos, log)
    log(f'pumps added in routed pipes: {npump}; {perr}')
    ff = A1.foreign_feeds(ents, tags, sizes, protos, blocks, nets, paths); log(f'foreign feeds: {len(ff)} {ff[:5]}')
    pe = A1.pairing_errors(ents, tags, sizes, protos); log(f'underground pairing: {len(pe)} errors {pe[:5]}')
    f = blocks['factory']
    for x in range(f.ox, f.ox + f.w):                                  # no new substations inside the factory: it has its own grid
        for y in range(f.oy, f.oy + f.h): G.blk[G.idx(x, y)] |= 1
    wires = A1.add_power(ents, wires, tags, sizes, reach, W, H, log, G=G, cover=(supply, consumers))
    ents, wires, tags, npr = prune_substations(ents, wires, tags, sizes, supply, consumers, reach)
    log(f'substations removed (nothing to power, not needed to join networks): {npr}')
    bp = dict(blueprint=dict(item='blueprint', label='tesi v2 final assembly with stage 2: 1.0 robot brain 4 /s from ore, water and crude oil',
                             entities=ents, wires=wires, version=562949954076673))
    log(f'entities {len(ents)}, wires {len(wires)} ({time.time() - t0:.0f} s)')
    e1 = validate(bp, sizes); log(f'validate: {len(e1)} errors {e1[:5]}')
    # carbon is made both in the factory and in stage 2: each side's machines carry that side's demand, not the recipe-wide average
    demand = dict(factory={x['recipe']: x['crafts_per_s'] for x in json.load(open(LS))['recipes']}, stage2={})
    for x in lp['recipes']: demand['stage2'][x['recipe']] = demand['stage2'].get(x['recipe'], 0) + x['crafts_s']
    group = {e['entity_number']: 'factory' if tags[i] == ('block', 'factory') else 'stage2' for i, e in enumerate(ents)}
    mrates = group_rates(ents, protos, recipes, demand, lambda e: group[e['entity_number']])
    r = check(bp, protos, sizes, recipes, strict=True, machine_rates=mrates); log(f"connect: {len(r['errors'])} errors {r['errors'][:5]}; {len(r['warnings'])} warnings")
    wk = collections.Counter()
    import re
    for w in r['warnings']:
        nums = [int(m) for m in re.findall(r'#(\d+)', w)]
        tg = tags[nums[0] - 1] if nums and nums[0] - 1 < len(tags) else ('?',)
        kind = re.sub(r'#\d+', '#N', re.sub(r'\(-?\d+, -?\d+\)', '(T)', re.sub(r'[\d.]+/s', 'R/s', re.sub(r'\d+%', 'P%', w))))
        wk[(kind[:90], tg[0], tg[1].split(':')[0] if tg[0] != 'net' and len(tg) > 1 else 'routed')] += 1
    for k, v in sorted(wk.items(), key=lambda t: -t[1])[:25]: log(f'  {v:5d} {k}')
    e3 = validate_wires(bp, reach); log(f'wires: {e3[:3]}')
    e4 = A1.powered(ents, sizes, supply, consumers); log(f'unpowered consumers: {len(e4)} {e4[:5]}')
    # extraction checks: every drill drops on a belt, every pumpjack and offshore pump outputs into a pipe
    tile = {}
    for i, e in enumerate(ents):
        for t in ent_tiles(e, sizes): tile[t] = e
    e5 = []
    for e in ents:
        x, y, d = e['position']['x'], e['position']['y'], e.get('direction', 0)
        if e['name'] == X.DRILL:
            v = rot([0, -1.85], d); t = (math.floor(x + v[0]), math.floor(y + v[1]))      # vector_to_place_result of bob-mining-drill-4 (all-items.json)
            if tile.get(t, {}).get('name') != BELT: e5.append(f'drill at {x},{y} drops on {tile.get(t, {}).get("name")}')
        elif e['name'] in (X.JACK, X.OFFSHORE):
            if e['name'] == X.JACK:
                pos = [[1, -1], [1, 1], [-1, 1], [-1, -1]][d // 4]; vx, vy = DIRV[d]; t = (math.floor(x + pos[0] + vx), math.floor(y + pos[1] + vy))
            else:
                vx, vy = DIRV[(d + 8) % 16]; t = (math.floor(x + vx), math.floor(y + vy))
            if tile.get(t, {}).get('name') != PIPE: e5.append(f"{e['name']} at {x},{y} outputs into {tile.get(t, {}).get('name')}")
    log(f'extraction checks: {len(e5)} errors {e5[:5]}')
    out, nerr = A1.gate_outputs(a.out, dict(validate=e1, connect=r['errors'], wires=e3, unpowered=e4, pairing=pe, foreign_feeds=ff, extraction=e5, pumps=perr), log)
    json.dump(bp, open(out + '.json', 'w')); open(out + '.txt', 'w').write(encode(bp))
    # what the world needs before the import (blueprint coordinates; add the import offset)
    setup = dict(note='Blueprint coordinates. Create these before the import, then fill every drill with 8 and every pumpjack with 5 ee-super-speed-module '
                      '(a script import does not fill module requests).', resources=[], crude_oil=[], water=[])
    for b in blocks.values():
        m = getattr(b, 'meta', None) or {}
        dx, dy = b.ox - b.mx, b.oy - b.my
        for res in m.get('resources', []):
            if 'area' in res:
                x0, y0, x1, y1 = res['area']; setup['resources'].append(dict(name=res['name'], area=[x0 + dx, y0 + dy, x1 + dx, y1 + dy], amount=res['amount'], block=b.id))
            else: setup['crude_oil'].append(dict(position=[res['position'][0] + dx, res['position'][1] + dy], amount=res['amount'], block=b.id))
        if b.reserve:
            xs = [x for x, _ in b.reserve]; ys = [y for _, y in b.reserve]
            for (x0, y0, x1, y1) in (m.get('water') or []): setup['water'].append(dict(area=[x0 + dx, y0 + dy, x1 + dx, y1 + dy], block=b.id))
    # tiles of the belts that carry coal to the plants: the game start fills them so the plants do not run dry before the first drill coal arrives
    setup['coal_belts'] = sorted({(p[0], p[1]) for n in nets if n['kind'] == 'belt' and n['items'] == ['coal'] for p in paths.get(n['id'], [])})
    json.dump(setup, open(out + '_setup.json', 'w'), indent=1)
    rep = dict(W=W, H=H, rows=rows, entities=len(ents), counts=collections.Counter(e['name'] for e in ents).most_common(), validate_errors=e1,
               connect_errors=r['errors'], connect_warnings=r['warnings'], connect_info=r['info'], wire_errors=e3, unpowered=e4, foreign_feeds=ff,
               pairing_errors=pe, extraction_errors=e5, pump_errors=perr, nets=len(nets), place={b.id: [b.ox, b.oy, b.w, b.h, b.kind] for b in blocks.values()})
    json.dump(rep, open(out + '_report.json', 'w'), indent=1, default=str)
    log(f'done in {time.time() - t0:.0f} s')
    if nerr: raise SystemExit(f'{nerr} mandatory check errors; see {out}_report.json')


if __name__ == '__main__':
    main()
