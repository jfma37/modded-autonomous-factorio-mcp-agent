#!/usr/bin/env python3
"""Picture of the final assembly: render.py <out>.json <out>_routes.json <png> [px per tile]
Blocks grey (labelled), distributors orange, lane packers violet, routed belts coloured per net, underground belt spans thin, pipes blue,
pipe-to-ground spans dashed blue, wall sources black dots, substations red squares."""
import json, sys, math, colorsys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
import model as Mo
from tesi.validate import load_sizes
from tesi.blueprint import load as load_blueprint  # reads the committed .txt string

bp_path, routes_path, png = sys.argv[1], sys.argv[2], sys.argv[3]
S = int(sys.argv[4]) if len(sys.argv) > 4 else 3
R = json.load(open(routes_path)); W, H = R['W'], R['H']
ents = load_blueprint(bp_path)['blueprint']['entities']
xs = [e['position']['x'] for e in ents]; ys = [e['position']['y'] for e in ents]
X0, Y0 = math.floor(min(xs)) - 2, math.floor(min(ys)) - 2; X1, Y1 = math.ceil(max(xs)) + 2, math.ceil(max(ys)) + 2
img = Image.new('RGB', ((X1 - X0) * S, (Y1 - Y0) * S + 18), 'white'); d = ImageDraw.Draw(img)
P = lambda x, y: ((x - X0) * S, (y - Y0) * S)
sizes = load_sizes(Mo.os.path.join(Mo.REPO, 'data', 'all-items.json'))
d.rectangle([P(0, 0), P(W, H)], outline=(150, 150, 150))
place = R['place']
# block boxes from their entities: rebuild by occupancy of block tiles is heavy; use the placement and block sizes from the routes file when present
for e in ents:
    n = e['name']; x, y = e['position']['x'], e['position']['y']
    w, h = sizes.get(n, (1, 1))
    if e.get('direction', 0) in (4, 12): w, h = h, w
    box = [P(x - w / 2, y - h / 2), P(x + w / 2, y + h / 2)]
    if 'electronics-machine' in n or 'assembling-machine' in n or 'furnace' in n or 'chemical-plant' in n: d.rectangle(box, fill=(165, 165, 165))
    elif n in ('bob-boiler-5', 'bob-steam-turbine-3'): d.rectangle(box, fill=(90, 90, 90))
    elif 'inserter' in n: d.rectangle(box, fill=(215, 205, 120))
    elif n == 'bob-ultimate-splitter': d.rectangle(box, fill=(240, 150, 40))
    elif n == 'bob-substation-4': d.rectangle(box, fill=(220, 30, 30))
    elif 'electric-pole' in n: d.rectangle(box, fill=(150, 60, 60))
    elif n == 'ee-infinity-loader': d.rectangle(box, fill=(0, 0, 0))
    elif n in ('pipe', 'infinity-pipe', 'bob-copper-tungsten-pipe-to-ground', 'pipe-to-ground', 'bob-pump-4'): d.rectangle(box, fill=(40, 90, 230))
    elif n == 'bob-ultimate-transport-belt' or n == 'bob-ultimate-underground-belt': d.rectangle(box, fill=(205, 215, 230))
# routed belts on top, one colour per net
for k, path in R['belts'].items():
    h = (int(k) * 0.618) % 1; col = tuple(int(255 * c) for c in colorsys.hsv_to_rgb(h, 0.85, 0.8))
    pts = [P(x + .5, y + .5) for x, y, dd, kd in path]
    for i in range(len(path) - 1):
        w = 1 if path[i][3] == 1 else max(1, S - 1)
        d.line([pts[i], pts[i + 1]], fill=col, width=w)
for k, pieces in R['fluids'].items():
    pts = [P(t[0] + .5, t[1] + .5) for kind, t, dd in pieces]
    for i in range(len(pts) - 1):
        d.line([pts[i], pts[i + 1]], fill=(40, 90, 230), width=1)
for bid, (ox, oy) in place.items():
    if ':' in bid and not bid.startswith(('dist', 'pack')):
        d.text(P(ox + 1, oy + 1), bid.split(':')[1][:18], fill=(0, 0, 0))
d.text((4, (Y1 - Y0) * S + 3), f'tesi v2 final assembly, factory area {W} x {H} tiles (plant to the west)', fill=(0, 0, 0))
img.save(png)
print(png, img.size)
