#!/usr/bin/env python3
"""Pictures of the three improvements of 2026-12-22: improvement_pictures.py (needs node with Playwright, like floorplan/render_explained.py)

Writes v2/gallery/improvements/*.png (one before/after chart per improvement) and the gallery steps M13 (factory with regrouped distributors) and M14 (whole network
with the faster start): v2/gallery/milestones/*.png and v2/gallery/explained/*.png. Every figure is read from the committed run files, the export manifest and
v2/measured/repeats/repeats.json; none is typed in here. The zoom in M13 reads the previous factory from git (commit PREVIOUS)."""
import base64, io, json, math, os, shutil, statistics, subprocess, sys, tempfile
from html import escape
from pathlib import Path

from PIL import Image

REPO = Path(__file__).resolve().parents[2]; V2 = REPO / 'v2'; G = V2 / 'gallery'
sys.path.insert(0, str(REPO / 'agent'))
from tesi.blueprint import load as load_blueprint

PREVIOUS = 'c5eef00'  # the last commit that exported the factory before the regrouping
RUNS = dict(factory_before='v2/measured/balancers/run2', factory_now='v2/measured/regroup/run2', network_before='v2/measured/stage2/rebuild', network_now='v2/measured/stage2/ramp-fix')
NOW, BEFORE, INK, MUTED, GRID, AXIS = '#257de0', '#8f8f8f', '#191919', '#666666', '#e7e7e7', '#c2c2c2'
RECIPE_GATE, BLOCK_GATE, MEAN_GATE = 0.995, 0.98, 0.995


def load(rel): return json.loads((REPO / rel).read_text(encoding='utf-8'))


RUN = {k: load(v + '/run.json') for k, v in RUNS.items()}
EXPORT = load('export/MANIFEST.json'); REPEATS = load('v2/measured/repeats/repeats.json')


def name(recipe): return recipe.removeprefix('bob-')


def ratios(run):
    r = run['recipes']; return {x['recipe']: x['ratio'] for x in r} if isinstance(r, list) else {k: v['ratio'] for k, v in r.items() if v['need']}


def blocks(run):
    """Mean rate of any ten measured minutes in a row, by their last minute (10 to 120); the lowest is the figure of the 10-window gate."""
    rate = [w['brains_per_s'] if 'brains_per_s' in w else w['brains'] / 60 for w in run['windows']]
    return [statistics.fmean(rate[i:i + 10]) for i in range(len(rate) - 9)]


def mean(run): return run['robot_brain_per_s']['mean'] if 'robot_brain_per_s' in run else run['mean_brains_s']


class Svg:
    def __init__(self, w, h): self.w, self.h, self.out = w, h, []
    def text(self, x, y, t, size=14, color=MUTED, anchor='start', weight=400): self.out.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{color}" text-anchor="{anchor}" font-weight="{weight}">{escape(str(t))}</text>')
    def line(self, x1, y1, x2, y2, color=GRID, width=1, dash=''): self.out.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="{width}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>')
    def dot(self, x, y, color, r=5.5): self.out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r + 2}" fill="#fff"/><circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>')
    def path(self, pts, color, width=2): self.out.append('<polyline fill="none" stroke-linejoin="round" stroke-linecap="round" stroke="%s" stroke-width="%s" points="%s"/>' % (color, width, ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts)))
    def html(self): return f'<svg width="{self.w}" height="{self.h}" viewBox="0 0 {self.w} {self.h}">{"".join(self.out)}</svg>'


def key(items): return '<div class="key">' + ''.join(f'<span><i style="background:{c}"></i>{escape(t)}</span>' for c, t in items) + '</div>'


def chart(title, sub, legend, svg, source): return f'<div class="chart"><h1>{escape(title)}</h1><p>{escape(sub)}</p>{key(legend)}{svg.html()}<p class="src">{escape(source)}</p></div>'


def recipes_chart():
    b, n = ratios(RUN['factory_before']), ratios(RUN['factory_now']); rows = sorted((r for r in b if b[r] < RECIPE_GATE), key=lambda r: b[r])
    lo, hi = 0.985, 1.005; left, right, top, step = 300, 40, 34, 34; s = Svg(1100, top + step * len(rows) + 44); X = lambda v: left + (v - lo) / (hi - lo) * (s.w - left - right); foot = top + step * len(rows)
    for i in range(5):
        v = lo + 0.005 * i; s.line(X(v), top - 6, X(v), foot); s.text(X(v), foot + 22, f'{v:.1%}', 13, anchor='middle')
    s.line(X(RECIPE_GATE), top - 6, X(RECIPE_GATE), foot, MUTED, 1.5, '6 4'); s.text(X(RECIPE_GATE), top - 14, f'gate {RECIPE_GATE:.1%}', 13, anchor='middle')
    for i, r in enumerate(rows):
        y = top + step * (i + .5); s.text(left - 18, y + 5, name(r), 14, INK, 'end'); s.line(X(b[r]), y, X(n[r]), y, AXIS, 2); s.dot(X(b[r]), y, BEFORE); s.dot(X(n[r]), y, NOW)
    worst = min(n, key=n.get)
    return chart(f'Factory: {len(rows)} recipes were short of their need, now {sum(v < RECIPE_GATE for v in n.values()) or "none"}', f'Output of each recipe as a share of its need, mean of 120 measured minutes. Shown are the recipes that were under the gate; the lowest of all {len(n)} recipes is now {name(worst)} at {n[worst]:.1%}.',
                 [(BEFORE, 'before: old distributor groups'), (NOW, 'now: four distributors regrouped')], s, f"Improvement 1. Runs {RUNS['factory_before']} and {RUNS['factory_now']}, one run each.")


def start_chart():
    b, n = blocks(RUN['network_before']), blocks(RUN['network_now']); lo, hi = 0.90, 1.08; left, right, top = 64, 100, 16; s = Svg(1100, 430); foot = s.h - 56
    X = lambda i: left + (i + 10) / 120 * (s.w - left - right); Y = lambda v: foot - (v - lo) / (hi - lo) * (foot - top)
    for i in range(10):
        v = lo + 0.02 * i; s.line(left, Y(v), s.w - right, Y(v), AXIS if not i else GRID); s.text(left - 10, Y(v) + 5, f'{v:.2f}', 13, anchor='end')
    for i in range(0, 121, 10): s.text(X(i - 10), foot + 22, i, 13, anchor='middle')
    s.text((left + s.w - right) / 2, foot + 46, 'measured minute at the end of the ten minutes (the measurement starts about 10 minutes after the cold start)', 13, anchor='middle')
    s.line(left, Y(BLOCK_GATE), s.w - right, Y(BLOCK_GATE), MUTED, 1.5, '6 4'); s.text(s.w - right + 8, Y(BLOCK_GATE) + 5, f'gate {BLOCK_GATE}', 13)
    for v, c in ((b, BEFORE), (n, NOW)):
        s.path([(X(i), Y(q)) for i, q in enumerate(v)], c)
        k = v.index(min(v)); s.dot(X(k), Y(v[k]), c); s.text(X(k) - 11, Y(v[k]) + 16, f'{v[k]:.3f}', 14, INK, 'end', 600)
    return chart(f'Whole network: the dip after a cold start is smaller, {min(n):.3f} instead of {min(b):.3f}', 'Robot brains per second, mean of the last ten minutes. The gate of 0.98 is still missed; the higher rate of the old build in the second hour came partly from stock.',
                 [(BEFORE, 'before'), (NOW, 'now: silicon plates behind one balancer, 3 more electrolysers')], s, f"Improvement 2. Runs {RUNS['network_before']} and {RUNS['network_now']}, one run each. Crude oil topped up by script.")


def repeats_chart():
    s = Svg(1100, 246); left, gap, top, step = 130, 100, 40, 84; width = (s.w - left - gap - 30) / 2
    old = {'factory': [e['run'] for e in REPEATS['factory']['earlier']], 'stage2': [e['run'] for e in REPEATS['stage2']['earlier']]}; foot = top + 2 * step
    panels = [('Mean over two hours, /s', 'brains_s', 0.994, 1.004, 0.002, MEAN_GATE, 3), ('Lowest ten minutes, /s', 'lowest_block', 0.92, 1.00, 0.02, BLOCK_GATE, 2)]
    for p, (title, m, lo, hi, tick, gate, d) in enumerate(panels):
        x0 = left + p * (width + gap); X = lambda v: x0 + (v - lo) / (hi - lo) * width
        s.text(x0, 14, title, 15, INK, weight=600)
        for i in range(round((hi - lo) / tick) + 1): v = lo + tick * i; s.line(X(v), top, X(v), foot); s.text(X(v), foot + 22, f'{v:.{d}f}', 13, anchor='middle')
        s.line(X(gate), top, X(gate), foot, MUTED, 1.5, '6 4'); s.text(X(gate), top - 7, f'gate {gate}', 13, anchor='middle')
        for i, k in enumerate(('factory', 'stage2')):
            y = top + step * (i + .5); a = REPEATS[k]['summary'][m]
            if not p: s.text(left - 18, y, 'Factory' if k == 'factory' else 'Network', 15, INK, 'end', 600); s.text(left - 18, y + 18, f"{a['n']} runs", 13, anchor='end')
            for run in old[k]:
                r = load(run); s.dot(X(min(blocks(r)) if m == 'lowest_block' else mean(r)), y - 24, BEFORE)
            for r in REPEATS[k]['runs']:
                if not r['copy_of'] and not r['excluded']: s.dot(X(r[m]), y - 5, NOW)
            lo_, hi_ = a['ci95']; s.line(X(lo_), y + 18, X(hi_), y + 18, INK, 2); s.line(X(a['mean']), y + 11, X(a['mean']), y + 25, INK, 3)
    f, n = (REPEATS[k]['summary'] for k in ('factory', 'stage2'))
    return chart(f"Repeated runs: the mean moves by about {max(f['brains_s']['sd'], n['brains_s']['sd']):.1%}, the network dip comes back every time", 'Each dot is one run of two hours. The runs of one build differ only in the extra seconds before the power plant starts.',
                 [(NOW, 'exported build, one dot per run'), (BEFORE, 'earlier builds, one run each'), (INK, 'mean and its 95% confidence interval')], s, 'Improvement 3. v2/measured/repeats; three factory runs were identical and count as one.')


def uri(img):
    buf = io.BytesIO(); img.save(buf, 'PNG'); return 'data:image/png;base64,' + base64.b64encode(buf.getvalue()).decode()


def zoom(tmp, item='dist:bob-basic-electronic-components', px=8, pad=5, w=40, h=26):
    """The same distributor in the previous and in the exported factory, cut out of a large render."""
    out = []
    for tag in ('before', 'now'):
        d = V2 / 'assembly'
        if tag == 'before':
            d = tmp / 'previous'; d.mkdir()
            for f in ('final.txt', 'final_routes.json'): (d / f).write_bytes(subprocess.check_output(['git', 'show', f'{PREVIOUS}:v2/assembly/{f}'], cwd=REPO))
        png = tmp / f'{tag}.png'; subprocess.check_call([sys.executable, 'render.py', str(d / 'final.txt'), str(d / 'final_routes.json'), str(png), str(px)], cwd=V2 / 'assembly', stdout=subprocess.DEVNULL)
        x, y = json.loads((d / 'final_routes.json').read_text())['place'][item]; ox, oy = origin(d / 'final.txt')
        out.append(Image.open(png).crop(((x - ox - pad) * px, (y - oy - pad) * px, (x - ox - pad + w) * px, (y - oy - pad + h) * px)))
    return out


def origin(txt):
    """Tile at the top left corner of render.py's picture."""
    e = load_blueprint(str(txt))['blueprint']['entities']; return tuple(math.floor(min(q['position'][k] for q in e)) - 2 for k in 'xy')


def explained(step, date, title, intro, picture, marks, numbers, extra=''):
    """marks: (x, y in pixels of the picture, text, box or None)."""
    w, h = picture.size; pins = ''.join(f'<b class="pin" style="left:{x / w:.2%};top:{y / h:.2%}">{i}</b>' + (f'<u style="left:{b[0] / w:.2%};top:{b[1] / h:.2%};width:{(b[2] - b[0]) / w:.2%};height:{(b[3] - b[1]) / h:.2%}"></u>' if b else '') for i, (x, y, _, b) in enumerate(marks, 1))
    items = ''.join(f'<li><b class="n">{i}</b><span>{escape(t)}</span></li>' for i, (_, _, t, _) in enumerate(marks, 1))
    chips = [('#a5a5a5', 'production machine'), ('#d7cd78', 'inserter'), ('#f09628', 'splitter / balancer'), ('#cdd7e6', 'belt tiles'), ('#c828a0', 'routed belts, one colour per item'), ('#285ae6', 'pipes'), ('#5a5a5a', 'boiler / turbine'), ('#dc1e1e', 'substation')]
    table = '<table><tr><th></th><th>before</th><th>now</th></tr>' + ''.join(f'<tr><td>{escape(a)}</td><td>{escape(b)}</td><td>{escape(c)}</td></tr>' for a, b, c in numbers) + '</table>'
    return f'<div class="step"><h1>{step} ({date}): {escape(title)}, explained</h1><p class="intro">{escape(intro)}</p>{key(chips)}<div class="cols"><div class="pic"><img src="{uri(picture)}">{pins}</div><div class="side"><h2>What changed (numbers are on the picture)</h2><ol>{items}</ol><h2>Key numbers</h2>{table}{extra}</div></div></div>'


def figures(k):
    r = RUN[k]; f = 'power_MW' in r; q = ratios(r)
    return dict(mean=f'{mean(r):.4f}', low=f'{min(blocks(r)):.3f}', short=str(sum(v < RECIPE_GATE for k_, v in q.items() if not k_.startswith('void'))), mw=f"{r['power_MW']['mean'] if f else r['mw_mean']:,.0f}", q=q)


def m13(tmp):
    pic = Image.open(V2 / 'assembly' / 'final.png').convert('RGB')
    E = EXPORT['factory']['stats']; b, n = figures('factory_before'), figures('factory_now'); place = load('v2/assembly/final_routes.json')['place']; ox, oy = origin(V2 / 'assembly' / 'final.txt')
    ents = load_blueprint(str(V2 / 'assembly' / 'final.txt'))['blueprint']['entities']; S = pic.width / (math.ceil(max(e['position']['x'] for e in ents)) + 2 - ox)
    marks = []
    for item, text in (('bob-basic-electronic-components', 'Basic electronic components: groups now mix large and small consumers.'), ('bob-circuit-board', 'Circuit boards: regrouped in the same way.'), ('bob-superior-circuit-board', 'Superior circuit boards: regrouped.'), ('bob-silicon-wafer', 'Silicon wafers: regrouped.')):
        x, y = place['dist:' + item]; px, py = (x - ox) * S, (y - oy) * S; marks.append((px - 16, py + 6, text, None))
    old, new = zoom(tmp); extra = f'<h2>Distributor 1, before and now</h2><div class="zoom"><figure><img src="{uri(old)}"><figcaption>before</figcaption></figure><figure><img src="{uri(new)}"><figcaption>now</figcaption></figure></div><p>Orange blocks are splitters. A balancer cannot pass items to its neighbour, so what counts is the spare supply of each group.</p>'
    rows = [('Robot brains /s, mean of 2 hours', b['mean'], n['mean']), ('Lowest ten minutes /s', b['low'], n['low']), ('Recipes under 99.5% of need', b['short'], n['short']), ('Power, MW', b['mw'], n['mw']), ('Size, tiles', PREV['size'], f"{E['width']} x {E['height']}"), ('Entities', PREV['entities'], f"{E['entities']:,}")]
    return explained('M13', '12-22', 'Factory with regrouped distributors', 'Four splitter distributors were grouped again so that no group of consumers runs with almost no spare supply. Everything else in the factory follows the same plan; the belts were routed again.', pic, marks, rows, extra), pic


def m14():
    pic = Image.open(V2 / 'stage2' / 'final_s2.png').convert('RGB'); E = EXPORT['whole_network']['stats']; b, n = figures('network_before'), figures('network_now')
    place = load('v2/stage2/final_s2_report.json')['place']; W = E['width']; S = 2; legend = pic.width - W * S
    sys.path.insert(0, str(V2 / 'stage2')); import kpi2
    from tesi.validate import load_sizes
    X0, Y0, _, _ = kpi2.extent(load_blueprint(str(V2 / 'stage2' / 'final_s2.txt'))['blueprint']['entities'], load_sizes(str(REPO / 'data' / 'all-items.json')), load('v2/stage2/final_s2_setup.json'))
    extra_machines = load('v2/data/design.json')['extra_machines']; marks = []
    for bid, text in (('dist2:bob-silicon-plate', 'Silicon plates: one balancer for all seven belts, so every wafer machine gets the same spare supply.'), ('s2:bob-water-electrolysis', f"Water electrolysis: {extra_machines['bob-water-electrolysis']} more electrolysers, because sulfur ran short of oxygen."),
                      ('s2:bob-pure-water', f"Pure water: {extra_machines['bob-pure-water']} more machine to feed them."), ('factory', 'The factory inside is the regrouped one of step M13, placed unchanged.')):
        x, y, w, h, _ = place[bid]; box = (legend + (x - X0 - 4) * S, (y - Y0 - 4) * S, legend + (x + w - X0 + 4) * S, (y + h - Y0 + 4) * S)
        marks.append((box[0] - 28 if bid != 'factory' else box[0] + 30, box[1] + 6 if bid != 'factory' else (box[1] + box[3]) / 2, text, None if bid == 'factory' else box))
    sulfur = [f"{f['q']['bob-sulfur-3']:.1%}" for f in (b, n)]
    rows = [('Robot brains /s, mean of 2 hours', b['mean'], n['mean']), ('Lowest ten minutes /s (gate 0.98)', b['low'], n['low']), ('Sulfur, share of need', *sulfur), ('Recipes under 99.5% of need', b['short'], n['short']), ('Power, MW', b['mw'], n['mw']), ('Size, tiles', PREV['size2'], f"{E['width']} x {E['height']}"), ('Entities', PREV['entities2'], f"{E['entities']:,}")]
    extra = '<p>Measured from a cold start. The dip is smaller but still under the gate, in every repeated run. Crude oil was topped up by script.</p>'
    return explained('M14', '12-22', 'Whole network with a faster start', 'Two causes held back the first hour after a cold start: silicon plates were shared out unevenly, and sulfur ran short of oxygen. Both were removed and the regrouped factory was put inside.', pic, marks, rows, extra), pic


def previous():
    m = json.loads(subprocess.check_output(['git', 'show', f'{PREVIOUS}:export/MANIFEST.json'], cwd=REPO)); f, g = m['factory']['stats'], m['whole_network']['stats']
    return dict(size=f"{f['width']} x {f['height']}", entities=f"{f['entities']:,}", size2=f"{g['width']} x {g['height']}", entities2=f"{g['entities']:,}")


CSS = '''*{box-sizing:border-box}body{margin:0;background:#fff;color:#191919;font:15px/1.45 Inter,"Segoe UI",system-ui,sans-serif}.chart{width:1180px;padding:32px 40px 24px}.chart h1{font-size:24px;line-height:1.25;margin:0 0 6px}.chart p{margin:0 0 14px;color:#666;max-width:960px}
.key{display:flex;flex-wrap:wrap;gap:6px 22px;margin:0 0 16px;color:#191919;font-size:14px}.key span{display:flex;align-items:center;gap:8px}.key i{width:12px;height:12px;border-radius:3px;display:block}.chart svg{display:block;font-family:inherit}.chart .src{font-size:13px;margin:10px 0 0}
.step{width:1400px;padding:36px}.step>h1{font-size:30px;margin:0 0 8px}.intro{max-width:1000px;font-size:17px;margin:0 0 14px}.cols{display:flex;gap:30px;align-items:flex-start}.pic{position:relative;flex:0 0 890px;border:1px solid #c2c2c2}.pic img{width:100%;display:block}
.pin,.n{background:#111;color:#fff;border:2px solid #fff;border-radius:50%;width:28px;height:28px;display:flex;align-items:center;justify-content:center;font-size:15px}.pin{position:absolute;transform:translate(-50%,-50%);box-shadow:0 0 0 1px #111}.n{flex:0 0 28px}.pic u{position:absolute;border:2px solid #111;box-shadow:0 0 0 2px #fff;text-decoration:none}
.side{flex:1}.side h2{font-size:18px;color:#b00000;margin:0 0 8px}.side ol{list-style:none;margin:0 0 20px;padding:0}.side li{display:flex;gap:10px;margin:0 0 9px}table{border-collapse:collapse;width:100%;margin:0 0 20px;font-size:14px}td,th{padding:5px 6px;border-bottom:1px solid #e7e7e7;text-align:right;font-variant-numeric:tabular-nums}td:first-child{text-align:left}
.zoom{display:flex;gap:10px}.zoom figure{margin:0;flex:1}.zoom img{width:100%;border:1px solid #c2c2c2}figcaption{font-size:13px;color:#666}'''
SHOT = '''const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1400, height: 900 }, deviceScaleFactor: 2 });
for (const [html, png] of JSON.parse(process.argv[2])) { await p.goto('file://' + html); await p.locator('body > div').screenshot({ path: png }); }
await b.close(); })();'''

PREV = previous()


def main():
    for d in ('improvements', 'explained', 'milestones'): (G / d).mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t); jobs = []; a, pa = m13(tmp); b, pb = m14()
        for rel, body in {'improvements/1_factory-recipes.png': recipes_chart(), 'improvements/2_network-cold-start.png': start_chart(), 'improvements/3_repeat-runs.png': repeats_chart(), 'explained/M13_explained.png': a, 'explained/M14_explained.png': b}.items():
            page = tmp / (Path(rel).stem + '.html'); page.write_text(f'<!doctype html><meta charset="utf-8"><style>{CSS}</style><body>{body}</body>', encoding='utf-8'); jobs.append([str(page), str(G / rel)])
        (tmp / 'shot.js').write_text(SHOT); root = subprocess.check_output(['npm', 'root', '-g'], text=True).strip()
        subprocess.check_call(['node', str(tmp / 'shot.js'), json.dumps(jobs)], env=dict(os.environ, NODE_PATH=root), timeout=180)
    shutil.copy(V2 / 'assembly' / 'final.png', G / 'milestones' / 'M13_2026-12-22_factory-regrouped-distributors.png'); shutil.copy(V2 / 'stage2' / 'final_s2.png', G / 'milestones' / 'M14_2026-12-22_stage2-faster-start.png')
    print(*(j[1] for j in jobs), sep='\n')


if __name__ == '__main__':
    main()
