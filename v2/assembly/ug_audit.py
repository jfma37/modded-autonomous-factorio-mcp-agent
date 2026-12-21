"""Audit of underground belt and pipe-to-ground pairs: what lies under each span (game pairing rule: first same-name entity on the line).
Usage (from the repo root): python3 v2/assembly/ug_audit.py <blueprint.json> agent data/all-items.json"""
import json, sys, math, collections
sys.path.insert(0, sys.argv[2])
from tesi.validate import load_sizes
from tesi.blueprint import load as load_blueprint  # reads the committed .txt string
bp = load_blueprint(sys.argv[1])['blueprint']; ents = bp['entities']
sizes = load_sizes(sys.argv[3])
occ = {}
for e in ents:
    w, h = sizes.get(e['name'], (1, 1)); x0 = math.floor(e['position']['x'] - w / 2 + 1e-6); y0 = math.floor(e['position']['y'] - h / 2 + 1e-6)
    for i in range(w):
        for j in range(h): occ[(x0 + i, y0 + j)] = e
V = {0: (0, -1), 4: (1, 0), 8: (0, 1), 12: (-1, 0)}
OPP = {0: 8, 8: 0, 4: 12, 12: 4}
def run(belt):
    st = collections.Counter(); spans = []; under_kinds = collections.Counter()
    for e in ents:
        if belt and not ('underground-belt' in e['name'] and e.get('type', 'input') == 'input'): continue
        if not belt and e['name'] != 'pipe-to-ground': continue
        d = e.get('direction', 0); dd = d if belt else OPP[d]; vx, vy = V[dd]
        x, y = math.floor(e['position']['x']), math.floor(e['position']['y']); under = []; ok = False
        for k in range(1, 25):
            o = occ.get((x + vx * k, y + vy * k))
            if o is not None and o['name'] == e['name'] and o.get('direction', 0) in (d, OPP[d]): ok = True; break
            under.append(o['name'] if o else None)
        if not ok: st['unpaired'] += 1; continue
        if not under: st['adjacent'] += 1
        elif all(u is None for u in under): st['nothing under'] += 1
        elif any(u is None for u in under): st['partly empty'] += 1
        else: st['fully covered'] += 1
        spans.append(len(under)); under_kinds.update(set(u for u in under if u))
    return st, spans, under_kinds
for belt in (True, False):
    st, sp, uk = run(belt)
    print('belt pairs' if belt else 'ptg ends (2 per pair)', sum(st.values()), dict(st), 'mean gap', round(sum(sp) / max(1, len(sp)), 2), 'under:', uk.most_common(5))
