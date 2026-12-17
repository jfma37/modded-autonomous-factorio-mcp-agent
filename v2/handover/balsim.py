"""Generic belt/underground/splitter network simulation (items, lane-blind like splitsim), any direction. Same water-filling rules as v2/handover/splitsim.py."""
import os, sys, math, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from splitsim import waterfill, RATE, CAP_ITEMS
DV = {0: (0, -1), 4: (1, 0), 8: (0, 1), 12: (-1, 0)}
def build(ents):
    """tiles -> entity; graph nxt: node -> [targets]. Node = tile (x, y)."""
    T = {}
    for e in ents:
        x, y, d = e['position']['x'], e['position']['y'], e.get('direction', 0)
        if e['name'].endswith('splitter'):
            if d in (0, 8): ts = [(math.floor(x - .5), math.floor(y)), (math.floor(x + .5), math.floor(y))]
            else: ts = [(math.floor(x), math.floor(y - .5)), (math.floor(x), math.floor(y + .5))]
            for t in ts: T[t] = ('s', d, ts)
        elif e['name'].endswith('underground-belt'): T[(math.floor(x), math.floor(y))] = ('u', d, e.get('type', 'input'))
        else: T[(math.floor(x), math.floor(y))] = ('b', d, None)
    def accepts(t, frm_dir, src):
        """tile t accepts an item arriving from `src` moving in direction frm_dir"""
        k = T.get(t)
        if not k: return False
        if k[0] == 'u':
            if k[2] == 'output': return False          # an exit takes nothing from outside
            return k[1] != (frm_dir + 8) % 16          # entrance: not from its front
        if k[0] == 'b': return k[1] != (frm_dir + 8) % 16
        return k[1] == frm_dir                         # splitter: only from behind
    nxt = {}
    for t, k in T.items():
        kind, d, extra = k; vx, vy = DV[d]
        if kind == 'u' and extra == 'input':
            ex = None
            for j in range(2, 14):
                q = (t[0] + vx * j, t[1] + vy * j); f = T.get(q)
                if f and f[0] == 'u' and f[2] == 'output' and f[1] == d: ex = q; break
            nxt[t] = [ex] if ex else []
        elif kind == 'u': q = (t[0] + vx, t[1] + vy); nxt[t] = [q] if accepts(q, d, t) else []
        elif kind == 'b': q = (t[0] + vx, t[1] + vy); nxt[t] = [q] if accepts(q, d, t) else []
        else:
            outs = []
            for s in extra:
                q = (s[0] + vx, s[1] + vy)
                if accepts(q, d, s): outs.append(q)
            nxt[t] = outs
    return T, nxt
def levels(nxt):
    lv = {}; sys.setrecursionlimit(100000)
    def f(t):
        if t in lv: return lv[t]
        lv[t] = 0; m = 0
        for q in nxt[t]: m = max(m, f(q) + 1)
        lv[t] = m; return m
    for t in nxt: f(t)
    return lv
def simulate(ents, ins, outs, T=60.0, measure=20.0, dt=1 / 60):
    """ins {tile: rate}, outs {tile: demand}. dt coarse (1/20 s) to be quick; rates per step scale with dt."""
    tiles, nxt = build(ents); lv = levels(nxt)
    byl = collections.defaultdict(list)
    for t in tiles: byl[lv[t]].append(t)
    q = {t: 0.0 for t in tiles}; got = collections.Counter(); steps = int(T / dt); ms = int((T - measure) / dt)
    srcs = {t: r for t, r in ins.items()}
    for k in range(steps):
        for t, dm in outs.items():
            take = min(q[t], dm * dt, RATE * dt); q[t] -= take
            if k >= ms: got[t] += take
        for L in sorted(byl):
            offers = {}; rooms = {}
            for t in byl[L]:
                if nxt[t]:
                    offers[t] = (min(q[t], RATE * dt), nxt[t])
                    for d in nxt[t]: rooms[d] = min(CAP_ITEMS - q[d], RATE * dt * (2 if tiles[d][0] == 's' else 1))
            for (s, d), v in waterfill(offers, rooms).items(): q[s] -= v; q[d] += v
        for t, r in srcs.items(): q[t] += min(r * dt, CAP_ITEMS - q[t])
    return {t: got[t] / measure for t in outs}
