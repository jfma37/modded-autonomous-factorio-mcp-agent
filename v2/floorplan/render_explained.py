#!/usr/bin/env python3
"""Explained picture of floorplan-v2: red plain-language title above every block, acronym inside, main flows with belt counts,
legend table underneath. Reads floorplan-v2.json (+ ../gen/wall_report.json). Writes floorplan-v2-explained.html and .png (via playwright).
Usage: render_explained.py [--no-png] [--tag v3]   (tag v3 reads floorplan-v3.json + ../gen/wall_v3_report.json and writes floorplan-v3-explained.*)"""
import json, math, subprocess, sys, os, html
TAG = sys.argv[sys.argv.index('--tag') + 1] if '--tag' in sys.argv else 'v2'
F = json.load(open(f'floorplan-{TAG}.json')); WR = json.load(open('../gen/wall_report.json' if TAG == 'v2' else f'../gen/wall_{TAG}_report.json'))
V3 = TAG == 'v3'
SC = 3.0; PADL = 30; PADT = 52; PADR = 150 if TAG == 'v3' else 30; PADB = 20   # v3: room for the long red title of the east column
W, H = F['width'], F['height']   # H is recomputed below for the widened gaps
RED = '#d00000'
NAME = {
 'CAB-T': 'Tinned copper cable', 'CAB-P': 'Plain and gilded copper cable', 'SOL': 'Solder and solder alloy', 'WAF': 'Silicon powder and wafers',
 'PLA': 'Plastic bar', 'WOOD': 'Synthetic wood and resin', 'GLS': 'Glass and fibreglass board', 'NIT': 'Silicon nitride', 'CRB': 'Carbon',
 'BEC': 'Basic electronic components', 'EC': 'Electronic components', 'IE': 'Integrated electronics', 'PE': 'Processing electronics',
 'BRD-E': 'Electronic circuit line (boards + circuit)', 'BRD-A': 'Advanced circuit line (boards + circuit)', 'BRD-P': 'Processing unit line (boards + unit)',
 'BRD-X': 'Adv. processing unit line (boards + unit)', 'FIN': 'Robot brain 4 (final product)'}
WHAT = {
 'CAB-T': 'Copper cable made next to the machines that tin it (3 cable machines feed 2 tinning machines directly). Slice 1a.',
 'CAB-P': 'Plain copper cable for the boards and advanced circuits, plus gilded cable (cable + gold plate). Slice 1b.',
 'SOL': 'Solder alloy furnaces (tin, copper, silver) and solder machines (alloy + resin). Solder goes to every cp-board machine.',
 'WAF': 'Silicon plate to silicon powder and to wafers (1 plate makes 8 wafers). Biggest block: 129 machines.',
 'PLA': 'Plastic bar from petroleum gas + chlorine in chemical plants. Takes the two heaviest fluid lines of the wall.',
 'WOOD': 'Synthetic wood from heavy oil, and resin from wood.',
 'GLS': 'Glass from quartz, fibreglass board from glass + plastic.',
 'NIT': 'Silicon nitride from silicon powder + nitrogen (tiny flow, 14 /s).',
 'CRB': 'Carbon from coal + water, used by the basic components.',
 'BEC': 'Basic electronic components: the most used part (908 /s) from tinned cable + carbon.',
 'EC': 'Electronic components from plastic, tinned cable and wafers (620 /s).',
 'IE': 'Integrated electronics from plastic, sulfuric acid, tinned cable and wafers (336 /s).',
 'PE': 'Processing electronics from wafers, gilded cable, silicon nitride and sulfuric acid.',
 'BRD-E': 'Wooden, basic and cp-electronic circuit boards, then the electronic circuit (104 /s).',
 'BRD-A': 'Phenolic, circuit and cp-advanced boards, then the advanced circuit (32 /s). Largest consumer: 212 machines.',
 'BRD-P': 'Superior and cp-processing boards, then the processing unit.',
 'BRD-X': 'Multi-layer and cp-advanced-processing boards, then the advanced processing unit.',
 'FIN': 'Module case and the robot brain 4 itself, 1.0 /s. The product leaves here.'}
EXTRA = 16       # tiles added to every vertical gap between stacked blocks, only in this picture, so titles and dots fit
pos = {}
_colh = []
for c in F['columns']:
    y = 0
    for b in c:
        o = F['blocks'][b]; pos[b] = [o['x'], y, o['w'], o['h']]; y += o['h'] + 8 + EXTRA
    _colh.append(y - 8 - EXTRA)
H = max(_colh)
for c, ch in zip(F['columns'], _colh):
    for b in c: pos[b][1] += (H - ch) / 2
pos = {b: tuple(v) for b, v in pos.items()}
colcol = ['#d4e8ff', '#d9f2d3', '#ffe8c2']
col_of = {b: i for i, c in enumerate(F['columns']) for b in c}
X = lambda v: PADL + v * SC
Y = lambda v: PADT + v * SC
svg = []
svg.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{int(W * SC + PADL + PADR)}" height="{int(H * SC + PADT + PADB)}" font-family="Segoe UI, Arial, sans-serif">')
svg.append('<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="10" markerHeight="10" markerUnits="userSpaceOnUse" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#555"/></marker></defs>')
# wall
wx = F['wall_x']
svg.append(f'<rect x="{X(wx - 11)}" y="{Y(0)}" width="{22 * SC}" height="{H * SC}" fill="#eeeeee" stroke="#333" stroke-width="2"/>')
svg.append(f'<text x="{X(wx)}" y="{Y(0) - 22}" text-anchor="middle" font-size="15" font-weight="700" fill="{RED}">Boundary wall (supply spine)</text>')
svg.append(f'<text x="{X(wx)}" y="{Y(0) - 7}" text-anchor="middle" font-size="11" fill="#444">{WR["item_belts"]} item belts + {WR["fluid_lines"]} fluid lines, both directions</text>')
svg.append(f'<text transform="translate({X(wx)},{Y(H / 2)}) rotate(-90)" text-anchor="middle" font-size="13" fill="#666">raw plates, coal, quartz, gases, acids (infinite supply)</text>')
# flows first (under blocks)
def anchor(b, tx, ty):
    x, y, w, h = pos[b]; cx, cy = x + w / 2, y + h / 2
    dx, dy = tx - cx, ty - cy
    if dx == 0 and dy == 0: return cx, cy
    t = min((w / 2) / abs(dx) if dx else 1e9, (h / 2) / abs(dy) if dy else 1e9)
    return cx + dx * t, cy + dy * t
cen = {b: (p[0] + p[2] / 2, p[1] + p[3] / 2) for b, p in pos.items()}
big = sorted(F['edges'], key=lambda e: -e['belts'])
for e in F['edges']:
    s, d = e['src'], e['dst']
    x1, y1 = anchor(s, *cen[d]); x2, y2 = anchor(d, *cen[s])
    strong = e['belts'] >= 3
    svg.append(f'<line x1="{X(x1)}" y1="{Y(y1)}" x2="{X(x2)}" y2="{Y(y2)}" stroke="{"#444" if strong else "#999"}" stroke-opacity="{0.8 if strong else 0.35}" stroke-width="{min(6, 0.8 + e["belts"] * 0.45)}" marker-end="url(#ar)"/>')
# numbered tags on the heavy flows, placed where they do not cover a block, a red title or another tag
def pxbox(b):
    x, y, w, h = pos[b]; return (X(x), Y(y), X(x + w), Y(y + h))
boxes = {b: pxbox(b) for b in pos}
titles = {b: (boxes[b][0], boxes[b][1] - 19, boxes[b][0] + 7.2 * len(NAME[b]) + 6, boxes[b][1] - 1) for b in pos}
def hit(px, py, r, rect, m=0):
    return rect[0] - r - m < px < rect[2] + r + m and rect[1] - r - m < py < rect[3] + r + m
tags = []; placed = []
heavy = sorted([e for e in F['edges'] if e['belts'] >= 3], key=lambda e: (-e['belts'], e['src'], e['dst']))
for n, e in enumerate(heavy, 1):
    s_, d_ = e['src'], e['dst']
    x1, y1 = anchor(s_, *cen[d_]); x2, y2 = anchor(d_, *cen[s_])
    P1, P2 = (X(x1), Y(y1)), (X(x2), Y(y2)); ok = None
    for t in sorted([i / 50 for i in range(1, 50)], key=lambda v: abs(v - 0.5)):
        px, py = P1[0] + t * (P2[0] - P1[0]), P1[1] + t * (P2[1] - P1[1])
        if any(hit(px, py, 9, boxes[b], 2) for b in boxes): continue
        if any(hit(px, py, 9, titles[b]) for b in titles): continue
        if any(abs(px - qx) < 20 and abs(py - qy) < 20 for qx, qy in placed): continue
        ok = (px, py); break
    if ok is None: ok = (P1[0] + 0.5 * (P2[0] - P1[0]), P1[1] + 0.5 * (P2[1] - P1[1]))
    placed.append(ok); e['_tag'] = n
    tags.append(f'<g><circle cx="{ok[0]:.1f}" cy="{ok[1]:.1f}" r="9" fill="#222" stroke="white" stroke-width="1.5"/><text x="{ok[0]:.1f}" y="{ok[1] + 4:.1f}" text-anchor="middle" font-size="11" font-weight="700" fill="white">{n}</text></g>')
labels = tags
# blocks
for b, (x, y, w, h) in pos.items():
    o = F['blocks'][b]
    svg.append(f'<rect x="{X(x)}" y="{Y(y)}" width="{w * SC}" height="{h * SC}" fill="{colcol[col_of[b]]}" stroke="#333" stroke-width="1.4"/>')
    # red title above the box
    svg.append(f'<text x="{X(x) + 2}" y="{Y(y) - 5}" font-size="12.5" font-weight="700" fill="{RED}" paint-order="stroke" stroke="white" stroke-width="3.5" stroke-linejoin="round">{html.escape(NAME[b])}</text>')
    big_fs = 20 if w * SC > 150 else (15 if h * SC > 60 else 14)
    svg.append(f'<text x="{X(x + w / 2)}" y="{Y(y + h / 2) - 2}" text-anchor="middle" font-size="{big_fs}" font-weight="700" fill="#111">{b}</text>')
    if w * SC < 120 or h * SC < 60:
        svg.append(f'<text x="{X(x + w / 2)}" y="{Y(y + h) + 13}" text-anchor="middle" font-size="10.5" fill="#333" paint-order="stroke" stroke="white" stroke-width="3">{o["machines"]} machines, {o["mw"]} MW</text>')
    else:
        svg.append(f'<text x="{X(x + w / 2)}" y="{Y(y + h / 2) + 14}" text-anchor="middle" font-size="11" fill="#333">{o["machines"]} machines, {o["mw"]} MW</text>')
    if h * SC > 80: svg.append(f'<text x="{X(x + w / 2)}" y="{Y(y + h / 2) + 27}" text-anchor="middle" font-size="10" fill="#666">{w} x {h} tiles (estimate)</text>')
svg.extend(labels)
# power plant note
svg.append('</svg>')
SVG = '\n'.join(svg)

# legend rows
used_by = {}
for e in F['edges']:
    used_by.setdefault(e['src'], []).append((e['belts'], e['dst']))
wall_by = {}
_agg = {}
for p in F['boundary']:
    k = (p['dst'], p['item'], p['type']); _agg[k] = _agg.get(k, 0.0) + p['rate']
for (d, it, ty), r in _agg.items():
    wall_by.setdefault(d, []).append(dict(item=it, rate=r, belts=0 if ty == 'fluid' else math.ceil(r / 75 - 1e-9)))
SHORT = {'bob-': '', '-plate': '', 'ferric-chloride-solution': 'ferric chloride', 'petroleum-gas': 'petroleum gas', 'sulfuric-acid': 'sulfuric acid', 'nitric-acid': 'nitric acid', 'iron': 'iron'}
def short(n):
    n = n.replace('bob-', '').replace('-plate', ' plate').replace('-solution', '').replace('-', ' ')
    return n
rows = []
for ci, c in enumerate(F['columns']):
    for b in c:
        o = F['blocks'][b]
        wall = ', '.join(f"{short(p['item'])} {p['belts'] if p['belts'] else 'pipe'}{'' if not p['belts'] else ' belt' + ('s' if p['belts'] > 1 else '')}" for p in sorted(wall_by.get(b, []), key=lambda p: -p['rate'])) or 'nothing'
        feeds = ', '.join(f"{d} ({n})" for n, d in sorted(used_by.get(b, []), reverse=True)[:5]) or 'final product'
        rows.append(f'<tr><td><b>{b}</b></td><td style="color:{RED};font-weight:600">{html.escape(NAME[b])}</td><td>{html.escape(WHAT[b])}</td><td>{o["machines"]}</td><td>{html.escape(wall)}</td><td>{html.escape(feeds)}</td></tr>')

tot_belts = sum(e['belts'] for e in F['edges'])
def nm(i): return short(i)
flow_rows = ''.join(f"<tr><td><b>{e['_tag']}</b></td><td>{e['src']} to {e['dst']}</td><td>{e['belts']}</td><td>{html.escape('; '.join('%s %.0f/s' % (nm(i), r) for i, r in e['items']))}</td></tr>" for e in heavy)
BUILT_LIST = ', '.join(json.load(open('areas-v3-calibration.json'))['real']) if V3 else ''
_mt = F['machine_tiles']; _bb = F['bbox_tiles']; _bl = sum(o['w'] * o['h'] for o in F['blocks'].values())
SIZE_NOTE = ('Box sizes are strip area (the PC session\'s strip construction) times the built/strip factor measured on the generated slices; blocks that are already built (' + BUILT_LIST + ') use their real outlines. It is still <b>an estimate</b> until every slice is generated.' if V3
             else 'Everything is <b>an estimate</b> until real slice outlines replace it.')
_wg = F['wall_gap']; _ncol = len(F['columns'])
BULLETS = f'''<li><b>Why the wall is in the middle.</b> The search may put the wall at any gap between the columns. In every run so far (nine layouts: six for v2, three for v3) it chose an inner gap, never an outer edge: supply then leaves in both directions and no block is far from it. This layout has it in gap {_wg} of {_ncol + 1} (gap 0 is the west edge).</li>
<li><b>Why the gaps are wide.</b> Between the columns run corridors, one tile per belt that passes, plus a fixed margin. Machines cover only about {_mt / _bb:.0%} of the bounding box and the block outlines about {_bl / _bb:.0%}; the rest is corridors for the {sum(e['belts'] for e in F['edges'])} belts between blocks and the wall.</li>
<li><b>Fluids.</b> One wall line carries up to the tested 2,172 /s. Long supply runs should be copper-tungsten pipe-to-ground chains (27 tiles per pair, 2 fluid boxes), because a plain-pipe segment with 400 or more fluid boxes stopped all plants in the PC test; the run table in floorplan-{TAG}.md lists the boxes per run.</li>
<li><b>What is not shown.</b> The power plant (67 x 54 tiles, next to the factory, fed with coal and water at the boundary) and the exact belt routes. The vertical gaps between stacked boxes are drawn {EXTRA} tiles wider than the real 8 so the titles and dots fit; horizontal distances and box sizes are to scale.</li>'''
HTML = f'''<!doctype html><html><head><meta charset="utf-8"><style>
body{{font-family:"Segoe UI",Arial,sans-serif;margin:24px 30px;color:#222;background:#fff;width:{int(W * SC + PADL + PADR)}px}}
h1{{margin:0 0 4px 0;font-size:26px}} h2{{font-size:18px;margin:26px 0 8px 0}} p,li{{font-size:14px;line-height:1.45}}
table{{border-collapse:collapse;width:100%;font-size:12.5px}} td,th{{border:1px solid #bbb;padding:5px 7px;vertical-align:top}} th{{background:#f0f0f0;text-align:left}}
.sw{{display:inline-block;width:14px;height:14px;border:1px solid #333;vertical-align:-2px;margin-right:5px}}
</style></head><body>
<h1>Floorplan {TAG}, explained</h1>
<p>Top view of the planned factory for <b>1.0 robot brain 4 per second</b>. Every box is one <b>block</b>: a group of machines that make one family of products. The <span style="color:{RED};font-weight:700">red title</span> above a box says what the block makes, the black acronym inside is the name used in the tables, then machine count and power. Arrows show which block feeds which, line thickness is the number of full belts (75 items/s each); the {sum(1 for e in F['edges'] if e['belts'] >= 3)} heaviest flows carry a numbered dot explained in the table below the map, thin grey arrows are the lighter ones ({tot_belts} item belts between blocks in total). {SIZE_NOTE}</p>
<p><span class="sw" style="background:{colcol[0]}"></span>west column &nbsp; <span class="sw" style="background:{colcol[1]}"></span>middle column &nbsp; <span class="sw" style="background:{colcol[2]}"></span>east column &nbsp; <span class="sw" style="background:#eee"></span>boundary wall in the middle</p>
{SVG}
<h2>The heaviest flows (numbered dots on the map)</h2><table style="width:auto"><tr><th>Dot</th><th>Flow</th><th>Belts</th><th>Items</th></tr>{flow_rows}</table>
<h2>How to read it</h2>
<ul>
<li><b>Order of production.</b> Cable, wafers, plastic, wood, glass and solder (the raw-ish parts) feed the component blocks (BEC, EC, IE, PE). The components feed the four board lines (BRD-E, BRD-A, BRD-P, BRD-X), which make the circuits and units. FIN assembles the robot brain 4.</li>
{BULLETS}
</ul>
<h2>The blocks</h2>
<table><tr><th>Acronym</th><th>Makes</th><th>Details</th><th>Machines</th><th>Supplied by the wall</th><th>Feeds (belts)</th></tr>
{''.join(rows)}
</table>
</body></html>'''
open(f'floorplan-{TAG}-explained.html', 'w').write(HTML)
if '--no-png' not in sys.argv:
    js = '''const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1400, height: 1000 }, deviceScaleFactor: 2 });
await p.goto('file://' + process.argv[2]); await p.screenshot({ path: process.argv[3], fullPage: true, timeout: 90000 }); await b.close(); })();'''
    open('/tmp/shot_explained.js', 'w').write(js)
    root = subprocess.check_output(['npm', 'root', '-g']).decode().strip()
    subprocess.check_call(['node', '/tmp/shot_explained.js', os.path.abspath(f'floorplan-{TAG}-explained.html'), os.path.abspath(f'floorplan-{TAG}-explained.png')], env=dict(os.environ, NODE_PATH=root), timeout=180)
print('ok')
