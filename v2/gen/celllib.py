"""Shared cell builder for the 2x2 bob-electronics-machine-3 (slices 5 to 8).

One block = pair blocks side by side. A pair block is two mirrored machine columns around one or two shared inner belts (A, B).
Every machine has 4 side slots: 2 inner (short inserter from the near inner belt, long inserter from the far one) and 2 outer
(output inserter onto its own output belt O, long inserter from an optional outer input belt C). A belt carries one item on both lanes,
or two items, one per lane ("split" belt), for recipes with more than 3 item inputs.

Pair block tile columns (west half, mirrored for the east half), from the outer edge inwards:
  [trunk, ptg]  only for fluid recipes: vertical pipe trunk and the exit pieces of the pipe-to-ground jumps
  [C]           optional outer input belt (picked by a long inserter over O)
  O             output belt
  slot          outer slots
  M M           the 2x2 machine
  slot          inner slots
  A [B]         shared inner belts
Rows: no fluid: pitch 2 (machines touch). Without C the second outer slot is free and holds the poles; with C every slot is used,
so a pole row is inserted in the middle of every 6 machines. Fluid recipes: pitch 3; the machine port (one input on the north face of the
prototype) is turned into the gap row (west column direction S, east column direction N and shifted down one row), a plain pipe on the port
tile and a pipe-to-ground pair under O and C join it to the trunk. Poles stand in the gap rows of the inner slot column.
All belts run south: inputs enter at the top edge, products leave at the bottom edge. Pipe trunks are fed at their top tile."""
import math

EM3 = 'bob-electronics-machine-3'
BELT, POLE, PIPE, PTG = 'bob-ultimate-transport-belt', 'bob-medium-electric-pole-4', 'pipe', 'pipe-to-ground'
FAST, LFAST, EXP, LEXP = 'fast-inserter', 'long-fast-inserter', 'bob-express-inserter', 'long-bob-express-inserter'
N, E, S, W = 0, 4, 8, 12
PICK = {'fast': 12.4, 'express': 30.4}          # measured items/s picking from a belt (v2 measurements, 2026-12-12)
DROP = {'fast': 12.5, 'express': 26.1}          # measured items/s dropping onto a belt
DERATE = 0.8                                     # use at most 80% of a measured inserter rate
LANE = 37.5                                      # ultimate belt, items/s per lane
OUT_LANE_MAX = 0.8 * LANE                        # slice 3 game test: a lane at 89.6% slowed the last inserter by 12%


def items(spec):
    return [] if spec is None else ([spec] if isinstance(spec, str) else list(spec))


def kind_for(rate, table):
    for k in ('fast', 'express'):
        if rate <= DERATE * table[k] + 1e-9: return k
    return None


class B:
    def __init__(s): s.e = []
    def add(s, name, x, y, **k): s.e.append(dict(entity_number=len(s.e) + 1, name=name, position=dict(x=x, y=y), **k))
    def t(s, name, tx, ty, **k): s.add(name, tx + .5, ty + .5, **k)
    def m2(s, name, tx, ty, **k): s.add(name, tx + 1, ty + 1, **k)


def rows_plain(n):
    """No fluid, no C: machines every 2 rows; poles go into the free outer slot of machine k = 2 mod 6 (and of the last one if its group has none)."""
    ys = [2 * k for k in range(n)]
    pk = [k for k in range(n) if k % 6 == 2]
    g = 6 * (n // 6)
    if n > g and n - 1 < g + 2: pk.append(n - 1)
    return ys, [2 * k + 1 for k in pk], 2 * n


def rows_c(n):
    """No fluid, with C: all slots used, a pole row before machine k = 3 mod 6 and one after the last group if that group has no middle row."""
    ys, poles, y = [], [], 0
    for k in range(n):
        if k % 6 == 3: poles.append(y); y += 1
        ys.append(y); y += 2
    if n % 6 in (1, 2, 3): poles.append(y); y += 1
    return ys, poles, y


def fluid_pole_rows(h):
    """Gap rows (= 2 mod 3) of the west column, 12 apart, until the whole height is in reach (supply +-6.5)."""
    rows, r = [], 5 if h > 5 else 2
    last = max(x for x in range(h) if x % 3 == 2) if h > 2 else 2
    while True:
        rows.append(min(r, last))
        if rows[-1] + 7 >= h: return rows
        r = rows[-1] + 12


def layout(cfg):
    """Column x positions of one pair block."""
    fluid, C, nb = cfg.get('fluid'), cfg.get('C'), 2 if cfg.get('B') else 1
    X, x = {}, 0
    if fluid: X['trunk_w'], X['ptg_w'] = 0, 1; x = 2
    if C: X['C_w'] = x; x += 1
    X['O_w'] = x; x += 1
    X['s_w'], X['m_w'], X['i_w'], X['A'] = x, x + 1, x + 3, x + 4
    if nb == 2: X['B'] = x + 5
    X['i_e'] = x + 4 + nb; X['m_e'] = X['i_e'] + 1; X['s_e'] = X['i_e'] + 3; X['O_e'] = X['s_e'] + 1; x = X['O_e'] + 1
    if C: X['C_e'] = x; x += 1
    if fluid: X['ptg_e'], X['trunk_e'] = x, x + 1; x += 2
    return X, x


def per_machine(cfg, recipes, cps):
    """items/s one machine at full speed takes from each belt and puts out."""
    rc = recipes[cfg['recipe']]
    need = {i['name']: i.get('amount', 1) * cps for i in rc['ingredients']}
    out = [r for r in rc['results'] if r.get('type', 'item') == 'item'][0]
    return need, out['name'], out.get('amount', 1) * cps


def ins_name(kind, long):
    return {('fast', False): FAST, ('fast', True): LFAST, ('express', False): EXP, ('express', True): LEXP}[(kind, long)]


def build_pair(cfg, nw, ne, need, out_rate, H):
    """Entities of one pair block in local tiles (x from 0, rows 0..H-1) and its ports."""
    X, width = layout(cfg)
    fluid, C = cfg.get('fluid'), cfg.get('C')
    b = B(); ports = []
    rate = lambda spec: sum(need[i] for i in items(spec))
    kin = {k: kind_for(rate(cfg.get(k)), PICK) for k in ('A', 'B', 'C') if cfg.get(k)}
    kout = kind_for(out_rate, DROP)
    if None in kin.values() or kout is None: raise ValueError(f"{cfg['recipe']}: one inserter cannot carry {kin} / out {out_rate}")
    for key in ('A', 'B', 'C_w', 'C_e', 'O_w', 'O_e'):
        if key in X:
            for y in range(H): b.t(BELT, X[key], y, direction=S)
    for key in ('A', 'B'):
        if key in X: ports.append(dict(dir='in', kind='belt', x=X[key], y=0, items=items(cfg[key]), belt=key))
    if C:
        for key in ('C_w', 'C_e'): ports.append(dict(dir='in', kind='belt', x=X[key], y=0, items=items(C), belt='C'))
    for key in ('O_w', 'O_e'): ports.append(dict(dir='out', kind='belt', x=X[key], y=H - 1, items=[cfg['out_item']], belt='O'))
    if fluid:
        for key in ('trunk_w', 'trunk_e'):
            for y in range(H): b.t(PIPE, X[key], y)
            ports.append(dict(dir='in', kind='pipe', x=X[key], y=0, items=[fluid], belt='trunk'))
    nb = 2 if 'B' in X else 1
    cols = []
    for side, n in ((+1, nw), (-1, ne)):          # side +1: west column (inner side east), -1: east column
        if n == 0: continue
        sx, mx, ix = (X['s_w'], X['m_w'], X['i_w']) if side > 0 else (X['s_e'], X['m_e'], X['i_e'])
        near_in, far_in = (('A', 'B') if side > 0 else ('B', 'A')) if nb == 2 else ('A', None)
        if fluid:
            ys = [3 * k + (0 if side > 0 else 1) for k in range(n)]; prow = []
        elif C:
            ys, prow, _ = rows_c(n)
        else:
            ys, prow, _ = rows_plain(n)
        d_in = E if side > 0 else W                                  # inner inserters pick from the inner side
        for k, y0 in enumerate(ys):
            mk = dict(recipe=cfg['recipe'])
            if fluid: mk['direction'] = S if side > 0 else N
            b.m2(EM3, mx, y0, **mk)
            # inner slots: near belt short, far belt long
            b.t(ins_name(kin[near_in], False), ix, y0, direction=d_in)
            if far_in: b.t(ins_name(kin[far_in], True), ix, y0 + 1, direction=d_in)
            # outer slots: product onto O (alternate far / near lane), C by a long inserter over O
            ko = dict(direction=E if side > 0 else W)                # picks from the machine (inner side of the slot)
            if k % 2 == 1: ko.update(pickup_position=[side * 1, 0], drop_position=[-side * .8, 0])
            b.t(ins_name(kout, False), sx, y0, **ko)
            if C: b.t(ins_name(kin['C'], True), sx, y0 + 1, direction=W if side > 0 else E)
            if fluid:
                if side > 0:                                           # port under the machine's west tile, jump west under O and C
                    b.t(PIPE, mx, y0 + 2); b.t(PTG, sx, y0 + 2, direction=E); b.t(PTG, X['ptg_w'], y0 + 2, direction=W)
                else:                                                  # port above the machine's east tile, jump east
                    b.t(PIPE, mx + 1, y0 - 1); b.t(PTG, sx, y0 - 1, direction=W); b.t(PTG, X['ptg_e'], y0 - 1, direction=E)
        if not fluid:
            if C:
                if side > 0:
                    for r in prow: b.t(POLE, X['i_w'], r)
            else:
                for r in prow: b.t(POLE, sx, r)
        cols.append(dict(side=side, n=n, ys=ys))
    if fluid:
        for r in fluid_pole_rows(H):
            b.t(POLE, X['i_w'], r); b.t(POLE, X['ptg_e'], r)
    if C and nw == 0:                                                  # only an east column: its pole rows are not placed above
        _, prow, _ = rows_c(ne)
        for r in prow: b.t(POLE, X['i_e'], r)
    return b, ports, width


def pair_height(cfg, n):
    if n == 0: return 0
    if cfg.get('fluid'): return 3 * n
    if cfg.get('C'): return rows_c(n)[2]
    return 2 * n


def build_block(cfg, recipes, cps):
    need, out_item, out_rate = per_machine(cfg, recipes, cps)
    cfg = dict(cfg, out_item=out_item)
    H = max(pair_height(cfg, max(nw, ne)) for nw, ne in cfg['pairs'])
    blk = B(); ports = []; x0 = 0
    for nw, ne in cfg['pairs']:
        b, pp, w = build_pair(cfg, nw, ne, need, out_rate, H)
        for e in b.e:
            e['position']['x'] += x0; blk.e.append(e)
        for p in pp:
            p = dict(p, x=p['x'] + x0, column_machines=None); ports.append(p)
        x0 += w
    for i, e in enumerate(blk.e): e['entity_number'] = i + 1
    return blk.e, ports, need, out_item, out_rate, H, x0


def flows(cfg, need, out_rate, ports):
    """Per belt and lane loads at full machine speed, and the checks: input belt <= 75 /s, split lane <= 37.5, output lane <= 30 (80%), inserters <= 80% of measured."""
    X, width = layout(cfg)
    rows, errs = [], []
    for p, (nw, ne) in enumerate(cfg['pairs']):
        for key in ('A', 'B'):
            if not cfg.get(key): continue
            its = items(cfg[key]); n = nw + ne
            load = {i: n * need[i] for i in its}
            rows.append(dict(pair=p, belt=key, items=its, machines=n, load=load))
        for n in (nw, ne):
            if n == 0: continue
            if cfg.get('C'):
                its = items(cfg['C']); rows.append(dict(pair=p, belt='C', items=its, machines=n, load={i: n * need[i] for i in its}))
            far, near = math.ceil(n / 2) * out_rate, (n // 2) * out_rate
            rows.append(dict(pair=p, belt='O', items=[cfg['out_item']], machines=n, load={'far lane': far, 'near lane': near}))
    for r in rows:
        if r['belt'] == 'O':
            for ln, v in r['load'].items():
                if v > OUT_LANE_MAX + 1e-6: errs.append(f"pair {r['pair']} output {ln} {v:.1f} /s > {OUT_LANE_MAX:.0f} (80% of a lane)")
        elif len(r['items']) == 1:
            v = sum(r['load'].values())
            if v > 2 * LANE + 1e-6: errs.append(f"pair {r['pair']} belt {r['belt']} {r['items'][0]} {v:.1f} /s > 75")
        else:
            for i, v in r['load'].items():
                if v > LANE + 1e-6: errs.append(f"pair {r['pair']} belt {r['belt']} lane {i} {v:.1f} /s > 37.5")
    return rows, errs


def fluid_feed_check(ents, feeds, protos, recipes):
    """Independent of connect.py: every fluid port of every machine is on the pipe network of a feed tile of its own fluid, and no network reaches
    two fluids. Pipes join on all four sides, a pipe-to-ground only through its surface side and through its partner (nearest piece facing back)."""
    from tesi.connect import rot, DIRV
    pipes = {(math.floor(e['position']['x']), math.floor(e['position']['y'])): e for e in ents if e['name'] in (PIPE, PTG)}
    par = {t: t for t in pipes}
    def f(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    def opens(e, d): return e['name'] == PIPE or e.get('direction', 0) == d
    for (x, y), e in pipes.items():
        for d, (vx, vy) in DIRV.items():
            n = pipes.get((x + vx, y + vy))
            if n is not None and opens(e, d) and opens(n, (d + 8) % 16): par[f((x, y))] = f((x + vx, y + vy))
        if e['name'] == PTG:
            ud = (e.get('direction', 0) + 8) % 16; vx, vy = DIRV[ud]
            for k in range(1, 12):
                o = pipes.get((x + vx * k, y + vy * k))
                if o is not None and o['name'] == PTG:
                    if o.get('direction', 0) == ud: par[f((x, y))] = f((x + vx * k, y + vy * k))
                    break
    errs, feed_of = [], {}
    for (tx, ty), fl in feeds:
        if (tx, ty) not in pipes: errs.append(f'feed tile ({tx},{ty}) for {fl} has no pipe'); continue
        r = f((tx, ty))
        if r in feed_of and feed_of[r] != fl: errs.append(f'one pipe network reaches both {feed_of[r]} and {fl}')
        feed_of[r] = fl
    nports = 0
    for e in ents:
        p = protos.get(e['name'], {})
        if 'crafting_speed' not in p or not p.get('fluid_boxes') or not e.get('recipe'): continue
        rc = recipes[e['recipe']]; fi = [x['name'] for x in rc['ingredients'] if x.get('type') == 'fluid']; ci = 0; d = e.get('direction', 0)
        for fb in p['fluid_boxes']:
            if fb.get('production_type') != 'input': continue
            fl = fi[ci] if ci < len(fi) else None; ci += 1
            if fl is None: continue
            for pc in fb.get('pipe_connections', []):
                lp = rot(pc['position'], d); vx, vy = DIRV[(pc['direction'] + d) % 16]
                tl = (math.floor(e['position']['x'] + lp[0] + vx), math.floor(e['position']['y'] + lp[1] + vy)); nports += 1
                pe = pipes.get(tl)
                if pe is None: errs.append(f"{e['name']} at {tl}: {fl} port has no pipe"); continue
                if not opens(pe, ((pc['direction'] + d) % 16 + 8) % 16): errs.append(f"port tile {tl} ({fl}): pipe-to-ground faces away from the machine"); continue
                if feed_of.get(f(tl)) != fl: errs.append(f"{e['name']} at {tl}: {fl} port is not on the {fl} trunk (reaches {feed_of.get(f(tl))})")
    return errs, nports


def bbox(ents, sizes):
    xs = [x for e in ents for x in (e['position']['x'] - sizes[e['name']][0] / 2, e['position']['x'] + sizes[e['name']][0] / 2)]
    ys = [y for e in ents for y in (e['position']['y'] - sizes[e['name']][1] / 2, e['position']['y'] + sizes[e['name']][1] / 2)]
    return min(xs), min(ys), max(xs), max(ys)


def pack(ents, label):
    for i, e in enumerate(ents): e['entity_number'] = i + 1
    return {'blueprint': {'item': 'blueprint', 'label': label, 'entities': ents, 'version': 562949954076673}}


def slot_check(ents, ports, protos, recipes, cps, sizes=None):
    """Independent of the builders: follow every inserter's pickup and drop tile. Each machine must get every item ingredient from an input belt that
    carries it or by direct insertion from a machine that makes it; every inserter must stay within 80% of its measured rate for what it carries (shared
    equally when several inserters of one machine bring the same item); every machine must put its product on an output belt or into another machine.
    cps: crafts/s per machine at full speed for each recipe. Works for any crafting machine size when `sizes` is given (default: 2x2 cells)."""
    from tesi.connect import rot
    col = {}
    for p in ports:
        if p['kind'] == 'belt': col[math.floor(p['x'])] = ('out' if p['dir'] == 'out' else 'in', p['items'])
    cells = {}
    for e in ents:
        if e.get('recipe') and 'crafting_speed' in protos.get(e['name'], {}):
            w, h = sizes[e['name']] if sizes else (2, 2)
            x0, y0 = math.floor(e['position']['x'] - w / 2 + 1e-6), math.floor(e['position']['y'] - h / 2 + 1e-6)
            for dx in range(w):
                for dy in range(h): cells[(x0 + dx, y0 + dy)] = e
    belts = {(math.floor(e['position']['x']), math.floor(e['position']['y'])) for e in ents if e['name'] == BELT}
    prod = lambda m: [r for r in recipes[m['recipe']]['results'] if r.get('type', 'item') == 'item'][0]['name']
    feeds, outs, errs = {}, {}, []
    for e in ents:
        p = protos.get(e['name'], {})
        if p.get('type') != 'inserter': continue
        d = e.get('direction', 0); x, y = e['position']['x'], e['position']['y']
        pu = e.get('pickup_position') or rot(p['pickup_position'], d); dr = e.get('drop_position') or rot(p['insert_position'], d)
        pt = (math.floor(x + pu[0]), math.floor(y + pu[1])); dt = (math.floor(x + dr[0]), math.floor(y + dr[1]))
        kind = 'express' if 'express' in e['name'] else 'fast'
        if pt in belts and dt in cells:
            c = col.get(pt[0])
            if not c or c[0] != 'in': errs.append(f"{e['name']} at {pt}: picks from a belt that is not an input belt"); continue
            feeds.setdefault(id(cells[dt]), []).append((e, kind, c[1], 'belt'))
        elif pt in cells and dt in belts:
            c = col.get(dt[0])
            if not c or c[0] != 'out': errs.append(f"{e['name']} at {dt}: drops the product on a belt that is not an output belt"); continue
            outs.setdefault(id(cells[pt]), []).append((e, kind, 'belt'))
        elif pt in cells and dt in cells:
            feeds.setdefault(id(cells[dt]), []).append((e, kind, [prod(cells[pt])], 'machine')); outs.setdefault(id(cells[pt]), []).append((e, kind, 'machine'))
        else: errs.append(f"{e['name']} at ({x},{y}): pickup {pt} / drop {dt} is not belt to machine, machine to belt or machine to machine")
    for e in {id(v): v for v in cells.values()}.values():
        rc = recipes[e['recipe']]; c = cps[e['recipe']]
        need = {i['name']: i.get('amount', 1) * c for i in rc['ingredients'] if i.get('type', 'item') == 'item'}
        fs = feeds.get(id(e), [])
        for it in need:
            if not any(it in (its or []) for _, _, its, _ in fs): errs.append(f"{e['recipe']} machine at {e['position']}: no inserter brings {it}")
        for ins, kind, its, src in fs:
            load = sum(need.get(i, 0) / max(1, sum(1 for _, _, o, _ in fs if i in (o or []))) for i in (its or []))
            lim = DERATE * (PICK[kind] if src == 'belt' else {'fast': 17.8, 'express': 52.9}[kind])
            if load > lim + 1e-6: errs.append(f"{ins['name']} at {ins['position']}: carries {load:.1f}/s > 80% of its measured rate")
        outl = [r for r in (rc.get('results') or []) if r.get('type', 'item') == 'item']
        if not outl: continue                                            # fluid-only results (stage 2): nothing to put on a belt
        out = outl[0]; orate = out.get('amount', 1) * c
        os_ = outs.get(id(e), [])
        if not os_: errs.append(f"{e['recipe']} machine at {e['position']}: no output inserter")
        nb = sum(1 for o in os_ if o[2] == 'belt')
        for ins, kind, dst in os_:
            if dst == 'belt' and orate / max(1, len(os_)) > DERATE * DROP[kind] + 1e-6: errs.append(f"{ins['name']} at {ins['position']}: puts out {orate / len(os_):.1f}/s > 80% of {DROP[kind]}")
    return errs
