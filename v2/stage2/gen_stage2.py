#!/usr/bin/env python3
"""Stage 2 processing blocks (offline): one block per recipe of the linear program (v2/extraction/lp.json), built from generic machine
columns (cells.py) or, for item-only smelting, mirrored column pairs around one shared input belt (the slice 4 belt cell).
Every block runs its belts south (inputs at the top, outputs at the bottom); fluid trunks are fed at their top tile (inputs) and give at
their bottom tile (outputs). Machines per block = the linear program's count, split into columns of at most --max-rows tiles and within
the belt limits (input belt 75 /s, two-item lanes 37.5 /s, output lanes 30 /s = 80%).
Checks per block: tesi.validate (collisions), power cover and wires, tesi.connect, a fluid check of every input AND output port
(fluid_check below), inserter slots (celllib.slot_check). Outputs in v2/stage2/blocks/: <block>.json/.txt, stage2_report.json, stage2_kpi.md.
Usage (from v2/stage2): gen_stage2.py --all-items ../../data/all-items.json --merged ../merged.json --tesi-path ../../agent [--only copper-plate]"""
import argparse, json, math, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--all-items', required=True); ap.add_argument('--merged', required=True)
ap.add_argument('--tesi-path', required=True); ap.add_argument('--lp', default='../extraction/lp.json'); ap.add_argument('--only', default='')
ap.add_argument('--max-rows', type=int, default=72); a = ap.parse_args()
sys.path.insert(0, a.tesi_path); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'gen'))
from tesi.validate import load_sizes, validate, load_power, validate_power
from tesi.blueprint import encode
from tesi.connect import check, load_protos, rot, DIRV
from tesi.wires import load_wire_reach, wire_poles, validate_wires
import celllib as CL
import cells as C

FURN = 'bob-electric-chemical-mixing-furnace-2'
LANE, OUT_LANE = 37.5, 30.0
# direction per machine: fluid connections must face sideways (see cells.py)
DIR = {'bob-chemical-plant-4': C.E, 'bob-electrolyser-5': C.E, 'bob-oil-refinery-4': C.E, FURN: C.E, 'bob-distillery-5': C.E,
       'bob-air-pump-4': C.E, 'bob-void-pump': C.E}


def amt(x):
    v = x.get('amount')
    if v is None: v = (x.get('amount_min', 0) + x.get('amount_max', 0)) / 2
    return v * x.get('probability', 1)


def split_columns(n, per_col_max):
    k = math.ceil(n / per_col_max); base, extra = divmod(n, k)
    return [base + (1 if i < extra else 0) for i in range(k)]


def item_limits(rc, cps, mh):
    """Most machines one column (or one pair side) may hold: belts and lanes at full machine speed, and --max-rows."""
    lim = a.max_rows // mh
    ins = [x for x in rc['ingredients'] if x.get('type', 'item') == 'item']
    outs = [x for x in (rc.get('results') or []) if x.get('type', 'item') == 'item'][:1]
    if len(ins) == 1: lim = min(lim, int(2 * LANE / (amt(ins[0]) * cps)))
    for i in (ins if len(ins) == 2 else [ins[0], ins[2]] if len(ins) == 3 else []): lim = min(lim, int(LANE / (amt(i) * cps)))
    if len(ins) == 3: lim = min(lim, int(2 * LANE / (amt(ins[1]) * cps)))
    for o in outs: lim = min(lim, 2 * int(OUT_LANE / (amt(o) * cps)))       # far and near lane alternate
    return max(1, lim)


def fluid_check(ents, ports, protos, recipes):
    """Every used fluid connection (input and output) of every machine is on the pipe network of a trunk port of its own fluid, and no network
    reaches two fluids. Same joining rules as celllib.fluid_feed_check (first pipe-to-ground met in line is the partner)."""
    pipes = {(math.floor(e['position']['x']), math.floor(e['position']['y'])): e for e in ents if e['name'] in (C.PIPE, C.PTG)}
    par = {t: t for t in pipes}
    def f(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    def opens(e, d): return e['name'] == C.PIPE or e.get('direction', 0) == d
    for (x, y), e in pipes.items():
        for d, (vx, vy) in DIRV.items():
            n = pipes.get((x + vx, y + vy))
            if n is not None and opens(e, d) and opens(n, (d + 8) % 16): par[f((x, y))] = f((x + vx, y + vy))
        if e['name'] == C.PTG:
            ud = (e.get('direction', 0) + 8) % 16; vx, vy = DIRV[ud]
            for k in range(1, C.PTG_GAP + 2):
                o = pipes.get((x + vx * k, y + vy * k))
                if o is not None and o['name'] == C.PTG:
                    if o.get('direction', 0) == ud: par[f((x, y))] = f((x + vx * k, y + vy * k))
                    break
    errs, net_fluid = [], {}
    for p in ports:
        if p['kind'] != 'pipe': continue
        t = (p['x'], p['y'])
        if t not in pipes: errs.append(f"fluid port {t} {p['items']} has no pipe"); continue
        r = f(t)
        if r in net_fluid and net_fluid[r] != p['items'][0]: errs.append(f"one pipe network reaches both {net_fluid[r]} and {p['items'][0]}")
        net_fluid[r] = p['items'][0]
    n = 0
    for e in ents:
        pr = protos.get(e['name'], {})
        if not e.get('recipe') or not pr.get('fluid_boxes'): continue
        rc = recipes[e['recipe']]; d = e.get('direction', 0)
        lists = {'input': [x['name'] for x in rc['ingredients'] if x.get('type') == 'fluid'],
                 'output': [x['name'] for x in (rc.get('results') or []) if x.get('type') == 'fluid']}
        idx = {'input': 0, 'output': 0}
        for fb in pr['fluid_boxes']:
            pt = fb.get('production_type')
            if pt not in idx: continue
            fl = lists[pt][idx[pt]] if idx[pt] < len(lists[pt]) else None; idx[pt] += 1
            if fl is None: continue
            for pc in fb.get('pipe_connections', []):
                lp = rot(pc['position'], d); fd = (pc['direction'] + d) % 16; vx, vy = DIRV[fd]
                tl = (math.floor(e['position']['x'] + lp[0] + vx), math.floor(e['position']['y'] + lp[1] + vy)); n += 1
                pe = pipes.get(tl)
                if pe is None: errs.append(f"{e['name']} {e['recipe']} at {tl}: {fl} port has no pipe"); continue
                if not opens(pe, (fd + 8) % 16): errs.append(f'port tile {tl} ({fl}): pipe faces away from the machine'); continue
                if net_fluid.get(f(tl)) != fl: errs.append(f"{e['name']} at {tl}: {fl} port is not on a {fl} trunk (reaches {net_fluid.get(f(tl))})")
    return errs, n


def smelt_pairs(proto, recipe, cols, H, add, two_belt=False):
    """Item-only recipe: mirrored column pairs (slice 4 belt cell): O | ins | M | ins | input belt | ins | M | ins | O; width 3 + 2 * machine width + 4."""
    mw, mh = proto['_size']; g = 1 if two_belt else 0; width = 2 * mw + 7 + g; ports = []; x0 = 0
    rc = recipe; its = [x['name'] for x in rc['ingredients'] if x.get('type', 'item') == 'item']; out = [x['name'] for x in rc['results'] if x.get('type', 'item') == 'item'][0]
    pairs = [(cols[i], cols[i + 1] if i + 1 < len(cols) else 0) for i in range(0, len(cols), 2)]
    occupied = set()
    for nw, ne in pairs:
        hp = mh * max(nw, ne)
        oW, iW, mW, iC, bC = x0, x0 + 1, x0 + 2, x0 + 2 + mw, x0 + 3 + mw
        iE, mE, iE2, oE = x0 + 4 + mw + g, x0 + 5 + mw + g, x0 + 5 + 2 * mw + g, x0 + 6 + 2 * mw + g
        for bx, io, it, nm_ in ((oW, 'out', [out], nw), (bC, 'in', its, nw if two_belt else nw + ne), *(((bC + 1, 'in', its, ne),) if two_belt else ()), (oE, 'out', [out], ne)):
            if io == 'out' and bx == oE and ne == 0: continue
            for y in range(H): add(C.BELT, bx + .5, y + .5, direction=C.S); occupied.add((bx, y))
            ports.append(dict(dir=io, kind='belt', x=bx, y=0 if io == 'in' else H - 1, items=it, machines=nm_))
        for n, mx, ii, io_, side in ((nw, mW, iC, iW, -1), (ne, mE, iE, iE2, +1)):  # (two_belt: the east inserters pick from the second belt, bC + 1)
            for k in range(n):
                top = k * mh
                add(proto['name'], mx + mw / 2, top + mh / 2, recipe=rc['name'], direction=C.E if side < 0 else C.W)
                for t in range(mw):
                    for u in range(mh): occupied.add((mx + t, top + u))
                # input inserter between the machine and the centre belt (picks from the belt): direction = pickup side
                add(C.FAST, ii + .5, top + .5, direction=C.E if side < 0 else C.W); occupied.add((ii, top))
                # output inserter on the outer side (picks from the machine), far / near lane alternating
                kw = dict(direction=C.E if side < 0 else C.W)
                if k % 2 == 1:
                    v = -1 if side < 0 else 1                      # belt side: west for the west column
                    kw.update(pickup_position=[-v, 0], drop_position=[v * .8, 0])
                add(C.FAST, io_ + .5, top + 1 + .5, **kw); occupied.add((io_, top + 1))
        x0 += width
    return ports, occupied, x0


UGB = 'bob-ultimate-underground-belt'


def headerize(ports, H, width, add):
    """One port per fluid and side: a header row per fluid above the block (inputs) or below it (outputs), every trunk of that fluid joined to
    it (a plain pipe for the nearest header, a pipe-to-ground pair under the nearer headers for the others), the header's own port reached
    the same way; belts of that side pass under the headers with an underground pair. Headers sit on every other row, so no two touch."""
    out = []
    for top in (True, False):
        sp = [p for p in ports if (p['dir'] == 'in') == top]
        fl = {}
        for p in sp:
            if p['kind'] == 'pipe': fl.setdefault(p['items'][0], []).append(p)
        if not any(len(v) > 1 for v in fl.values()): out += sp; continue
        order = sorted(fl, key=lambda f: sum(p['x'] for p in fl[f]) / len(fl[f]))
        K = len(order); sg = -1 if top else 1; base = -1 if top else H
        row = lambda i: base + sg * (1 + 2 * i); edge = base + sg * 2 * K
        if 2 * K - 1 > C.PTG_GAP: raise ValueError(f'{K} fluids on one side: pipe-to-ground gap {2 * K - 1} > {C.PTG_GAP}')
        cols = {p['x'] for p in sp}; taken = set()
        toward, away = (C.S, C.N) if top else (C.N, C.S)               # surface toward the block / away from it
        for i, f in enumerate(order):
            yi = row(i); xs = [p['x'] for p in fl[f]]
            if i == K - 1: xp = sorted(xs)[len(xs) // 2]
            else:
                mid = sum(xs) / len(xs)
                xp = min((x for x in range(-1, width + 1) if x not in cols and x not in taken), key=lambda x: (abs(x - mid), x))
            taken.add(xp)
            for x in xs:
                if i == 0: add(C.PIPE, x + .5, base + .5)
                else: add(C.PTG, x + .5, base + .5, direction=toward); add(C.PTG, x + .5, yi - sg + .5, direction=away)
            for x in range(min(xs + [xp]), max(xs + [xp]) + 1): add(C.PIPE, x + .5, yi + .5)
            if i == K - 1: add(C.PIPE, xp + .5, edge + .5)
            else: add(C.PTG, xp + .5, yi + sg + .5, direction=toward); add(C.PTG, xp + .5, edge + .5, direction=away)
            q = dict(fl[f][0]); q['x'] = xp; q['y'] = edge; q['machines'] = sum(p['machines'] for p in fl[f]); out.append(q)
        for p in sp:
            if p['kind'] != 'belt': continue
            x = p['x']
            if top: add(UGB, x + .5, base + .5, direction=C.S, type='output'); add(UGB, x + .5, edge + .5, direction=C.S, type='input')
            else: add(UGB, x + .5, base + .5, direction=C.S, type='input'); add(UGB, x + .5, edge + .5, direction=C.S, type='output')
            q = dict(p); q['y'] = edge; out.append(q)
    return out


def build_block(name, cfg, protos, recipes, sizes):
    ents = []
    def add(nm, x, y, **k): ents.append(dict(entity_number=len(ents) + 1, name=nm, position=dict(x=x, y=y), **k))
    proto = dict(protos[cfg['machine']], name=cfg['machine'], _size=sizes[cfg['machine']]); rc = dict(recipes[cfg['recipe']], name=cfg['recipe'])
    mh = proto['_size'][1]; H = mh * max(cfg['cols']); ports = []; occupied = set()
    if cfg.get('mode') == 'pairs':
        ports, occupied, width = smelt_pairs(proto, rc, cfg['cols'], H, add, two_belt=cfg.get('two_belt', False))
        mcols = []
        x = 0
        for i in range(0, len(cfg['cols']), 2):
            gg = 1 if cfg.get('two_belt') else 0
            mcols += [(x + 2, proto['_size'][0]), (x + 5 + proto['_size'][0] + gg, proto['_size'][0])]; x += 2 * proto['_size'][0] + 7 + gg
    else:
        x0 = 0; mcols = []
        for i, n in enumerate(cfg['cols']):
            plan = C.column(proto, rc, n, cfg['d'], in_side=cfg.get('in_side'), cps=cfg['cps'])
            pp, occ, mx = C.build_column(plan, x0, add)
            for p in pp:                                           # outputs leave at the block bottom: extend shorter columns' belts and output trunks
                if p['dir'] == 'out' and p['y'] < H - 1:
                    nm = C.BELT if p['kind'] == 'belt' else C.PIPE
                    for y in range(p['y'] + 1, H):
                        add(nm, p['x'] + .5, y + .5, **({'direction': C.S} if nm == C.BELT else {})); occ.add((p['x'], y))
                    p['y'] = H - 1
            for t in range(plan['mw']):
                for k in range(n * plan['mh']): occ.add((mx + t, k))
            ports += pp; occupied |= occ; mcols.append((mx, plan['mw'])); x0 += plan['width'] + 1      # one spacer column between columns
        width = x0 - 1
        if cfg.get('headers', True): ports = headerize(ports, H, width, add)
    # poles: per machine column, on free tiles nearest to it, then repair cover and wire links
    for mx, mw in mcols:
        C.place_poles(add, occupied, max(0, mx - 6), mx + mw + 7, H, mx, mw)
    power_fix(ents, add, sizes, H)
    return ents, ports, H, width


def power_fix(ents, add, sizes, H, sup=6.5, reach=15.0):
    """Add medium poles until every powered entity touches a supply area and all poles form one wire network."""
    occ = set()
    for e in ents:
        w, h = sizes[e['name']]; x0, y0 = math.floor(e['position']['x'] - w / 2 + 1e-6), math.floor(e['position']['y'] - h / 2 + 1e-6)
        for i in range(w):
            for j in range(h): occ.add((x0 + i, y0 + j))
    xs = [t[0] for t in occ]; X0, X1 = min(xs) - 1, max(xs) + 2
    def free_near(cx, cy, rmax=8):
        best = None
        for r in range(0, rmax + 1):
            for dx in range(-r, r + 1):
                for dy in range(-r, r + 1):
                    if max(abs(dx), abs(dy)) != r: continue
                    t = (math.floor(cx) + dx, math.floor(cy) + dy)
                    if X0 <= t[0] < X1 and 0 <= t[1] < H and t not in occ:
                        dd = (t[0] + .5 - cx) ** 2 + (t[1] + .5 - cy) ** 2
                        if best is None or dd < best[0]: best = (dd, t)
            if best: return best[1]
        return None
    def put(t): add(C.POLE, t[0] + .5, t[1] + .5); occ.add(t)
    poles = lambda: [(e['position']['x'], e['position']['y']) for e in ents if e['name'] == C.POLE]
    needs = [e for e in ents if e['name'] not in (C.POLE, C.BELT, C.PIPE, C.PTG)]
    for e in needs:
        w, h = sizes[e['name']]; ex, ey = e['position']['x'], e['position']['y']
        if any(abs(px - ex) < sup + w / 2 and abs(py - ey) < sup + h / 2 for px, py in poles()): continue
        t = free_near(ex, ey)
        if t is None: raise ValueError(f"no free tile for a pole near {e['name']} at {ex},{ey}")
        put(t)
    for _ in range(200):
        ps = poles(); par = list(range(len(ps)))
        def f(i):
            while par[i] != i: par[i] = par[par[i]]; i = par[i]
            return i
        for i in range(len(ps)):
            for j in range(i + 1, len(ps)):
                if (ps[i][0] - ps[j][0]) ** 2 + (ps[i][1] - ps[j][1]) ** 2 <= reach ** 2: par[f(i)] = f(j)
        comps = {f(i) for i in range(len(ps))}
        if len(comps) <= 1: return
        r0 = f(0); best = None
        for i in range(len(ps)):
            if f(i) != r0: continue
            for j in range(len(ps)):
                if f(j) == r0: continue
                dd = (ps[i][0] - ps[j][0]) ** 2 + (ps[i][1] - ps[j][1]) ** 2
                if best is None or dd < best[0]: best = (dd, ps[i], ps[j])
        _, pa, pb = best; L = math.sqrt(best[0]); k = max(1, math.ceil(L / (reach - 1)) - 1)
        for s_ in range(1, k + 1):
            t = free_near(pa[0] + (pb[0] - pa[0]) * s_ / (k + 1), pa[1] + (pb[1] - pa[1]) * s_ / (k + 1))
            if t is None: raise ValueError('no free tile to link two pole networks')
            put(t)
    raise ValueError('pole networks could not be joined')


def main():
    sizes = load_sizes(a.all_items); protos, recipes = load_protos(a.merged)
    for rc in recipes.values():                                   # empty lists come out of the dump as {} (e.g. bob-liquid-air has no ingredients)
        for k in ('ingredients', 'results'):
            if isinstance(rc.get(k), dict): rc[k] = list(rc[k].values())
    supply, consumers = load_power(a.all_items); reach = load_wire_reach(a.all_items)
    lp = json.load(open(a.lp))
    extra = dict(json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'design.json')))['extra_machines'])   # part of the design
    for r in lp['recipes']: r['n'] += extra.pop(r['recipe'], 0)
    if extra: raise SystemExit(f'design.json: extra_machines for recipes that are not in the program: {sorted(extra)}')
    for kv in filter(None, os.environ.get('EXTRA_MACHINES', '').split(',')):         # EXTRA_MACHINES=recipe:k,... adds k more, for experiments
        k_, v_ = kv.rsplit(':', 1)
        for r in lp['recipes']:
            if r['recipe'] == k_: r['n'] += int(v_)
    out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'blocks'); os.makedirs(out_dir, exist_ok=True)
    report = {}; total_m = 0
    for r in lp['recipes']:
        name = r['recipe']
        if a.only and name not in a.only.split(','): continue
        m = r['machine']; rc = recipes[name]; cps = protos[m]['crafting_speed'] / rc.get('energy_required', .5)
        mh = sizes[m][1]
        fluids = any(x.get('type') == 'fluid' for x in rc['ingredients'] + (rc.get('results') or []))
        lim = item_limits(rc, cps, mh)
        mode = 'pairs' if not fluids and m == FURN else 'columns'
        cols = split_columns(r['n'], lim)
        if mode == 'pairs' and len(cols) % 2: cols = split_columns(r['n'], lim) if len(cols) == 1 else split_columns(r['n'], math.ceil(r['n'] / (len(cols) + 1)))
        cfg = dict(recipe=name, machine=m, d=DIR[m], cols=cols, mode=mode, cps=cps,
                   two_belt=mode == 'pairs' and sum(1 for x in rc['ingredients'] if x.get('type', 'item') == 'item') >= 2)   # two-item recipes: one input belt per side (run 3: alumina's single shared belt gave 0.586)
        try:
            ents, ports, H, width = build_block(name, cfg, protos, recipes, sizes)
        except ValueError as ex:
            print(f'{name:40s} FAILED: {ex}'); report[name] = dict(error=str(ex)); continue
        bp = CL.pack(ents, f'tesi v2 stage 2 {name}')
        bp['blueprint']['wires'] = wire_poles(bp, reach)
        e1 = validate(bp, sizes); e2 = validate_power(bp, sizes, supply, consumers, substation=C.POLE) + validate_wires(bp, reach)
        rcheck = check(bp, protos, sizes, recipes, {name: cps})
        ff, nfp = fluid_check(bp['blueprint']['entities'], ports, protos, recipes)
        sc = CL.slot_check(bp['blueprint']['entities'], ports, protos, recipes, {name: cps}, sizes=sizes) if any(p['kind'] == 'belt' for p in ports) else []
        x0, y0, x1, y1 = CL.bbox(bp['blueprint']['entities'], sizes); w, h = round(x1 - x0), round(y1 - y0)
        n = sum(cfg['cols']); total_m += n
        per = r['crafts_s'] / n                                    # crafts/s per machine at the need rate (the program's demand, 1.05 robot brains/s)
        for p in ports:                                            # items or fluid per second through each port: at the need rate and at full speed
            lst = rc['ingredients'] if p['dir'] == 'in' else rc['results']
            p['rate'] = {x['name']: round(p['machines'] * per * amt(x), 3) for x in lst if x['name'] in p['items']}
            p['cap'] = {x['name']: round(p['machines'] * cps * amt(x), 3) for x in lst if x['name'] in p['items']}
        cnt = {}
        for e in bp['blueprint']['entities']: cnt[e['name']] = cnt.get(e['name'], 0) + 1
        nerr = len(e1) + len(e2) + len(rcheck['errors']) + len(ff) + len(sc)
        report[name] = dict(recipe=name, machine=m, machines=n, cols=cfg['cols'], mode=mode, crafts_per_s=round(n * cps, 3), crafts_needed=round(r['crafts_s'], 3),
                            bbox=[w, h], bbox_tiles=w * h, counts=cnt, ports=ports, validate_errors=e1, power_errors=e2, connect_errors=rcheck['errors'],
                            connect_warnings=rcheck['warnings'], fluid_errors=ff, fluid_ports=nfp, slot_errors=sc)
        json.dump(bp, open(os.path.join(out_dir, f'{name}.json'), 'w')); open(os.path.join(out_dir, f'{name}.txt'), 'w').write(encode(bp))
        print(f"{name:40s} {n:4d} m {mode:7s} cols {len(cfg['cols']):2d}  {w:3d}x{h:<3d}={w * h:6d}  crafts {n * cps:8.2f}/{r['crafts_s']:<8.2f} "
              f"errors {len(e1)}/{len(e2)}/{len(rcheck['errors'])}/fluid {len(ff)} ({nfp})/slots {len(sc)}  warn {len(rcheck['warnings'])}")
        for msg in (e1 + e2 + rcheck['errors'] + ff + sc)[:6]: print('      ', msg)
    json.dump(report, open(os.path.join(out_dir, 'stage2_report.json'), 'w'), indent=1)
    ok = [v for v in report.values() if 'error' not in v]
    print(f"{len(ok)} blocks, {total_m} machines, sum of boxes {sum(v['bbox_tiles'] for v in ok):,} tiles, blocks with errors: "
          f"{sum(1 for v in ok if v['validate_errors'] or v['power_errors'] or v['connect_errors'] or v['fluid_errors'] or v['slot_errors'])}, failed {len(report) - len(ok)}")


if __name__ == '__main__':
    main()
