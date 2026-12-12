#!/usr/bin/env python3
"""Floorplan v2 (offline): places the chain blocks and the power plant, minimises estimated belt tiles.

Inputs : ../data/registry-v2.json, ../data/linesheet-v2.json, ../data/budget-v2.json (fluid pipe counts)
Output : floorplan-v2.json, floorplan-v2.md, floorplan-v2.svg

Model (every number is an estimate until real slice bounding boxes replace it, see AREA_FACTOR):
- 18 production blocks (recipes grouped by who consumes them), plus the power plant PWR.
- Block area = machine tiles x AREA_FACTOR. AREA_FACTOR is measured on the two generated slices:
  slice 1a 2385 bbox / 360 machine tiles = 6.6, slice 1b 1224 / 144 = 8.5. Default 7.2 (mean of both).
- Layout = columns left to right, blocks stacked in a column with VGAP tiles between them.
  Gap between two neighbouring columns = GAP_MIN + number of item belts crossing it (1 tile per belt).
- Cost = sum over item flows of belts x Manhattan distance between block centres
         + sum over boundary item flows of belts x distance of the block centre to the wall (x = 0)
         + fluid flows weighted by pipe count (budget cap, placeholder until t3 calibration).
- Wall = the west edge (x = 0) of the plant; ports sorted by the y of their consumer.
Usage: floorplan.py [--factor 7.2] [--iters 200000] [--seed 1]
"""
import argparse, json, math, random

ap = argparse.ArgumentParser()
ap.add_argument('--factor', type=float, default=7.2)
ap.add_argument('--iters', type=int, default=200000)
ap.add_argument('--seed', type=int, default=1)
ap.add_argument('--vgap', type=int, default=8)
ap.add_argument('--gapmin', type=int, default=8)
ap.add_argument('--out', default='floorplan-v2')
ap.add_argument('--lam', type=float, default=0.1)
ap.add_argument('--agg', action='store_true')
ap.add_argument('--maxar', type=float, default=1.6)
ap.add_argument('--areas', default=None, help='JSON {block: footprint tiles} (v3: strip area x built/strip factor); replaces machine tiles x --factor')
ap.add_argument('--pipecap', type=float, default=None, help='fluid items/s one supply line carries (v3: measured 2172); default keeps the old budget placeholder counts')
ap.add_argument('--maxseg', type=float, default=185, help='longest fluid supply segment (pipe tiles) that was tested at full rate')
a = ap.parse_args()

R = json.load(open('../data/registry-v2.json')); L = json.load(open('../data/linesheet-v2.json'))
B = json.load(open('../data/budget-v2.json'))
rows = {r['recipe']: r for r in L['recipes']}

# block -> recipes. Plain copper cable is split between the two generated cable slices (54 machines feed tinned cable
# in slice 1a; 33 machines in slice 1b serve plain and gilded cable). Real built counts of the slices replace the exact counts.
BLOCKS = {
    'CAB-T': ['cc-T', 'bob-tinned-copper-cable'],
    'CAB-P': ['cc-P', 'bob-gilded-copper-cable'],
    'SOL': ['bob-solder', 'bob-solder-alloy'],
    'WAF': ['bob-silicon-wafer', 'bob-silicon-powder'],
    'PLA': ['plastic-bar'],
    'WOOD': ['bob-synthetic-wood', 'bob-resin-wood'],
    'GLS': ['bob-glass', 'bob-fibreglass-board'],
    'NIT': ['bob-silicon-nitride'],
    'CRB': ['carbon'],
    'BEC': ['bob-basic-electronic-components'],
    'EC': ['bob-electronic-components'],
    'IE': ['bob-integrated-electronics'],
    'PE': ['bob-processing-electronics'],
    'BRD-E': ['bob-wooden-board', 'bob-basic-circuit-board', 'cp-electronic-circuit-board', 'electronic-circuit'],
    'BRD-A': ['bob-phenolic-board', 'bob-circuit-board', 'cp-advanced-circuit-board', 'advanced-circuit'],
    'BRD-P': ['bob-superior-circuit-board', 'cp-processing-board', 'processing-unit'],
    'BRD-X': ['bob-multi-layer-circuit-board', 'cp-advanced-processing-board', 'bob-advanced-processing-unit'],
    'FIN': ['bob-robot-brain-4', 'bob-module-case'],
}
CC_T, CC_P = 54, 33                      # built copper cable machines in slice 1a / 1b
BUILT = {'bob-tinned-copper-cable': 36, 'bob-gilded-copper-cable': 3, 'cc-T': CC_T, 'cc-P': CC_P}
BLOCK_OF = {r: b for b, rs in BLOCKS.items() for r in rs}
# pseudo recipes: copper cable split in two with its share of crafts
RECS = {}
for name, r in R['recipes'].items():
    if name == 'copper-cable':
        for tag, n in (('cc-T', CC_T), ('cc-P', CC_P)):
            f = n / (CC_T + CC_P)
            RECS[tag] = dict(crafts_per_s=r['crafts_per_s'] * f, **{k: r[k] for k in ('in', 'out')})
    else:
        RECS[name] = r
tiles = {}; machines = {}; mw = {}
for b, rs in BLOCKS.items():
    t = n = p = 0.0
    for r in rs:
        if r in BUILT:
            nn = BUILT[r]; kw = 360 if r != 'cc-T' and r != 'cc-P' or True else 0
            t += nn * 4; n += nn; p += nn * 0.36
        else:
            row = rows[r]; t += row['tiles']; n += row['n']; p += row['mw']
    tiles[b] = t; machines[b] = round(n); mw[b] = p

# ---- flows ---------------------------------------------------------------------------------------
made = {}; used = {}
for name, r in RECS.items():
    for x in r['out']:
        made.setdefault(x['name'], {})[name] = x['amount'] * x.get('probability', 1) * r['crafts_per_s']
    for x in r['in']:
        used.setdefault(x['name'], {})[name] = (x['amount'] * r['crafts_per_s'], x['type'])
flows = []     # (item, src block, dst block, rate, type)
bnd = []       # (item, dst block, rate, type)
for it, cons in used.items():
    for crec, (rate, ty) in cons.items():
        dst = BLOCK_OF[crec]
        if it not in made:
            bnd.append((it, dst, rate, ty)); continue
        for prec in made[it]:
            src = BLOCK_OF[prec]
            if it == 'copper-cable':
                # tinned cable takes cable only from cc-T (same block); all others take it from cc-P
                if crec == 'bob-tinned-copper-cable' or prec == 'cc-T': continue
            if src != dst: flows.append((it, src, dst, rate, ty))

def belts(rate, ty):
    return 0 if ty == 'fluid' else math.ceil(rate / 75 - 1e-9)

edges = {}
for it, s, d, r, ty in flows:
    e = edges.setdefault((s, d), {'belts': 0, 'items': []})
    e['belts'] += belts(r, ty); e['items'].append((it, round(r, 1)))
FLUID_PIPES = {'petroleum-gas': 3, 'bob-chlorine': 2, 'heavy-oil': 1, 'bob-ferric-chloride-solution': 1, 'sulfuric-acid': 1,
               'water': 1, 'bob-nitrogen': 1, 'bob-nitric-acid': 1}     # budget-v2 cap placeholder (1000/s), recalibrate with t3
if a.agg:      # one belt count per (item, block) instead of per consuming recipe (off by default: the layout of 2026-12-12 was made without it)
    agg = {}
    for it, d, r, ty in bnd: agg[(it, d, ty)] = agg.get((it, d, ty), 0.0) + r
    bnd = [(it, d, r, ty) for (it, d, ty), r in agg.items()]
if a.pipecap:    # one supply line count per (fluid, block) from the measured line capacity
    fl = {}
    for it, d, r, ty in bnd:
        if ty == 'fluid': fl[(it, d)] = fl.get((it, d), 0.0) + r
    bnd = [x for x in bnd if x[3] != 'fluid'] + [(it, d, r, 'fluid') for (it, d), r in fl.items()]
bedges = {}
for it, d, r, ty in bnd:
    e = bedges.setdefault(d, {'belts': 0, 'pipes': 0, 'items': []})
    if ty == 'fluid': e['pipes'] += (math.ceil(r / a.pipecap - 1e-9) if a.pipecap else FLUID_PIPES[it])
    else: e['belts'] += belts(r, ty)
    e['items'].append((it, round(r, 1)))

# ---- geometry ------------------------------------------------------------------------------------
names = list(BLOCKS)
area = {b: tiles[b] * a.factor for b in names}
if a.areas: area = {b: float(v) for b, v in json.load(open(a.areas)).items()}
ASPECTS = [0.5, 0.67, 1.0, 1.5, 2.0]          # width / height
def dims(b, ai):
    h = math.sqrt(area[b] / ASPECTS[ai]); w = ASPECTS[ai] * h
    return math.ceil(w), math.ceil(h)

WALLW = 12      # depth of the boundary wall strip (infinity chest, loader, first belt tile, pipe stubs)
def pack(cols, asp, wg):
    """cols: list of lists of block names (top to bottom); wg: index of the gap that holds the wall (0 = west edge, len(cols) = east edge)."""
    ng = len(cols) + 1                      # gaps 0..len(cols); gap 0 and the last are the outer edges
    cross = [0.0] * ng
    col_of = {b: i for i, c in enumerate(cols) for b in c}
    for (s, d), e in edges.items():
        i, j = sorted((col_of[s], col_of[d]))
        for g in range(i + 1, j + 1): cross[g] += e['belts']
    for d, e in bedges.items():
        c = col_of[d]; w = e['belts'] + 0.5 * e['pipes']
        lo, hi = (c + 1, wg) if c < wg else (wg, c)           # gaps between the wall and the block's column (wall gap included)
        for g in range(lo, hi + 1): cross[g] += w
    x = 0; pos = {}; xr = []; wall_x = 0
    for ci, c in enumerate(cols + [[]]):
        inner = 0 < ci < len(cols)
        gw = (a.gapmin if inner else 0) + (cross[ci] if (inner or ci == wg) else 0) + (WALLW if ci == wg else 0)
        if ci == wg: wall_x = x + gw / 2
        x += gw
        if ci == len(cols): break
        w = max(dims(b, asp[b])[0] for b in c)
        y = 0
        for b in c:
            bw, bh = dims(b, asp[b])
            pos[b] = (x + w / 2, y + bh / 2, bw, bh)
            y += bh + a.vgap
        xr.append((x, x + w, y - a.vgap))
        x += w
    H = max(r[2] for r in xr)
    for ci, c in enumerate(cols):
        off = (H - xr[ci][2]) / 2
        for b in c:
            cx, cy, bw, bh = pos[b]; pos[b] = (cx, cy + off, bw, bh)
    return pos, x, H, xr, wall_x

def cost(cols, asp, wg):
    pos, W, H, xr, wall_x = pack(cols, asp, wg)
    c = 0.0
    for (s, d), e in edges.items():
        c += e['belts'] * (abs(pos[s][0] - pos[d][0]) + abs(pos[s][1] - pos[d][1]))
    for d, e in bedges.items():
        c += (e['belts'] + 0.5 * e['pipes']) * (abs(pos[d][0] - wall_x) + 0.25 * H)   # 0.25 H: mean vertical offset to the port
    ar = max(W / H, H / W)
    return c + a.lam * W * H + 20000 * max(0, ar - a.maxar), pos, W, H, xr, wall_x

def neighbour(cols, asp, wg):
    cols = [list(c) for c in cols]; asp = dict(asp)
    m = random.random()
    if m > 0.96: return cols, asp, max(0, min(len(cols), wg + random.choice([-1, 1])))
    if m < 0.45:      # move a block to another column/position
        ci = random.randrange(len(cols)); b = cols[ci].pop(random.randrange(len(cols[ci])))
        if not cols[ci]: cols.pop(ci)
        cj = random.randrange(len(cols) + 1)
        if cj == len(cols): cols.append([b])
        else: cols[cj].insert(random.randrange(len(cols[cj]) + 1), b)
    elif m < 0.7:     # swap two blocks
        b1, b2 = random.sample(names, 2)
        for c in cols:
            for i, x in enumerate(c):
                if x == b1: c[i] = b2
                elif x == b2: c[i] = b1
        # both swapped in one pass would swap twice if in same column; fix by recount
        flat = [x for c in cols for x in c]
        if len(set(flat)) != len(names): return None
    elif m < 0.9:     # change aspect
        b = random.choice(names); asp[b] = random.randrange(len(ASPECTS))
    else:             # reorder a column
        c = random.choice(cols)
        if len(c) > 1: random.shuffle(c)
    wg = max(0, min(len(cols), wg))
    return cols, asp, wg

random.seed(a.seed)
best = None
for restart in range(6):
    order = names[:]; random.shuffle(order)
    ncol = random.choice([4, 5, 6, 7, 8])
    cols = [order[i::ncol] for i in range(ncol)]
    asp = {b: 2 for b in names}; wg = random.randrange(ncol + 1)
    cur = cost(cols, asp, wg)[0]; T0 = cur * 0.08
    for it in range(a.iters // 6):
        T = T0 * (1 - it / (a.iters // 6)) + 1e-9
        nb = neighbour(cols, asp, wg)
        if nb is None: continue
        c2, a2, w2 = nb
        v = cost(c2, a2, w2)[0]
        if v < cur or random.random() < math.exp((cur - v) / T):
            cols, asp, wg, cur = c2, a2, w2, v
            if best is None or cur < best[0]: best = (cur, [list(c) for c in cols], dict(asp), wg)
cur, cols, asp, wg = best
val, pos, W, H, xr, wall_x = cost(cols, asp, wg)

# naive reference: the 8 slice order in two rows, same blocks sorted by slice number, single column per slice
def evaluate(cols_, asp_):
    return min(cost(cols_, asp_, g)[0] for g in range(len(cols_) + 1))
naive_order = ['CAB-T', 'CAB-P', 'SOL', 'WAF', 'PLA', 'WOOD', 'GLS', 'NIT', 'CRB', 'BEC', 'EC', 'IE', 'PE', 'BRD-E', 'BRD-A', 'BRD-P', 'BRD-X', 'FIN']
naive = [naive_order[i:i + 3] for i in range(0, 18, 3)]
naive_val = evaluate(naive, {b: 2 for b in names})

belt_tiles = 0.0; detail = []
for (s, d), e in sorted(edges.items()):
    dist = abs(pos[s][0] - pos[d][0]) + abs(pos[s][1] - pos[d][1])
    belt_tiles += e['belts'] * dist; detail.append((s, d, e['belts'], round(dist)))
bw = 0.0
for d, e in sorted(bedges.items()):
    dist = abs(pos[d][0] - wall_x) + 0.25 * H
    bw += e['belts'] * dist
# fluid supply segments: boundary fluid -> consumer block, straight-line estimate (wall to block centre + 0.25 H)
fluid_runs = []
for d, e in sorted(bedges.items()):
    for it, rate in e['items']:
        if next((ty for i2, d2, r2, ty in bnd if i2 == it and d2 == d), None) == 'fluid':
            dist = abs(pos[d][0] - wall_x) + 0.25 * H
            boxes_ptg = 2 * math.ceil(dist / 27)      # copper-tungsten pipe-to-ground pairs span 27 tiles (gap 26) and count 2 fluid boxes
            fluid_runs.append(dict(item=it, block=d, rate=rate, est_tiles=round(dist), boxes_plain_pipe=round(dist), boxes_pipe_to_ground=boxes_ptg,
                                   plain_pipe_over_tested=dist > a.maxseg, pipe_to_ground_ok=boxes_ptg <= a.maxseg))
# power plant: 67 x 54 at the wall, below the factory (coal + water come from the wall)
PWR = dict(w=67, h=54, tiles=67 * 54)
out = dict(params=vars(a), wall_gap=wg, wall_x=round(wall_x), blocks={b: dict(machines=machines[b], machine_tiles=round(tiles[b]), mw=round(mw[b], 1), area=round(area[b]), w=pos[b][2], h=pos[b][3],
                                          x=round(pos[b][0] - pos[b][2] / 2), y=round(pos[b][1] - pos[b][3] / 2)) for b in names},
           columns=cols, width=W, height=H, bbox_tiles=W * H, machine_tiles=round(sum(tiles.values())),
           belt_tiles_between_blocks=round(belt_tiles), belt_tiles_from_wall=round(bw), cost=round(val), naive_cost=round(naive_val),
           edges=[dict(src=s, dst=d, belts=e['belts'], items=e['items']) for (s, d), e in sorted(edges.items())],
           boundary=[dict(item=i, dst=d, rate=round(r, 1), type=t, belts=belts(r, t)) for i, d, r, t in sorted(bnd)],
           power_plant=PWR, mw_machines=round(sum(mw.values()), 1), fluid_runs=fluid_runs)
json.dump(out, open(a.out + '.json', 'w'), indent=1)

tot_edge_belts = sum(e['belts'] for e in edges.values())
md = ['# Floorplan v2 (offline estimate)', '',
      (f"Block areas from {a.areas} (strip area x built/strip factor)." if a.areas else f"Area factor {a.factor} tiles of footprint per machine tile (measured: slice 1a 6.6, slice 1b 8.5). Replace with real bounding boxes as slices are generated."), '',
      f"Layout {W} x {H} = {W * H:,} tiles, {len(cols)} columns, wall in gap {wg} at x = {round(wall_x)} (0 = west edge); machine tiles {round(sum(tiles.values())):,} ({sum(tiles.values()) / (W * H):.0%} of the bounding box). Power plant 67 x 54 extra.",
      f"Item belts between blocks: {tot_edge_belts}; estimated belt tiles between blocks {round(belt_tiles):,}; from the wall to blocks {round(bw):,}.",
      f"Cost function: annealed {round(val):,} vs naive 3-per-column slice order {round(naive_val):,} ({1 - val / naive_val:.0%} lower).", '',
      '## Blocks', '', '| Block | Machines | Machine tiles | MW | Est. area | w x h | x, y (top left) |', '|---|---|---|---|---|---|---|']
for ci, c in enumerate(cols):
    for b in c:
        o = out['blocks'][b]
        md.append(f"| {b} (col {ci + 1}) | {o['machines']} | {o['machine_tiles']} | {o['mw']} | {o['area']} | {o['w']} x {o['h']} | {o['x']}, {o['y']} |")
md += ['', '## Belts between blocks', '', '| From | To | Item belts | Centre distance (tiles) | Items /s |', '|---|---|---|---|---|']
for (s, d, nb, dist), e in zip(detail, [edges[(x[0], x[1])] for x in detail]):
    md.append(f"| {s} | {d} | {nb} | {dist} | {'; '.join('%s %.0f' % (i.replace('bob-', ''), r) for i, r in e['items'])} |")
md += ['', '## Boundary supply per block', '', '| Block | Item belts | Fluid lines | Items |', '|---|---|---|---|']
for d, e in sorted(bedges.items()):
    md.append(f"| {d} | {e['belts']} | {e['pipes']} | {'; '.join('%s %.0f' % (i.replace('bob-', ''), r) for i, r in e['items'])} |")
md += ['', f'## Fluid supply segments (wall to block, estimate; one line carries up to {a.pipecap} /s, tested up to {a.maxseg:.0f} fluid boxes per segment)', '', '| Fluid | Block | Rate /s | Tiles | Plain pipe | Pipe-to-ground chain (fluid boxes) |', '|---|---|---|---|---|---|']
for f in fluid_runs: md.append(f"| {f['item']} | {f['block']} | {f['rate']} | {f['est_tiles']} | {'too long' if f['plain_pipe_over_tested'] else 'ok'} | {f['boxes_pipe_to_ground']} ({'ok' if f['pipe_to_ground_ok'] else 'too long'}) |")
open(a.out + '.md', 'w').write('\n'.join(md) + '\n')

# svg
sc = 3.0; pad = 20
svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{int(W * sc + 2 * pad + 220)}" height="{int(max(H, 54 + 20) * sc + 2 * pad + 40)}" font-family="sans-serif" font-size="11">',
       f'<rect x="0" y="0" width="100%" height="100%" fill="white"/>']
svg.append(f'<rect x="{pad + wall_x * sc - 11 * sc}" y="{pad}" width="{22 * sc}" height="{H * sc}" fill="#e6e6e6" stroke="#333"/><text x="{pad + wall_x * sc - 11 * sc}" y="{pad - 5}">boundary wall (spine)</text>')
colors = ['#cfe8ff', '#d8f5d0', '#ffe9c4', '#f6d4e8', '#e4dcff', '#fff6b0']
for ci, c in enumerate(cols):
    for b in c:
        o = out['blocks'][b]
        x = pad + o['x'] * sc; y = pad + o['y'] * sc
        svg.append(f'<rect x="{x}" y="{y}" width="{o["w"] * sc}" height="{o["h"] * sc}" fill="{colors[ci % 6]}" stroke="#444"/>')
        svg.append(f'<text x="{x + 4}" y="{y + 14}">{b} ({o["machines"]})</text>')
for (s, d), e in edges.items():
    x1, y1 = pad + pos[s][0] * sc, pad + pos[s][1] * sc; x2, y2 = pad + pos[d][0] * sc, pad + pos[d][1] * sc
    svg.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#c33" stroke-opacity="0.5" stroke-width="{max(0.6, e["belts"] * 0.5)}"/>')
svg.append('</svg>')
open(a.out + '.svg', 'w').write('\n'.join(svg))
print('\n'.join(md[:12]))
print('columns:', cols)
