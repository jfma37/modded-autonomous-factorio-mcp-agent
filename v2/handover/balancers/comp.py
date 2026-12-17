"""Compendium -> library of balancer modules (entities relative to top-left, flowing SOUTH after a 180 degree turn), with input/output tiles."""
import sys, re, json, math, collections
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from lib import load, flat
DV = {0: (0, -1), 4: (1, 0), 8: (0, 1), 12: (-1, 0)}
def norm(name):
    return name
def parse_label(l):
    m = re.match(r'\s*(\d+)[-x+](\d+)\s*(?:\[(\d+)x(\d+)\])?\s*(.*)', l)
    if not m: return None
    return int(m[1]), int(m[2]), m[5]
def analyse(ents):
    """Return (tiles dict, inputs, outputs). tile -> entity; splitters occupy two tiles. North flow in the source."""
    T = {}
    for e in ents:
        x, y = e['position']['x'], e['position']['y']; d = e.get('direction', 0)
        if e['name'].endswith('splitter'):
            if d in (0, 8): T[(math.floor(x - .5), math.floor(y))] = e; T[(math.floor(x + .5), math.floor(y))] = e
            else: T[(math.floor(x), math.floor(y - .5))] = e; T[(math.floor(x), math.floor(y + .5))] = e
        else: T[(math.floor(x), math.floor(y))] = e
    return T
if __name__ == '__main__':
    d = load(); lib = []
    for path, bp in flat(d):
        l = bp.get('label', ''); p = parse_label(l)
        if p is None: continue
        ents = bp.get('entities', [])
        if not ents or any(not (e['name'].startswith('express-') ) for e in ents): continue
        lib.append(dict(path=list(path), label=l, n=p[0], m=p[1], tags=p[2], ents=len(ents)))
    print(len(lib)); c = collections.Counter((x['n'], x['m']) for x in lib); print(sorted(c.items()))

def rotated(ents):
    """180 degrees: flow north -> south. Positions relative; returns entities with integer-grid tiles and direction."""
    T = analyse(ents)
    xs = [t[0] for t in T]; ys = [t[1] for t in T]; x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    W, H = x1 - x0 + 1, y1 - y0 + 1; out = []
    for e in ents:
        e2 = {k: v for k, v in e.items() if k != 'entity_number'}
        x, y = e['position']['x'] - x0, e['position']['y'] - y0
        e2['position'] = dict(x=W - x, y=H - y)
        e2['direction'] = (e.get('direction', 0) + 8) % 16
        e2['name'] = 'bob-ultimate-' + e['name'].replace('express-', '')
        out.append(e2)
    return out, W, H
def ports(ents, W, H):
    T = analyse(ents)
    fed = set(); 
    for t, e in T.items():
        d = e.get('direction', 0); vx, vy = DV[d]
        if e['name'].endswith('underground-belt'):
            if e.get('type', 'input') == 'input':
                # exit: next output of same direction along the line
                for k in range(1, 12):
                    q = (t[0] + vx * k, t[1] + vy * k); f = T.get(q)
                    if f and f['name'].endswith('underground-belt') and f.get('type') == 'output' and f.get('direction', 0) == d: fed.add(q); break
                continue
        fed.add((t[0] + vx, t[1] + vy))
        if e['name'].endswith('splitter'): pass
    ins = sorted(t for t in T if t not in fed and t[1] == 0)
    outs = sorted(t for t, e in T.items() if (t[0] + DV[e.get('direction', 0)][0], t[1] + DV[e.get('direction', 0)][1]) not in T and t[1] == H - 1 and e.get('direction', 0) == 8)
    return sorted({t[0] for t in ins}), sorted({t[0] for t in outs})
