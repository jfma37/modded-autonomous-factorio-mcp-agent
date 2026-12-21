#!/usr/bin/env python3
"""Belt and splitter simulation of a distributor module, the way the game behaves (not a max-flow).
Why: the whole-chain run of 2026-12-13 made 0.696 robot brains/s because the resin distributor passed the max-flow check but not the game.
A max-flow assumes items can be steered; a splitter cannot: it sends every item alternately to its two outputs, and when one output has no room,
to the other; it takes items alternately from its two inputs. With every belt backed up, that fairness decides who gets what.

Model (time steps of 1/60 s): every belt tile and every splitter half is a buffer of 8 items (two lanes of 4) that passes at most 75 items/s on.
Each step, from the bottom row up: the sinks take their demand from the last row; then each tile offers its content to the tiles below it.
A tile with two targets (a splitter) splits its offer evenly, and a target fed by two tiles (a splitter input pair) shares its free room evenly;
whatever one side cannot take goes to the other (water filling). Sources push their producer rate into the top row while there is room.
Result: items/s into each sink over the last `measure` seconds. A distributor passes when every sink gets its demand (within `tol`).

Graph from the module's own entities (south belts and splitters): a belt at (c, r) feeds (c, r + 1); a splitter at x = c + 1 on row r is the pair
of halves (c, r), (c + 1, r) with targets (c, r + 1) and (c + 1, r + 1) where those tiles hold an entity.
Usage: splitsim.py <dist module .json> --ins c:rate ... --outs c:demand ...   (or import and call simulate)."""
import json, math, sys, argparse, collections

CAP_ITEMS, RATE = 8.0, 75.0


def graph(ents):
    """node -> list of target nodes; node = (c, r). Splitter halves share their targets (both halves feed both outputs)."""
    tiles = {}
    for e in ents:
        x, y = e['position']['x'], e['position']['y']; r = int(math.floor(y))
        if e['name'].endswith('splitter'):
            c = int(round(x - 1.0)); tiles[(c, r)] = ('s', c); tiles[(c + 1, r)] = ('s', c)
        elif e['name'].endswith('transport-belt'):
            tiles[(int(math.floor(x)), r)] = ('b', None)
    nxt = {}
    for (c, r), (k, sc) in tiles.items():
        if k == 'b': nxt[(c, r)] = [(c, r + 1)] if (c, r + 1) in tiles else []
        else: nxt[(c, r)] = [t for t in ((sc, r + 1), (sc + 1, r + 1)) if t in tiles]
    return tiles, nxt


def waterfill(offers, rooms):
    """offers: {src: amount}, rooms: {dst: room}, edges src -> its dsts. Even split on both sides, leftovers redistributed. Returns {(src, dst): amount}."""
    moved = collections.defaultdict(float)
    for _ in range(6):
        prop = collections.defaultdict(dict)
        for s, (amt, dsts) in offers.items():
            live = [d for d in dsts if rooms[d] > 1e-9]
            if amt <= 1e-9 or not live: continue
            for d in live: prop[d][s] = amt / len(live)
        if not prop: break
        for d, ps in prop.items():
            room = rooms[d]; want = sum(ps.values())
            if want <= room + 1e-12: give = dict(ps)
            else:                                                     # share the room evenly; who wants less than a share gets all, the rest share what is left
                give = {}; left = dict(ps); rm = room
                while left:
                    share = rm / len(left); small = {s_: v for s_, v in left.items() if v <= share}
                    if not small:
                        for s_ in left: give[s_] = share
                        break
                    for s_, v in small.items(): give[s_] = v; rm -= v; del left[s_]
            for s, v in give.items():
                moved[(s, d)] += v; rooms[d] -= v
                amt, dsts = offers[s]; offers[s] = (amt - v, dsts)
    return moved


def simulate_py(ents, ins, outs, T=240.0, measure=60.0, dt=1 / 60):
    """ins: {column: items/s pushed into the top row}, outs: {column: demand items/s taken from the bottom row}. Returns {column: items/s delivered},
    averaged over the last `measure` seconds (the whole run if it is shorter)."""
    measure = min(measure, T)
    tiles, nxt = graph(ents)
    rows = sorted({r for _, r in tiles}); top, bot = rows[0], rows[-1]
    q = {t: 0.0 for t in tiles}; got = collections.Counter()
    order = sorted(tiles, key=lambda t: -t[1])
    steps = int(T / dt); mstart = int((T - measure) / dt)
    for k in range(steps):
        for c, dmd in outs.items():                                  # sinks
            t = (c, bot); take = min(q[t], dmd * dt, RATE * dt); q[t] -= take
            if k >= mstart: got[c] += take
        for r in reversed(rows[:-1]):                                # bottom-up: row r passes to row r + 1
            src = [t for t in order if t[1] == r]
            offers = {}
            for t in src:
                if not nxt[t]: continue
                if tiles[t][0] == 's':                               # a splitter half passes at most 75 /s, split over both outputs
                    offers[t] = (min(q[t], RATE * dt), nxt[t])
                else: offers[t] = (min(q[t], RATE * dt), nxt[t])
            rooms = {d: min(CAP_ITEMS - q[d], RATE * dt * (2 if tiles[d][0] == 's' else 1)) for t in src for d in nxt[t]}
            # a splitter output tile is fed by both halves of the splitter above it: the pair is one splitter, so merge the two halves' offers
            mv = waterfill(offers, rooms)
            for (s, d), v in mv.items(): q[s] -= v; q[d] += v
        for c, rate in ins.items():                                  # sources
            t = (c, top); add = min(rate * dt, CAP_ITEMS - q[t]); q[t] += add
    return {c: got[c] / measure for c in outs}


def check_module(mod_json, ins, outs, tol=0.005, **kw):
    ents = json.load(open(mod_json))['blueprint']['entities']
    res = simulate(ents, ins, outs, **kw)
    short = {c: (res[c], outs[c]) for c in outs if res[c] < outs[c] * (1 - tol)}
    return res, short


_LIB = None
def _lib():
    global _LIB
    if _LIB is None:
        import os, sys
        v2 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        if v2 not in sys.path: sys.path.insert(0, v2)
        import ctypes, native
        lib = native.load('splitsim')
        ip, dp, i, d = ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_double), ctypes.c_int, ctypes.c_double
        lib.sim.argtypes = [i, ip, ip, ip, ip, i, i, i, ip, dp, i, ip, dp, d, d, d, d, d, dp, dp]
        lib.sim.restype = i
        _LIB = lib
    return _LIB


def simulate(ents, ins, outs, T=240.0, measure=60.0, dt=1 / 60):
    """Same as simulate_py, in C (about 100 times faster)."""
    import ctypes
    measure = min(measure, T)
    tiles, nxt = graph(ents)
    nodes = sorted(tiles, key=lambda t: (t[1], t[0])); idx = {t: i for i, t in enumerate(nodes)}; n = len(nodes)
    rows = sorted({r for _, r in tiles}); top, bot = rows[0], rows[-1]
    I = lambda L: (ctypes.c_int * len(L))(*L); Dd = lambda L: (ctypes.c_double * len(L))(*L)
    tg = []
    for t in nodes:
        a = [idx[d] for d in nxt[t]] + [-1, -1]; tg += a[:2]
    oc = list(outs)
    q = (ctypes.c_double * n)(); got = (ctypes.c_double * len(oc))()
    rc = _lib().sim(n, I([t[1] for t in nodes]), I([len(nxt[t]) for t in nodes]), I(tg), I([1 if tiles[t][0] == 's' else 0 for t in nodes]), top, bot,
                    len(ins), I([idx[(c, top)] for c in ins]), Dd([float(v) for v in ins.values()]), len(oc), I([idx[(c, bot)] for c in oc]), Dd([float(outs[c]) for c in oc]),
                    T, measure, dt, CAP_ITEMS, RATE, q, got)
    if rc: raise ValueError('splitsim: out of memory' if rc == -2 else 'splitsim: the module graph or the run settings are invalid')
    return {c: got[j] for j, c in enumerate(oc)}


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('module'); ap.add_argument('--ins', nargs='+', required=True); ap.add_argument('--outs', nargs='+', required=True); ap.add_argument('--T', type=float, default=240)
    a = ap.parse_args()
    pr = lambda L: {int(s.split(':')[0]): float(s.split(':')[1]) for s in L}
    res, short = check_module(a.module, pr(a.ins), pr(a.outs), T=a.T)
    for c, v in sorted(res.items()): print(c, round(v, 2))
    print('short:', short)
