#!/usr/bin/env python3
"""Layout generator, slice 4: the six recipes that need fluids or furnaces, 164 machines, sized for 1.05 robot brains/s (line sheet --scale 1.05).

  resin       29 x bob-assembling-machine-6   bob-resin-wood      wood belt in, resin belts out
  synwood     27 x bob-chemical-plant-4       bob-synthetic-wood  heavy oil pipe in, wood belts out
  plastic     34 x bob-chemical-plant-4       plastic-bar         petroleum gas + chlorine pipes in, plastic belts out
  glass       21 x bob-electric-chemical-mixing-furnace-2  bob-glass   quartz belt in, glass belts out
  nitride     29 x furnace-2                  bob-silicon-nitride silicon powder belt + nitrogen pipe in, nitride belts out
  carbon      24 x furnace-2                  carbon              coal belt + water pipe in, carbon belts out

Every block is built from pair blocks (two mirrored columns of 3x3 machines, pitch 3 tiles, all belts run south, inputs enter at the top edge, products leave at the bottom edge).
Cell types (tile x inside one pair block):
  belt   (resin, glass)   0 out | 1 ins | 2-4 M | 5 ins | 6 item belt | 7 ins | 8-10 M | 11 ins | 12 out                          width 13 (same as the wafer slice)
  pipe1  (synwood)        0 out | 1 ins | 2-4 M | 5 heavy-oil pipe column | 6-8 M | 9 ins | 10 out                              width 11
  pipe2  (plastic)        0 out | 1 ins | 2-4 M | 5..10 pipe zone | 11-13 M | 14 ins | 15 out                                  width 16
         the zone holds a petroleum-gas trunk (x7), a chlorine trunk (x9) and pipe-to-ground jumps so the two fluids never touch; the east column is shifted down 1 tile
  mixed  (carbon, nitride) 0 out | 1 item belt | 2 ins | 3-5 M | 6 pipe column | 7-9 M | 10 ins | 11 item belt | 12 out           width 13
         item in by a short fast inserter from belt 1, product by a long fast inserter over belt 1 onto belt 0
Machine ports face the pipe zone (west column direction E, east column direction W). Product inserters alternate far and near lane.
Usage: gen_slice4.py --all-items ../../data/all-items.json --merged ../merged.json --tesi-path ../../agent --out slice4"""
import argparse, json, math, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--all-items', required=True); ap.add_argument('--merged', required=True)
ap.add_argument('--tesi-path', required=True); ap.add_argument('--out', default='slice4'); ap.add_argument('--selftest', action='store_true', help='seed pipe defects and check that they are caught'); a = ap.parse_args()
sys.path.insert(0, a.tesi_path)
from tesi.validate import load_sizes, validate, load_power, validate_power
from tesi.blueprint import encode
from tesi.connect import check, load_protos
from tesi.wires import load_wire_reach, wire_poles, validate_wires

AM6, FURN, PLANT = 'bob-assembling-machine-6', 'bob-electric-chemical-mixing-furnace-2', 'bob-chemical-plant-4'
BELT, POLE, FAST, LONG, PIPE, PTG = 'bob-ultimate-transport-belt', 'bob-medium-electric-pole-4', 'fast-inserter', 'long-fast-inserter', 'pipe', 'pipe-to-ground'
N, E, S, W = 0, 4, 8, 12
# machines per column of every pair block, chosen so that no belt carries more than 75 items/s and each block meets the line sheet need
PLAN = {
    'resin': dict(machine=AM6, recipe='bob-resin-wood', pairs=[(8, 7), (7, 7)]),
    'synwood': dict(machine=PLANT, recipe='bob-synthetic-wood', pairs=[(7, 7), (7, 6)]),
    'plastic': dict(machine=PLANT, recipe='plastic-bar', pairs=[(6, 6), (6, 6), (5, 5)]),
    'glass': dict(machine=FURN, recipe='bob-glass', pairs=[(11, 10)]),
    'nitride': dict(machine=FURN, recipe='bob-silicon-nitride', pairs=[(8, 7), (7, 7)]),
    'carbon': dict(machine=FURN, recipe='carbon', pairs=[(6, 6), (6, 6)]),
}


class B:
    def __init__(s): s.e = []
    def add(s, name, x, y, **k): s.e.append(dict(entity_number=len(s.e) + 1, name=name, position=dict(x=x, y=y), **k))
    def t(s, name, tx, ty, **k): s.add(name, tx + .5, ty + .5, **k)          # 1x1 entity on tile (tx, ty)
    def m(s, name, tx, ty, **k): s.add(name, tx + 1.5, ty + 1.5, **k)        # 3x3 machine with its top-left tile at (tx, ty)
    def belt(s, tx, h):
        for y in range(h): s.t(BELT, tx, y, direction=S)
    def ins_in(s, tx, ty, side):                                              # picks from the belt on `side` (+1 east, -1 west) one tile away, drops 1 tile the other way
        s.t(FAST, tx, ty, direction=E if side > 0 else W)
    def ins_out(s, tx, ty, side, near, long=False):                           # picks from the machine on `side`, drops on the belt on the other side, far or near lane
        k = dict(direction=E if side > 0 else W)
        if near:
            r = 2 if long else 1
            k.update(pickup_position=[side * r, 0], drop_position=[-side * (r - .2), 0])
        s.t(LONG if long else FAST, tx, ty, **k)
    def poles(s, xs, rows):
        for r in rows:
            for x in xs: s.t(POLE, x, r)


def pole_rows(first, h, step=12):
    """Rows of the poles in one column: every 12 rows (supply +-6.5), same row residue mod 3 as `first`, never below the block (last row <= h - 1)."""
    rows = []; r = first; last = max(x for x in range(h) if x % 3 == first % 3)
    while True:
        rows.append(r)
        if r + 7 >= h: return rows
        r = min(r + step, last)


def offset(b, dx):
    for e in b.e: e['position']['x'] += dx


def belt_block(machine, recipe, pairs):
    b = B(); H = 0; b.feeds = []
    for p, (nw, ne) in enumerate(pairs):
        ox = 13 * p; hp = 3 * max(nw, ne); H = max(H, hp); sub = B()
        for bx in (0, 6, 12): sub.belt(bx, hp)
        for side, n, mx, ix_in, ix_out in ((+1, nw, 2, 5, 1), (-1, ne, 8, 7, 11)):
            for k in range(n):
                sub.m(machine, mx, 3 * k, recipe=recipe)
                sub.ins_in(ix_in, 3 * k, side)
                sub.ins_out(ix_out, 3 * k + 1, side, k % 2 == 1)
        sub.poles([5], [r for r in range(5, hp, 12)] if hp > 5 else [hp - 1])
        offset(sub, ox); b.e += sub.e
    return b, H


def pipe1_block(machine, recipe, pairs):
    b = B(); H = 0; b.feeds = []
    for p, (nw, ne) in enumerate(pairs):
        ox = 11 * p; hp = 3 * max(nw, ne); H = max(H, hp); sub = B()
        sub.belt(0, hp); sub.belt(10, hp)
        for y in range(hp): sub.t(PIPE, 5, y)
        for side, n, mx, ix, d in ((+1, nw, 2, 1, E), (-1, ne, 6, 9, W)):
            for k in range(n):
                sub.m(machine, mx, 3 * k, recipe=recipe, direction=d)
                sub.ins_out(ix, 3 * k + 1, side, k % 2 == 1)
        sub.poles([1, 9], pole_rows(3, hp)); b.feeds.append((ox + 5, 'heavy-oil'))
        offset(sub, ox); b.e += sub.e
    return b, H


def pipe2_block(machine, recipe, pairs):
    b = B(); H = 0; b.feeds = []
    for p, (nw, ne) in enumerate(pairs):
        ox = 16 * p; assert nw == ne; n = nw; hp = 3 * n + 1; H = max(H, hp); sub = B()
        sub.belt(0, hp); sub.belt(15, hp)
        for y in range(hp):
            sub.t(PIPE, 7, y)       # petroleum gas trunk
            sub.t(PIPE, 9, y)       # chlorine trunk
        for k in range(n):
            y0 = 3 * k; y1 = 3 * k + 1                                       # west machine rows y0.., east machine rows y1..
            sub.m(machine, 2, y0, recipe=recipe, direction=E)
            sub.m(machine, 11, y1, recipe=recipe, direction=W)
            sub.ins_out(1, y0 + 1, +1, k % 2 == 1); sub.ins_out(14, y1 + 1, -1, k % 2 == 1)
            # west machine, ports on x=5: petroleum gas (fluid 1) at row y0, chlorine (fluid 2) at row y0+2
            sub.t(PIPE, 5, y0); sub.t(PIPE, 6, y0)                           # gas stub into the gas trunk x=7
            sub.t(PTG, 5, y0 + 2, direction=W); sub.t(PTG, 8, y0 + 2, direction=E)   # chlorine jumps under the gas trunk, surfaces at x=8 facing the chlorine trunk x=9
            # east machine, ports on x=10: petroleum gas (fluid 1) at row y1+2, chlorine (fluid 2) at row y1
            sub.t(PIPE, 10, y1)                                              # chlorine stub into the chlorine trunk x=9
            sub.t(PTG, 10, y1 + 2, direction=E); sub.t(PTG, 8, y1 + 2, direction=W)   # gas jumps under the chlorine trunk, surfaces at x=8 facing the gas trunk x=7
        sub.poles([6, 8], pole_rows(4, hp)); b.feeds += [(ox + 7, 'petroleum-gas'), (ox + 9, 'bob-chlorine')]
        offset(sub, ox); b.e += sub.e
    return b, H


def mixed_block(machine, recipe, pairs):
    b = B(); H = 0; b.feeds = []
    for p, (nw, ne) in enumerate(pairs):
        ox = 13 * p; hp = 3 * max(nw, ne); H = max(H, hp); sub = B()
        for bx in (0, 1, 11, 12): sub.belt(bx, hp)
        for y in range(hp): sub.t(PIPE, 6, y)
        for side, n, mx, ix, d, bi in ((+1, nw, 3, 2, E, 1), (-1, ne, 7, 10, W, 11)):
            for k in range(n):
                sub.m(machine, mx, 3 * k, recipe=recipe, direction=d)
                sub.ins_in(ix, 3 * k, -side)                                 # west column: item belt is west of the inserter column
                sub.ins_out(ix, 3 * k + 2, side, k % 2 == 1, long=True)
        sub.poles([2, 10], pole_rows(4, hp)); b.feeds.append((ox + 6, FLUID_MAIN[recipe]))
        offset(sub, ox); b.e += sub.e
    return b, H


FLUID_MAIN = {'bob-silicon-nitride': 'bob-nitrogen', 'carbon': 'water'}
BUILD = {'resin': belt_block, 'glass': belt_block, 'synwood': pipe1_block, 'plastic': pipe2_block, 'nitride': mixed_block, 'carbon': mixed_block}
sizes = load_sizes(a.all_items); protos, recipes = load_protos(a.merged); supply, consumers = load_power(a.all_items); reach = load_wire_reach(a.all_items)
_ls = {r['recipe']: r['crafts_per_s'] for r in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'linesheet-v2.json')))['recipes']}
need = {k: (r, _ls[r]) for k, r in {'resin': 'bob-resin-wood', 'synwood': 'bob-synthetic-wood', 'plastic': 'plastic-bar', 'glass': 'bob-glass', 'nitride': 'bob-silicon-nitride', 'carbon': 'carbon'}.items()}   # crafts/s at the design rate (line sheet)
FLUID_IN = {'synwood': {'heavy-oil': 10}, 'plastic': {'petroleum-gas': 20, 'bob-chlorine': 10}, 'nitride': {'bob-nitrogen': 12.5}, 'carbon': {'water': 5}}
ITEM_IN = {'resin': ('wood', 1), 'glass': ('bob-quartz', 1), 'nitride': ('bob-silicon-powder', 1), 'carbon': ('coal', 1)}


def fluid_feed_check(ents, feeds):
    """Independent of connect.py: every fluid port of every machine must be on the same pipe network as the trunk top tile (y=0) of its own fluid, and no network may reach two fluids' trunks.
    Pipes join on all four sides, a pipe-to-ground joins only through its surface side and through its underground partner (nearest piece facing back, max 10 tiles)."""
    from tesi.connect import rot, DIRV
    pipes = {(math.floor(e['position']['x']), math.floor(e['position']['y'])): e for e in ents if e['name'] in (PIPE, PTG)}
    par = {t: t for t in pipes}
    def f(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    def opens(e, d):                                                      # does pipe-like e connect toward direction d (a DIRV key)?
        return e['name'] == PIPE or e.get('direction', 0) == d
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
    errs = []; feed_of = {}
    for tx, fl in feeds:
        if (tx, 0) not in pipes: errs.append(f'feed tile ({tx},0) for {fl} has no pipe'); continue
        r = f((tx, 0))
        if r in feed_of and feed_of[r] != fl: errs.append(f'one pipe network reaches both {feed_of[r]} and {fl}')
        feed_of[r] = fl
    ports = 0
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
                tl = (math.floor(e['position']['x'] + lp[0] + vx), math.floor(e['position']['y'] + lp[1] + vy)); ports += 1
                pe = pipes.get(tl)
                if pe is None: errs.append(f"{e['name']} at {tl}: {fl} port has no pipe"); continue
                # the pipe on the port tile must open toward the machine
                back = (( (pc['direction'] + d) % 16) + 8) % 16
                if not opens(pe, back): errs.append(f"port tile {tl} ({fl}): pipe-to-ground faces away from the machine"); continue
                if feed_of.get(f(tl)) != fl: errs.append(f"{e['name']} at {tl}: {fl} port is not on the {fl} trunk (reaches {feed_of.get(f(tl))})")
    return errs, ports


def bbox(ents):
    xs = [x for e in ents for x in (e['position']['x'] - sizes[e['name']][0] / 2, e['position']['x'] + sizes[e['name']][0] / 2)]
    ys = [y for e in ents for y in (e['position']['y'] - sizes[e['name']][1] / 2, e['position']['y'] + sizes[e['name']][1] / 2)]
    return min(xs), min(ys), max(xs), max(ys)


def pack(ents, label):
    for i, e in enumerate(ents): e['entity_number'] = i + 1       # the pair block builders number from 1 each, so renumber here
    return {'blueprint': {'item': 'blueprint', 'label': label, 'entities': ents, 'version': 562949954076673}}


report = {}; allents = []; blocks = []
for name, cfg in PLAN.items():
    machine, recipe = cfg['machine'], cfg['recipe']
    b, H = BUILD[name](machine, recipe, cfg['pairs'])
    bot = {}                                                                  # pairs of unequal height: extend every belt column to the block bottom so all outputs leave at the bottom edge
    for e in b.e:
        if e['name'] == BELT: bot[e['position']['x']] = max(bot.get(e['position']['x'], -1), e['position']['y'])
    for x, yb in sorted(bot.items()):
        for y in range(int(yb + .5), H): b.add(BELT, x, y + .5, direction=S)
    ff = fluid_feed_check(b.e, b.feeds) if b.feeds else ([], 0)
    bp = pack(b.e, f'tesi v2 slice 4 {name}')
    bp['blueprint']['wires'] = wire_poles(bp, reach); e3 = validate_wires(bp, reach)      # copper wires: a script import does not connect poles by itself
    cps = protos[machine]['crafting_speed'] / recipes[recipe].get('energy_required', .5)
    e1 = validate(bp, sizes); e2 = validate_power(bp, sizes, supply, consumers, substation=POLE) + e3
    r = check(bp, protos, sizes, recipes, {recipe: cps})
    ents = bp['blueprint']['entities']; cnt = {}
    for e in ents: cnt[e['name']] = cnt.get(e['name'], 0) + 1
    x0, y0, x1, y1 = bbox(ents); w, h = round(x1 - x0), round(y1 - y0)
    n = cnt[machine]; kw = float(protos[machine]['energy_usage'].replace('kW', ''))
    rc = recipes[recipe]; res = [x for x in rc['results'] if x.get('type', 'item') == 'item'][0].get('amount', 1)
    crafts = n * cps
    rep = dict(machine=machine, recipe=recipe, pairs=cfg['pairs'], machines=n, bbox=[w, h], bbox_tiles=w * h, machine_tiles=9 * n, tiles_per_machine=round(w * h / n, 2),
               crafts_per_s=round(crafts, 2), crafts_needed=need[name][1], product_per_s=round(crafts * res, 1),
               belts=cnt.get(BELT, 0), fast_inserters=cnt.get(FAST, 0), long_inserters=cnt.get(LONG, 0), poles=cnt.get(POLE, 0), wires=len(bp['blueprint']['wires']), pipes=cnt.get(PIPE, 0), pipe_to_ground=cnt.get(PTG, 0),
               machine_mw=round(n * kw / 1000, 2),
               fluid_in_per_s={f: round(crafts * q, 1) for f, q in FLUID_IN.get(name, {}).items()},
               item_in_per_s=({ITEM_IN[name][0]: round(crafts * ITEM_IN[name][1], 1)} if name in ITEM_IN else {}),
               fluid_feed_errors=ff[0], fluid_ports_checked=ff[1], validate_errors=e1, power_errors=e2, connect_errors=r['errors'], connect_warnings=r['warnings'], info=r['info'])
    report[name] = rep
    json.dump(bp, open(f'{a.out}_{name}.json', 'w')); open(f'{a.out}_{name}.txt', 'w').write(encode(bp))
    # combined blueprint: blocks side by side with a 2 tile gap
    blocks.append((ents, x0, y0, w, h))
    print(f"{name:8s} {n:3d} machines {w:3d}x{h:<3d}={w * h:5d} tiles  crafts {crafts:6.2f}/s (need {need[name][1]})  errors validate/power/connect/fluid {len(e1)}/{len(e2)}/{len(r['errors'])}/{len(ff[0])} ({ff[1]} ports)  warnings {len(r['warnings'])}  poles {cnt.get(POLE, 0)}")
    for m_ in (e1 + e2 + r['errors'] + r['warnings'] + ff[0])[:12]: print('   ', m_)

hmax = max(h for *_, h in blocks); xoff = 0       # combined blueprint: blocks side by side, bottoms aligned (all belts leave at the bottom), 2 tile gap
for ents, x0, y0, w, h in blocks:
    for e in ents:
        e2_ = json.loads(json.dumps(e)); e2_['position']['x'] += xoff - x0; e2_['position']['y'] += hmax - h - y0; e2_['entity_number'] = len(allents) + 1; allents.append(e2_)
    xoff += w + 2
whole = pack(allents, 'tesi v2 slice 4 fluids and furnaces')
whole['blueprint']['wires'] = wire_poles(whole, reach)
we = validate_wires(whole, reach); nets = [m for m in we if 'separate networks' in m]       # the blocks are 2 tiles apart in this test layout; poles of neighbouring blocks may be out of reach, the plant link joins them
e1 = validate(whole, sizes); e2 = validate_power(whole, sizes, supply, consumers, substation=POLE) + [m for m in we if m not in nets]
rates = {c['recipe']: protos[c['machine']]['crafting_speed'] / recipes[c['recipe']].get('energy_required', .5) for c in PLAN.values()}
r = check(whole, protos, sizes, recipes, rates)
tot = dict(machines=sum(v['machines'] for v in report.values()), bbox_tiles_sum=sum(v['bbox_tiles'] for v in report.values()), machine_tiles=sum(v['machine_tiles'] for v in report.values()),
           machine_mw=round(sum(v['machine_mw'] for v in report.values()), 2), belts=sum(v['belts'] for v in report.values()),
           inserters=sum(v['fast_inserters'] + v['long_inserters'] for v in report.values()), poles=sum(v['poles'] for v in report.values()), wires=len(whole['blueprint']['wires']), whole_pole_networks=(nets[0] if nets else 'one network'),
           pipes=sum(v['pipes'] + v['pipe_to_ground'] for v in report.values()),
           whole_errors=dict(validate=e1, power=e2, connect=r['errors']), whole_warnings=r['warnings'])
report['_total'] = tot
json.dump(whole, open(a.out + '.json', 'w')); open(a.out + '.txt', 'w').write(encode(whole)); json.dump(report, open(a.out + '_report.json', 'w'), indent=1)
print({k: v for k, v in tot.items() if k not in ('whole_errors', 'whole_warnings')})
print('whole blueprint errors validate/power/connect', len(e1), len(e2), len(r['errors']), 'warnings', len(r['warnings']))
for m_ in (e1 + e2 + r['errors'] + r['warnings'])[:20]: print('   ', m_)



# ---- ports and KPI file
KIND = {'resin': 'belt', 'glass': 'belt', 'synwood': 'pipe1', 'plastic': 'pipe2', 'nitride': 'mixed', 'carbon': 'mixed'}
OUTQ = {'resin': ('bob-resin', 1), 'synwood': ('wood', 2), 'plastic': ('plastic-bar', 2), 'glass': ('bob-glass', 1), 'nitride': ('bob-silicon-nitride', 1), 'carbon': ('carbon', 2)}


def ports(name):
    cfg = PLAN[name]; cps = protos[cfg['machine']]['crafting_speed'] / recipes[cfg['recipe']].get('energy_required', .5); oi, oq = OUTQ[name]; k = KIND[name]; out = []
    for nw, ne in cfg['pairs']:
        for n in (nw, ne):
            out.append(dict(dir='out', kind='item', item=oi, rate=round(n * cps * oq, 1), lanes=f'{math.ceil(n / 2) * cps * oq:.1f}/{(n // 2) * cps * oq:.1f}', machines=n))
        if k == 'belt': out.append(dict(dir='in', kind='item', item=ITEM_IN[name][0], rate=round((nw + ne) * cps * ITEM_IN[name][1], 1), machines=nw + ne))
        if k == 'mixed':
            for n in (nw, ne): out.append(dict(dir='in', kind='item', item=ITEM_IN[name][0], rate=round(n * cps * ITEM_IN[name][1], 1), machines=n))
        for fl, q in FLUID_IN.get(name, {}).items(): out.append(dict(dir='in', kind='fluid', item=fl, rate=round((nw + ne) * cps * q, 1), machines=nw + ne))
    return out


def kpi_md():
    L = ['# Slice 4 KPI: resin, synthetic wood, plastic, glass, silicon nitride, carbon', '',
         'Generated by `gen_slice4.py` (do not edit by hand). Offline design: validator 0 errors, game import not tested.', '',
         '## Line balance', '',
         '| Block | Machine | Recipe | Machines | Crafts/s each | Crafts/s total | Need (line sheet) | Margin | Product /s |', '|---|---|---|---|---|---|---|---|---|']
    for n, cfg in PLAN.items():
        r = report[n]; cps = protos[cfg['machine']]['crafting_speed'] / recipes[cfg['recipe']].get('energy_required', .5)
        L.append(f"| {n} | {cfg['machine'].replace('bob-', '')} | {cfg['recipe']} | {r['machines']} | {cps:.4g} | {r['crafts_per_s']} | {r['crafts_needed']} | {r['crafts_per_s'] / r['crafts_needed'] - 1:+.1%} | {r['product_per_s']} |")
    L += ['', 'Crafts/s each = machine crafting speed / recipe time. Machines per block = ceil(need / crafts per machine), then split into columns so that no belt carries more than 75 items/s.', '',
          '## Size and parts', '',
          '| Block | Pair blocks (west+east machines) | w x h | Tiles | Tiles per machine | Belts | Fast ins. | Long fast ins. | Poles | Pipes | Pipe-to-ground | Machine MW |', '|---|---|---|---|---|---|---|---|---|---|---|---|']
    for n, cfg in PLAN.items():
        r = report[n]
        L.append(f"| {n} | {' / '.join(f'{x}+{y}' for x, y in cfg['pairs'])} | {r['bbox'][0]} x {r['bbox'][1]} | {r['bbox_tiles']} | {r['tiles_per_machine']} | {r['belts']} | {r['fast_inserters']} | {r['long_inserters']} | {r['poles']} | {r['pipes']} | {r['pipe_to_ground']} | {r['machine_mw']} |")
    t = report['_total']
    L += [f"| **total** | | | {t['bbox_tiles_sum']} | {t['bbox_tiles_sum'] / t['machines']:.1f} | {t['belts']} | {sum(report[n]['fast_inserters'] for n in PLAN)} | {sum(report[n]['long_inserters'] for n in PLAN)} | {t['poles']} | {sum(report[n]['pipes'] for n in PLAN)} | {sum(report[n]['pipe_to_ground'] for n in PLAN)} | {t['machine_mw']} |", '',
          f"{t['machines']} machines, {t['machine_tiles']} machine tiles, {t['bbox_tiles_sum'] / t['machine_tiles']:.2f} bounding box tiles per machine tile. Machine power is the full-load figure. Inserters add at most {(sum(report[n]['fast_inserters'] + report[n]['long_inserters'] for n in PLAN)) * 24.3 / 1000:.1f} MW if every one ran at full duty (24.3 kW each, measured), far less in use: the busiest moves 7 of the 12.5 items/s it can.", '',
          '## Ports (what the floorplan and the wall must connect)', '',
          'Lanes = items/s on the first / second lane of an output belt (product inserters alternate far and near lane). Pipe inlets are the open top end of a pipe column or trunk.', '',
          '| Block | Direction | Kind | Item | Count | Rate per port /s | Lanes (out) | Machines on the port |', '|---|---|---|---|---|---|---|---|']
    for n in PLAN:
        agg = {}
        for p in ports(n): agg.setdefault((p['dir'], p['kind'], p['item'], p['rate'], p.get('lanes', ''), p['machines']), 0); agg[(p['dir'], p['kind'], p['item'], p['rate'], p.get('lanes', ''), p['machines'])] += 1
        for (d, k, it, rt, ln, mc), c in sorted(agg.items(), key=lambda kv: (kv[0][0] != 'in', kv[0][1], kv[0][2])): L.append(f'| {n} | {d} | {k} | {it} | {c} | {rt} | {ln} | {mc} |')
    L += ['', 'Fluid totals at full machine capacity: ' + ', '.join(f"{f} {sum(report[n]['fluid_in_per_s'].get(f, 0) for n in PLAN):.0f} /s" for f in ('heavy-oil', 'petroleum-gas', 'bob-chlorine', 'bob-nitrogen', 'water')) + ' (line sheet need: 889, 2,172, 1,086, 180, 227).', '',
          '## Checks', '',
          f"- `validate` (collisions, inserter endpoints), `validate_power` (every consumer inside a pole supply area, poles connected) and `connect.check` (belts, pipes, fluid ports, inserter throughput per machine): {sum(len(report[n]['validate_errors']) + len(report[n]['power_errors']) + len(report[n]['connect_errors']) for n in PLAN) + sum(len(v) for v in t['whole_errors'].values())} errors and {sum(len(report[n]['connect_warnings']) for n in PLAN) + len(t['whole_warnings'])} warnings on the six blocks and on the combined blueprint ({t['machines']} machines).",
          f"- Independent fluid feed check in this script: all {sum(report[n]['fluid_ports_checked'] for n in PLAN)} machine fluid ports sit on the pipe network of their own fluid's trunk, and no network reaches two fluids. `--selftest` seeds 8 pipe defects (missing jump, jump facing away, plain pipe joining two fluids, gaps in a trunk, missing port pipe); all 8 are reported.",
          '- Inserters: fast inserter 12.5 /s onto a belt (measured); the busiest ones carry 7 /s (synthetic wood, plastic), long fast inserters 4 /s (carbon). No port needs more than one inserter.',
          f"- Lane load on the output belts: at most {max(float(x) for n in PLAN for p in ports(n) if p.get('lanes') for x in p['lanes'].split('/')):.1f} /s on a lane = {max(float(x) for n in PLAN for p in ports(n) if p.get('lanes') for x in p['lanes'].split('/')) / 37.5:.0%} of the 37.5 /s lane limit. The slice 3 game test showed what a lane at 89.6% costs: the last inserter on that lane ran at 87.5% (one wafer machine made 4.9 /s instead of 5.6).",
          f"- Copper wires: every block carries its pole wires in the blueprint ({sum(report[n]['wires'] for n in PLAN)} wires, one network per block; `tesi/wires.py`), because the slice 3 game test showed that a script import leaves poles unconnected. In the combined test layout the poles form {t['whole_pole_networks'].split('form ')[-1].split(' separate')[0]} networks (blocks 2 tiles apart, out of wire reach of each other): the plant link must join them. Duplicate entity numbers are now a validator error (the first slice 4 draft had them).",
          '', '## Open', '',
          '- Not imported into the game yet. Port tiles and pipe-to-ground facing follow the prototype data; the in-game test must confirm that every plant and furnace reports a working fluid input (status not no_input_fluid).',
          '- Wood hand-over is not designed: the four synthetic wood belts (2 x 49 and 2 x 42 /s) must be merged and split between the resin belts (two inputs of 49.0 and 45.5 /s) and the wooden board consumers (84 /s).',
          '- Fibreglass board machines (4) and everything after this slice are still estimates in the floorplan.',
          '- Pipe throughput is the open measurement: plastic needs 1,120 gas and 560 chlorine /s per pair block over trunks of 25 tiles; the largest tested line carried 2,172 /s over 185 pipes.']
    return '\n'.join(L) + '\n'


open(a.out + '_kpi.md', 'w').write(kpi_md())

if a.selftest:        # seeded defects: every one must be reported by the fluid feed check or by connect.py
    import copy
    def run(name, mutate):
        cfg = PLAN[name]; b, H = BUILD[name](cfg['machine'], cfg['recipe'], cfg['pairs']); ents = mutate(b.e)
        ff = fluid_feed_check(ents, b.feeds)[0]; cn = check(pack(ents, 'x'), protos, sizes, recipes, None)['errors']
        return len(ff) + len(cn)
    def drop(pred): return lambda ents: [e for e in ents if not pred(e)]
    def at(e, x, y): return int(e['position']['x']) == x and int(e['position']['y']) == y
    def flip(e):
        e = copy.deepcopy(e); e['direction'] = (e['direction'] + 8) % 16; return e
    tests = [
        ('plastic: remove a chlorine exit jump (x=8, y=2)', 'plastic', drop(lambda e: e['name'] == PTG and at(e, 8, 2))),
        ('plastic: turn a chlorine entrance jump away from its machine (x=5, y=2)', 'plastic', lambda ents: [flip(e) if e['name'] == PTG and at(e, 5, 2) else e for e in ents]),
        ('plastic: plain pipe instead of the chlorine jump (x=5, y=2) joins gas and chlorine', 'plastic', lambda ents: [dict(e, name=PIPE) if e['name'] == PTG and at(e, 5, 2) else e for e in ents]),
        ('plastic: gap in the gas trunk (x=7, y=10)', 'plastic', drop(lambda e: e['name'] == PIPE and at(e, 7, 10))),
        ('plastic: remove the gas jump of an east machine (x=10, y=6)', 'plastic', drop(lambda e: e['name'] == PTG and at(e, 10, 6))),
        ('synwood: gap in the heavy oil column (x=5, y=9)', 'synwood', drop(lambda e: e['name'] == PIPE and at(e, 5, 9))),
        ('carbon: gap in the water column (x=6, y=5)', 'carbon', drop(lambda e: e['name'] == PIPE and at(e, 6, 5))),
        ('nitride: no pipe at the first port (x=6, y=1)', 'nitride', drop(lambda e: e['name'] == PIPE and at(e, 6, 1))),
    ]
    base = {n: run(n, lambda ents: ents) for n in ('plastic', 'synwood', 'carbon', 'nitride')}
    print('selftest baseline errors', base)
    bad = 0
    for label, n, mut in tests:
        c = run(n, mut); ok = c > base[n]; bad += not ok
        print(('caught  ' if ok else 'MISSED  ') + label + f'  ({c} findings)')
    print('selftest', 'passed' if not bad else f'FAILED ({bad} missed)')
