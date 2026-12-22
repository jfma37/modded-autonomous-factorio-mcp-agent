#!/usr/bin/env python3
"""v2 final assembly: places the 26 tested blocks, 32 distributors and 46 lane packers (place.py), routes every belt and fluid net between their
ports (fluids: pipe-to-ground chains, Python A*; belts: router.cpp, negotiated congestion), and writes the whole factory as one blueprint.
Usage (from v2/assembly): assemble.py [--channel 20] [--side-gap 8] [--out final]"""
import argparse, ctypes, collections, heapq, json, math, os, sys, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
import native
import model as Mo
from tesi.underground import partner
import place as Pl
import routecache as RC
UG_PEN, UG_GAP = float(os.environ.get('UG_PEN', 3.0)), float(os.environ.get('UG_GAP', 1.0))      # underground belt: fixed + per tile passed under; at gap >= 1 a surface belt is never dearer than going under
STALL_ITERS, STALL_REACH, STALL_PRES = 8, 8, 3.0          # belt router: when and how it leaves a stalled negotiation (route_belts, stall_from)
PTG_PEN, PTG_GAP = float(os.environ.get('PTG_PEN', 4.0)), float(os.environ.get('PTG_GAP', 1.0))   # same for pipe-to-ground
from model import DIRV, OPP, BELT, UG, PTG, PIPE, IPIPE, EELOADER, LOADER, VOID, UG_REACH, PTG_REACH, ent_tiles

D4 = [0, 4, 8, 12]                                   # 16-way directions of the router's 0..3
VEC4 = [(0, -1), (1, 0), (0, 1), (-1, 0)]


def lib():
    L = native.load('router')
    P = np.ctypeslib.ndpointer
    L.route.restype = ctypes.c_int
    L.route.argtypes = [ctypes.c_int, ctypes.c_int, P(np.uint8), P(np.int32), P(np.int32), P(np.int32), P(np.int32), P(np.float32), P(np.float32), P(np.float32),
                        ctypes.c_int, ctypes.c_float, ctypes.c_float, ctypes.c_float, ctypes.c_float, ctypes.c_float, ctypes.c_float,
                        ctypes.c_int, P(np.int32), P(np.float32), ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int,
                        ctypes.c_int, P(np.int32), ctypes.c_int, ctypes.c_int]
    return L


class Grid:
    def __init__(self, W, H):
        self.W, self.H = W, H
        self.blk = np.zeros(W * H, np.uint8)               # 1 surface, 2 horizontal underground belt axis, 4 vertical
        self.owner = np.full(W * H, -1, np.int32)         # tile reserved for one net (port access tiles)
        self.ent = {}                                      # tile -> (owner tag, entity) of static entities
        self.fa = set()                                    # tiles a static fluid connection points into
        self.pax = {'H': set(), 'V': set()}                # tiles under a static or routed pipe-to-ground span, per axis
        self.ptg_line = {'H': set(), 'V': set()}           # tiles holding a pipe-to-ground, per axis of its underground side

    def idx(self, x, y): return y * self.W + x
    def inside(self, x, y): return 0 <= x < self.W and 0 <= y < self.H


def static_grid(blocks, W, H, sizes, protos, recipes):
    G = Grid(W, H); ents = []
    for b in blocks.values():
        own = set()
        for e in b.ents:
            g = dict(e); g['position'] = dict(x=e['position']['x'] + b.ox, y=e['position']['y'] + b.oy); g.pop('entity_number', None)
            ents.append((b, g)); own.update(ent_tiles(g, sizes))
        b._tiles = own
    for b, e in ents:
        for t in ent_tiles(e, sizes):
            if not G.inside(*t): raise SystemExit(f'{b.id}: entity outside the grid at {t}')
            i = G.idx(*t)
            if G.blk[i] & 1: raise SystemExit(f'overlap at {t}: {b.id} {e["name"]} and {G.ent.get(t)}')
            G.blk[i] |= 1; G.ent[t] = (b.id, e['name'])
    access = set()
    for b in blocks.values():
        for p in b.ports:
            if p['kind'] == 'belt' or p['dir'] == 'in': access.add(b.access(p)[0])
    tile_ent = {}
    for b, e in ents:
        for t in ent_tiles(e, sizes): tile_ent[t] = (b, e)
    for b, e in ents:
        pr = protos.get(e['name'], {}); ty = pr.get('_type'); d = e.get('direction', 0); x, y = math.floor(e['position']['x']), math.floor(e['position']['y'])
        if ty == 'underground-belt' and e.get('type', 'input') == 'input':
            vx, vy = DIRV[d]
            found = partner(x, y, d, e['name'], pr.get('max_distance', 5), lambda i, j: tile_ent[i, j][1] if (i, j) in tile_ent else None)
            if found:
                bit = 2 if d in (4, 12) else 4
                for j in range(0, found[1] + 1): G.blk[G.idx(x + vx * j, y + vy * j)] |= bit
        if ty == 'pipe-to-ground':
            ud = (d + 8) % 16; ax = 'H' if ud in (4, 12) else 'V'; G.ptg_line[ax].add((x, y))
            vx, vy = DIRV[ud]; md = next((c.get('max_underground_distance', 11) for c in pr.get('fluid_box', {}).get('pipe_connections', []) if c.get('connection_type') == 'underground'), 11)
            for k in range(1, md + 1):
                o = tile_ent.get((x + vx * k, y + vy * k))
                if o and protos.get(o[1]['name'], {}).get('_type') == 'pipe-to-ground' and (o[1].get('direction', 0) + 8) % 16 == OPP[ud]:
                    for j in range(0, k + 1): G.pax[ax].add((x + vx * j, y + vy * j))
                    break
        # fronts of belt-like entities that leave their block (other than through an output port) are forbidden to routed nets
        fronts = []
        if ty == 'transport-belt' or (ty == 'underground-belt' and e.get('type', 'input') == 'output') or ty == 'splitter':
            vx, vy = DIRV[d]; fronts = [(tx + vx, ty_ + vy) for tx, ty_ in ent_tiles(e, sizes)]
        for t in fronts:
            if t not in b._tiles and t not in access and G.inside(*t): G.blk[G.idx(*t)] |= 1
        if ty == 'inserter':
            pv = e.get('pickup_position') or Mo.rot(pr['pickup_position'], d); dv = e.get('drop_position') or Mo.rot(pr['insert_position'], d)
            pv = (pv['x'], pv['y']) if isinstance(pv, dict) else pv; dv = (dv['x'], dv['y']) if isinstance(dv, dict) else dv
            for v in (pv, dv):
                t = (math.floor(e['position']['x'] + v[0]), math.floor(e['position']['y'] + v[1]))
                if t not in b._tiles and G.inside(*t): G.blk[G.idx(*t)] |= 1
        # fluid connections pointing out of the entity
        if ty in ('pipe', 'infinity-pipe'):
            for vx, vy in DIRV.values(): G.fa.add((x + vx, y + vy))
        elif ty == 'pipe-to-ground':
            vx, vy = DIRV[d]; G.fa.add((x + vx, y + vy))
        elif ty == 'pump':
            for t in ent_tiles(e, sizes):
                for vx, vy in DIRV.values(): G.fa.add((t[0] + vx, t[1] + vy))
        elif 'crafting_speed' in pr and pr.get('fluid_boxes'):
            for fb in pr['fluid_boxes']:
                for pc in fb.get('pipe_connections', []):
                    if 'position' not in pc: continue
                    lp = Mo.rot(pc['position'], d); vx, vy = DIRV[(pc['direction'] + d) % 16]
                    G.fa.add((math.floor(e['position']['x'] + lp[0] + vx), math.floor(e['position']['y'] + lp[1] + vy)))
    G.fa = {t for t in G.fa if G.inside(*t) and t not in G.ent}
    return G


def perimeter(G):
    """(tile, inward 0..3 direction) for every perimeter tile."""
    out = []
    for x in range(G.W):
        out.append(((x, 0), 2)); out.append(((x, G.H - 1), 0))
    for y in range(G.H):
        out.append(((0, y), 1)); out.append(((G.W - 1, y), 3))
    return out


def ptg_inside_own_span(pieces):
    """Pipe-to-ground tiles of this path that stand inside another span of the same path (the pairing check and the game scan along the line)."""
    spans = []
    for i, (kind, t, d) in enumerate(pieces):
        if kind == 'entrance':
            ex = pieces[i + 1][1]; spans.append((i, set((x, y) for x in range(min(t[0], ex[0]), max(t[0], ex[0]) + 1) for y in range(min(t[1], ex[1]), max(t[1], ex[1]) + 1))))
    bad = []
    for j, (kind, t, d) in enumerate(pieces):
        if kind not in ('entrance', 'exit'): continue
        for i, tiles in spans:
            if j in (i, i + 1): continue
            if tuple(t) in tiles: bad.append(tuple(t))
    return bad


# ---------------------------------------------------------------- fluids
def route_fluids(G, nets, blocks, log):
    """Surface pipes first. A net that cannot get through (earlier nets walled it in) moves to the front and everything is routed again."""
    cache = RC.cache_dir()                                             # a fluid routing that took minutes is reused when nothing it depends on changed
    cf = None
    if cache:
        cf = os.path.join(cache, 'fluids_%s.npz' % RC.key(G, nets, blocks, (PTG_PEN, PTG_GAP, PTG_REACH, VEC4),
                                                          (route_fluids, _route_fluids, perimeter, ptg_inside_own_span)))
        hit = RC.load(cf, G, log)
        if hit: log(f'fluids: reused {cf}'); return hit[0]
    snap = (G.owner.copy(), G.blk.copy(), {k: set(v) for k, v in G.pax.items()}, {k: set(v) for k, v in G.ptg_line.items()})
    first = []
    while True:
        out = _route_fluids(G, nets, blocks, log, first)
        miss = [n['id'] for n in nets if n['kind'] == 'fluid' and n['id'] not in out and n['id'] not in first]
        if not miss or len(first) > 12:
            if cf: RC.save(cf, G, out)
            return out
        first += miss; log(f'fluid nets {miss} could not get through: routing them first and starting again')
        G.owner[:], G.blk[:] = snap[0], snap[1]; G.pax.update({k: set(v) for k, v in snap[2].items()}); G.ptg_line.update({k: set(v) for k, v in snap[3].items()})


def _route_fluids(G, nets, blocks, log, first=()):
    """Sequential A*: pieces are pipe-to-ground pairs (entrance travelling g, exit k <= 27 tiles further) and plain pipes at corners.
    A plain pipe (and the infinity pipe at the source) connects on all four sides, so none may touch another net's pipe or a static fluid connection."""
    fl = [n for n in nets if n['kind'] == 'fluid']
    plain = {}                                                         # tile -> net id of routed plain/infinity pipes
    used = set()                                                       # tiles holding routed fluid pieces
    out = {}
    def sinkinfo(n):
        b = blocks[n['dst'][1]]; p = b.port(n['dst'][2]); return b.access(p)[0]
    order = sorted(fl, key=lambda n: (n['id'] not in first, first.index(n['id']) if n['id'] in first else 0, -min(sinkinfo(n)[0], G.W - 1 - sinkinfo(n)[0], sinkinfo(n)[1], G.H - 1 - sinkinfo(n)[1])))
    per = perimeter(G)
    for n in order:
      goal = sinkinfo(n); nid = n['id']; avoid = set(); pen, gap = PTG_PEN, PTG_GAP        # surface pipes first; cheap pipe-to-ground only for a net that cannot get through otherwise
      for attempt in range(6):
          def free(t):
              if not G.inside(*t) or t in used or t in avoid: return False
              i = G.idx(*t)
              return not (G.blk[i] & 1) and (G.owner[i] < 0 or G.owner[i] == nid)
          def plain_ok(t, prev):
              if t in G.fa and t != goal: return False
              for vx, vy in VEC4:
                  m = (t[0] + vx, t[1] + vy)
                  if m == prev: continue
                  if m in plain and plain[m] != nid: return False
              return True
          h = lambda t: 0.3 * (abs(t[0] - goal[0]) + abs(t[1] - goal[1]))
          openq = []; best = {}; par = {}
          for (t, d) in per:
              if free(t) and plain_ok(t, None):
                  s = (t, d); best[s] = 1.0; par[s] = None; heapq.heappush(openq, (1.0 + h(t), 1.0, s, 'src'))
          found = None; exp = 0
          while openq:
              f, g, s, how = heapq.heappop(openq)
              if g > best.get(s, 1e18) + 1e-9: continue
              (t, d) = s
              if t == goal and d == 2: found = s; break
              exp += 1
              if exp > 400000: break
              vx, vy = VEC4[d]; q = (t[0] + vx, t[1] + vy)
              if not free(q): continue
              # plain pipe at q
              if plain_ok(q, t):
                  for k, d2 in ((0, d), (0.2, (d + 1) % 4), (0.2, (d + 3) % 4)):
                      s2 = (q, d2); g2 = g + 1.0 + k
                      if g2 < best.get(s2, 1e18): best[s2] = g2; par[s2] = (s, 'pipe'); heapq.heappush(openq, (g2 + h(q), g2, s2, 'pipe'))
              # pipe-to-ground pair: entrance at q travelling d, exit at r
              ax = 'H' if d in (1, 3) else 'V'
              if q in G.pax['H'] or q in G.pax['V']: continue           # a pipe-to-ground inside any other span could steal its pairing
              for k in range(1, PTG_REACH + 1):
                  r = (q[0] + vx * k, q[1] + vy * k)
                  if not G.inside(*r) or r in G.pax[ax] or r in G.ptg_line['H'] or r in G.ptg_line['V']: break
                  if not free(r) or r in G.pax['H'] or r in G.pax['V']: continue
                  s2 = (r, d); g2 = g + pen + gap * (k - 1)
                  if g2 < best.get(s2, 1e18): best[s2] = g2; par[s2] = (s, ('ptg', q)); heapq.heappush(openq, (g2 + h(r), g2, s2, 'ptg'))
          if found is None:
              if (pen, gap) != (2.0, 0.25): pen, gap = 2.0, 0.25; log(f'fluid net {nid}: no surface route, allowing cheap pipe-to-ground'); continue
              log(f'fluid net {nid} {n["items"]} to {n["dst"][1]}: no route'); break
          # walk back
          pieces = []; s = found
          while True:
              pr = par[s]
              if pr is None: pieces.append(('source', s[0], s[1])); break
              ps, how = pr
              if how == 'pipe': pieces.append(('pipe', s[0], s[1]))
              else: pieces.append(('exit', s[0], s[1])); pieces.append(('entrance', how[1], s[1]))
              s = ps
          pieces.reverse()
          rep = [t for t, c in collections.Counter(tuple(t) for _, t, _ in pieces).items() if c > 1] + ptg_inside_own_span(pieces)
          if rep:
              avoid |= set(rep); log(f'fluid net {nid}: path crosses itself at {rep}, retrying'); continue
          for kind, t, d in pieces:
              used.add(t); G.owner[G.idx(*t)] = nid
              if kind in ('pipe', 'source'): plain[t] = nid
          for i, (kind, t, d) in enumerate(pieces):
              if kind == 'entrance':
                  ex = pieces[i + 1][1]; ax = 'H' if d in (1, 3) else 'V'
                  xs = range(min(t[0], ex[0]), max(t[0], ex[0]) + 1); ys = range(min(t[1], ex[1]), max(t[1], ex[1]) + 1)
                  for x in xs:
                      for y in ys: G.pax[ax].add((x, y))
                  G.ptg_line[ax].add(t); G.ptg_line[ax].add(ex)
          out[nid] = pieces
          break
    for t in used: G.blk[G.idx(*t)] |= 1
    return out


_FT = {}
def fluid_temp(fluid):
    """default_temperature of the fluid prototype: an infinity pipe set to another temperature is dropped on import (2026-12-13 run: 27 of 31 sources lost at 15)."""
    if not _FT:
        d = json.load(open(os.path.join(Mo.REPO, 'data', 'all-items.json')))
        for sec in ('vanilla', 'modified_vanilla', 'added'):
            for n, p in d.get(sec, {}).get('fluid', {}).items(): _FT[n] = p.get('default_temperature', 15)
    return _FT[fluid]


def fluid_entities(pieces, fluid):
    es = []
    for kind, (x, y), d in pieces:
        pos = dict(x=x + .5, y=y + .5)
        if kind == 'source': es.append(dict(name=IPIPE, position=pos, infinity_settings=dict(name=fluid, percentage=1, mode='at-least', temperature=fluid_temp(fluid))))
        elif kind == 'pipe': es.append(dict(name=PIPE, position=pos))
        elif kind == 'entrance': es.append(dict(name=PTG, position=pos, direction=(D4[d] + 8) % 16))   # surface side faces back
        elif kind == 'exit': es.append(dict(name=PTG, position=pos, direction=D4[d]))
    return es


# ---------------------------------------------------------------- belts
def route_belts(G, nets, blocks, L, log, iters=60, seed_order=None, stall_from=60):
    bn = [n for n in nets if n['kind'] == 'belt']
    W, H = G.W, G.H
    occS = np.zeros(W * H, np.int32); occH = np.zeros(W * H, np.int32); occV = np.zeros(W * H, np.int32)
    hS = np.zeros(W * H, np.float32); hH = np.zeros(W * H, np.float32); hV = np.zeros(W * H, np.float32)
    per = perimeter(G)
    spec = {}
    for n in bn:
        if n['src'][0] == 'block':
            b = blocks[n['src'][1]]; (sx, sy), din = b.access(b.port(n['src'][2])); din = D4.index(din)
            st = [(sx, sy, din, 0.0), (sx, sy, (din + 1) % 4, 0.2), (sx, sy, (din + 3) % 4, 0.2)]
            G.owner[G.idx(sx, sy)] = n['id']
        else:
            st = None                                                  # wall: any perimeter tile
        b = blocks[n['dst'][1]]; (gx, gy), gd = b.access(b.port(n['dst'][2]))
        if G.owner[G.idx(gx, gy)] not in (-1, n['id']): raise SystemExit(f"access tile {(gx, gy)} shared by nets {G.owner[G.idx(gx, gy)]} and {n['id']}")
        G.owner[G.idx(gx, gy)] = n['id']
        spec[n['id']] = (st, (gx, gy, D4.index(gd)))
    for nid, (st, (gx, gy, gd)) in spec.items():
        if G.blk[G.idx(gx, gy)] & 1: raise SystemExit(f'net {nid}: goal tile {(gx, gy)} is blocked')
    paths, usage = {}, {}
    out = np.zeros(4 * 20000, np.int32)
    def add_usage(nid, path, sign):
        S_, Hh, Vv = [], [], []
        for i, (x, y, d, k) in enumerate(path):
            S_.append(G.idx(x, y))
            if k == 1:
                x2, y2 = path[i + 1][0], path[i + 1][1]
                for xx in range(min(x, x2), max(x, x2) + 1):
                    for yy in range(min(y, y2), max(y, y2) + 1): (Hh if d in (1, 3) else Vv).append(G.idx(xx, yy))
        for arr, lst in ((occS, S_), (occH, Hh), (occV, Vv)):
            np.add.at(arr, np.array(lst, np.int64), sign) if lst else None
        return (S_, Hh, Vv)
    def route_one(n, pres):
        st, (gx, gy, gd) = spec[n['id']]
        if st is None:                                                 # loader on a perimeter tile p, first belt on p + inward, straight on
            cand = []
            for t, d in per:
                q = (t[0] + VEC4[d][0], t[1] + VEC4[d][1]); i, j = G.idx(*t), G.idx(*q)
                if not (G.blk[i] & 1) and G.owner[i] in (-1, n['id']) and not (G.blk[j] & 1) and G.owner[j] in (-1, n['id']):
                    cand.append((q, d, 0.5 + (1 + hS[i]) * (1 + pres * occS[i])))
            starts = np.array([[q[0], q[1], d] for q, d, _ in cand], np.int32).ravel(); sc = np.array([c for _, _, c in cand], np.float32)
            box = (0, 0, W - 1, H - 1)
        else:
            starts = np.array([[a, b, c] for a, b, c, _ in st], np.int32).ravel(); sc = np.array([c for _, _, _, c in st], np.float32)
            m = 40; xs = [st[0][0], gx]; ys = [st[0][1], gy]
            box = (max(0, min(xs) - m), max(0, min(ys) - m), min(W - 1, max(xs) + m), min(H - 1, max(ys) + m))
        for attempt in range(2):
            k = L.route(W, H, G.blk, G.owner, occS, occH, occV, hS, hH, hV, n['id'], pres, 0.15, UG_PEN, UG_GAP, 0.72, 1.0,
                        len(sc), starts, sc, gx, gy, gd, box[0], box[1], box[2], box[3], UG_REACH, out, out.size, 3000000)
            if k > 0: break
            if k == -3: raise ValueError(f"router rejected the arguments for net {n['id']} (direction outside 0..3 or bad sizes)")
            box = (0, 0, W - 1, H - 1)
        if k <= 0: return None
        path = [tuple(int(v) for v in out[4 * i:4 * i + 4]) for i in range(k)]
        if st is None:
            x, y, d, _ = path[0]; path.insert(0, (x - VEC4[d][0], y - VEC4[d][1], d, 0))
        return path
    order = sorted(bn, key=lambda n: (n['src'][0] != 'wall', -abs(spec[n['id']][1][1])))
    pres = 0.5; t0 = time.time(); failed = []; least, since = None, 0
    if iters < 1: raise ValueError(f'route_belts needs at least one iteration, got {iters}')
    for it in range(iters):
        if it == 0: todo = order
        else:
            over = set(np.nonzero(occS > 1)[0].tolist()); overH = set(np.nonzero(occH > 1)[0].tolist()); overV = set(np.nonzero(occV > 1)[0].tolist())
            todo = [n for n in order if n['id'] in usage and (set(usage[n['id']][0]) & over or set(usage[n['id']][1]) & overH or set(usage[n['id']][2]) & overV)]
            todo += [n for n in order if n['id'] not in usage]
            if least is None or nover < least: least, since = nover, it
            elif it >= stall_from and it - since >= STALL_ITERS:
                # The last few nets only swap places: the price of sharing has grown so large that the history of a tile no longer counts, and the belts
                # around them never move. Route everything near the spot again, at a low price. Layouts that converge before stall_from are not affected.
                near = lambda i: any(abs(i % W - o % W) <= STALL_REACH and abs(i // W - o // W) <= STALL_REACH for o in over | overH | overV)
                wake = {n['id'] for n in todo}; todo = [n for n in order if n['id'] in wake or n['id'] in usage and any(near(i) for k in range(3) for i in set(usage[n['id']][k]))]
                log(f'iteration {it}: stalled at {nover} overused, routing {len(todo)} nets near them again'); pres = STALL_PRES; since = it
        failed = []
        for n in todo:
            if n['id'] in usage: add_usage(n['id'], paths[n['id']], -1); del usage[n['id']]
            p = route_one(n, pres)
            if p is None:
                failed.append(n['id'])
                if n['id'] in paths: paths[n['id']] = None                 # drop the stale path, keep the net's place in the output order
                continue
            paths[n['id']] = p; usage[n['id']] = add_usage(n['id'], p, +1)
        for fid in failed: nn = next(x for x in bn if x['id'] == fid); log(f'  belt net {fid} {nn.get("items")} {nn["src"]} -> {nn["dst"]}: no route')
        nover = int((occS > 1).sum() + (occH > 1).sum() + (occV > 1).sum())
        log(f'iteration {it}: rerouted {len(todo)}, failed {len(failed)}, overused {nover} (S {int((occS > 1).sum())}, H {int((occH > 1).sum())}, V {int((occV > 1).sum())}), pres {pres:.2f}, {time.time() - t0:.0f} s')
        if nover == 0 and not failed: break
        hS[occS > 1] += 0.6; hH[occH > 1] += 0.6; hV[occV > 1] += 0.6
        pres *= 1.5
    for arr, nm, k in ((occS, 'S', 0), (occH, 'H', 1), (occV, 'V', 2)):              # what is still overused, and by which nets
        for i in np.nonzero(arr > 1)[0].tolist():
            log(f'  overused {nm} tile {(i % W, i // W)}: nets {[nid for nid, u in usage.items() if i in u[k]]}, path count {[sum(1 for t in usage[nid][k] if t == i) for nid, u in usage.items() if i in u[k]]}')
    return {k: v for k, v in paths.items() if v is not None}, failed, int((occS > 1).sum() + (occH > 1).sum() + (occV > 1).sum())


def belt_entities(path, wall_items=None):
    es = []
    for i, (x, y, d, k) in enumerate(path):
        pos = dict(x=x + .5, y=y + .5)
        if i == 0 and wall_items:
            it = list(wall_items) * (2 if len(wall_items) == 1 else 1)
            es.append(dict(name=EELOADER, position=pos, direction=D4[d], type='output', filters=[dict(index=1, name=it[0]), dict(index=2, name=it[1])]))
        elif k == 0: es.append(dict(name=BELT, position=pos, direction=D4[d]))
        else: es.append(dict(name=UG, position=pos, direction=D4[d], type='input' if k == 1 else 'output'))
    return es


def emit(blocks, nets, fl, paths, extra):
    """Entities of the whole factory with fresh entity numbers; block wires renumbered. tags[i] = what entity i belongs to."""
    ents, wires, tags = [], [], []
    def put(e, tag):
        e = dict(e); e['entity_number'] = len(ents) + 1; ents.append(e); tags.append(tag); return e['entity_number']
    for b in blocks.values():
        num = {}
        for e in b.ents:
            g = dict(e); g['position'] = dict(x=e['position']['x'] + b.ox, y=e['position']['y'] + b.oy)
            num[e.get('entity_number')] = put(g, ('block', b.id))
        for a, ca, c, cc in b.wires: wires.append([num[a], ca, num[c], cc])
    byid = {n['id']: n for n in nets}
    for nid, pieces in fl.items():
        for e in fluid_entities(pieces, byid[nid]['items'][0]): put(e, ('net', nid))
    for nid, path in paths.items():
        n = byid[nid]
        for e in belt_entities(path, n['src'][1] if n['src'][0] == 'wall' else None): put(e, ('net', nid))
    for e in extra: put(e, ('extra', e['name']))
    return ents, wires, tags


def foreign_feeds(ents, tags, sizes, protos, blocks, nets, paths):
    """Every routed belt entity must be fed only by its own net (or its source port / loader), and must feed only its own next entity
    (or its goal port). Returns error strings."""
    tile = {}
    for i, e in enumerate(ents):
        for t in ent_tiles(e, sizes): tile[t] = i
    errs = []
    byid = {n['id']: n for n in nets}
    for i, e in enumerate(ents):
        ty = protos.get(e['name'], {}).get('_type')
        if ty not in ('transport-belt', 'splitter') and not (ty == 'underground-belt' and e.get('type') == 'output') and not (ty in ('loader', 'loader-1x1') and e.get('type') == 'output'): continue
        vx, vy = DIRV[e.get('direction', 0)]
        for (x, y) in ent_tiles(e, sizes):
            j = tile.get((x + vx, y + vy))
            if j is None or j == i: continue
            a, b = tags[i], tags[j]
            if a == b: continue
            if b[0] == 'net':                                   # something feeds a routed tile: only its source may
                n = byid[b[1]]; first = paths[b[1]][0]
                if (x + vx, y + vy) != (first[0], first[1]) or not (a[0] == 'block' and n['src'][0] == 'block' and n['src'][1] == a[1]):
                    errs.append(f"{e['name']}#{i + 1} ({a}) feeds net {b[1]} at {(x + vx, y + vy)}")
            elif a[0] == 'net':                                 # a routed tile feeds something else: only its goal
                n = byid[a[1]]
                if not (b[0] == 'block' and n['dst'][1] == b[1]) and not (b[0] == 'extra'):
                    errs.append(f"net {a[1]} feeds {ents[j]['name']}#{j + 1} ({b})")
    return errs


def pairing_errors(ents, tags, sizes, protos):
    """Underground belts and pipes-to-ground pair with the first entity of the same name on their line (any facing): that partner must face
    the right way and belong to the same net or block. Catches a routed underground slipped between the ends of another pair."""
    tile = {}
    for i, e in enumerate(ents):
        for t in ent_tiles(e, sizes): tile[t] = i
    errs = []
    for i, e in enumerate(ents):
        ty = protos.get(e['name'], {}).get('_type')
        if ty == 'underground-belt' and e.get('type', 'input') == 'input':
            d = e.get('direction', 0); reach = protos[e['name']].get('max_distance', 5)
            x, y = math.floor(e['position']['x']), math.floor(e['position']['y'])
            found = partner(x, y, d, e['name'], reach, lambda i_, j_: ents[tile[i_, j_]] if (i_, j_) in tile else None)
            if found is None: errs.append(f"{e['name']}#{i + 1} ({tags[i]}) has no partner facing back within {reach}")
            else:
                hit = tile[x + DIRV[d][0] * found[1], y + DIRV[d][1] * found[1]]
                if tags[hit] != tags[i]: errs.append(f"{e['name']}#{i + 1} ({tags[i]}) pairs with #{hit + 1} of {tags[hit]}")
            continue
        elif ty == 'pipe-to-ground':
            d = (e.get('direction', 0) + 8) % 16                                       # underground side
            reach = next((c.get('max_underground_distance', 11) for c in protos[e['name']].get('fluid_box', {}).get('pipe_connections', []) if c.get('connection_type') == 'underground'), 11)
        else: continue
        vx, vy = DIRV[d]; x, y = math.floor(e['position']['x']), math.floor(e['position']['y']); hit = None
        for k in range(1, reach + 1):
            j = tile.get((x + vx * k, y + vy * k))
            if j is not None and ents[j]['name'] == e['name']: hit = j; break
        ok = hit is not None and (ents[hit].get('direction', 0) + 8) % 16 == OPP[d]
        if not ok: errs.append(f"{e['name']}#{i + 1} ({tags[i]}) has no partner facing back within {reach}")
        elif tags[hit] != tags[i]: errs.append(f"{e['name']}#{i + 1} ({tags[i]}) pairs with #{hit + 1} of {tags[hit]}")
    return errs


def add_power(ents, wires, tags, sizes, reach, W, H, log, step=30, G=None, cover=None):
    """bob-substation-4 grid (wire 36, supply 18) on free 2x2 spots every `step` tiles; then every pole network that is still apart gets
    bob-medium-electric-pole-4 links (wire 15) towards the nearest pole of the main network."""
    from tesi.wires import wire_poles, _poles, _groups, _find
    SUB, MED = 'bob-substation-4', 'bob-medium-electric-pole-4'
    occ = set()
    for e in ents:
        for t in ent_tiles(e, sizes): occ.add(t)
    if G is not None:
        for i in np.nonzero((G.blk & 1) | (G.owner >= 0))[0].tolist(): occ.add((i % G.W, i // G.W))
    def put(name, x, y):
        e = dict(name=name, position=dict(x=x, y=y), entity_number=len(ents) + 1); ents.append(e); tags.append(('power', name))
        for t in ent_tiles(e, sizes): occ.add(t)
    def free2(x, y): return all((x + i, y + j) not in occ for i in (0, 1) for j in (0, 1))
    for gy in range(step // 2, H, step):
        for gx in range(step // 2, W, step):
            for r in range(0, 9):
                spots = [(gx + dx, gy + dy) for dx in range(-r, r + 1) for dy in range(-r, r + 1) if max(abs(dx), abs(dy)) == r]
                hit = next((s for s in spots if 0 <= s[0] < W - 1 and 0 <= s[1] < H - 1 and free2(*s)), None)
                if hit: put(SUB, hit[0] + 1, hit[1] + 1); break
    if cover:                                  # cover = (supply, consumers): a consumer no grid substation reaches (the grid spot was taken by a route) gets a substation of its own nearby
        import re
        for msg in powered(ents, sizes, *cover):
            e = ents[int(re.search(r'#(\d+)', msg).group(1)) - 1]; ex, ey = math.floor(e['position']['x']), math.floor(e['position']['y']); hit = None
            for r in range(0, 13):
                spots = [(ex + dx, ey + dy) for dx in range(-r, r + 1) for dy in range(-r, r + 1) if max(abs(dx), abs(dy)) == r]
                hit = next((s_ for s_ in spots if free2(*s_)), None)
                if hit: break
            if hit: put(SUB, hit[0] + 1, hit[1] + 1); log(f'  extra substation at {hit} for {msg}')
    bp = dict(blueprint=dict(entities=ents, wires=wires))
    for rnd in range(12):
        bp['blueprint']['wires'] = wires + wire_poles(bp, reach); wires[:] = bp['blueprint']['wires']
        poles = _poles(bp, reach); par = _groups(bp, poles)
        groups = collections.defaultdict(list)
        for p in poles: groups[_find(par, p[0])].append(p)
        main = max(groups, key=lambda g: sum(1 for p in groups[g] if ents[p[0] - 1]['name'] == SUB) * 10 ** 6 + len(groups[g]))
        rest = [g for g in groups if g != main]
        log(f'power round {rnd}: {len(poles)} poles, {len(groups)} networks')
        if not rest: break
        mp = groups[main]
        for g in rest:
            best = min(((math.hypot(a[1] - b[1], a[2] - b[2]), a, b) for a in groups[g] for b in mp), key=lambda t: t[0])
            d, a, b = best; x, y = a[1], a[2]
            steps = math.ceil(d / 13.5)
            for k in range(1, steps):
                tx, ty = a[1] + (b[1] - a[1]) * k / steps, a[2] + (b[2] - a[2]) * k / steps
                for r in range(0, 4):
                    spots = [(math.floor(tx) + dx, math.floor(ty) + dy) for dx in range(-r, r + 1) for dy in range(-r, r + 1) if max(abs(dx), abs(dy)) == r]
                    hit = next((s for s in spots if s not in occ), None)
                    if hit: put(MED, hit[0] + .5, hit[1] + .5); break
    return wires


def powered(ents, sizes, supply, consumers):
    """Consumers whose box does not overlap any pole's supply square (same code as the offline validation suite)."""
    from tesi.validate import unpowered
    return unpowered(ents, sizes, supply, consumers)


def recipe_rates(ents, protos, recipes, linesheet):
    """crafts/s per machine at the need rate: need / machines of that recipe, capped at full speed."""
    need = {r['recipe']: r['crafts_per_s'] for r in json.load(open(linesheet))['recipes']}
    cnt = collections.Counter(); cps = {}
    for e in ents:
        p = protos.get(e['name'], {})
        if e.get('recipe') and 'crafting_speed' in p:
            cnt[e['recipe']] += 1; cps[e['recipe']] = p['crafting_speed'] / recipes[e['recipe']].get('energy_required', .5)
    return {r: min(cps[r], need.get(r, 0) / c) for r, c in cnt.items()}


def gate_outputs(out, checks, log):
    """Count mandatory check failures (name -> list of errors), print every failing category and decide where the files go.
    Returns (prefix, n_errors): the normal prefix when all checks pass, else <dir>/failed/<name> so a broken build never overwrites the published files."""
    n = 0
    for k, v in checks.items():
        v = list(v or [])
        n += len(v)
        if v: log(f'CHECK FAILED  {k}: {len(v)} errors {v[:5]}')
    if not n: log('all mandatory checks passed: publishing blueprint'); return out, 0
    d = os.path.join(os.path.dirname(out) or '.', 'failed'); os.makedirs(d, exist_ok=True)
    log(f'{n} mandatory check errors in {sum(1 for v in checks.values() if v)} categories: candidate files go to {d}/, published files are untouched')
    return os.path.join(d, os.path.basename(out)), n


def positive_int(s):
    n = int(s)
    if n < 1: raise argparse.ArgumentTypeError(f'must be 1 or more, got {s}')
    return n


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--channel', type=int, default=8); ap.add_argument('--side-gap', type=int, default=3); ap.add_argument('--iters', type=positive_int, default=150)
    ap.add_argument('--stall-from', type=positive_int, default=60, help='belt router: first iteration at which a stalled negotiation is reopened (route_belts); 60 was the last iteration before 2026-12-22')
    ap.add_argument('--out', default='final')
    a = ap.parse_args()
    RC.cache_dir()                                                     # fail now, not after routing
    t0 = time.time(); logf = open(a.out + '.log', 'w')
    def log(m):
        print(m, flush=True); logf.write(m + '\n'); logf.flush()
    A = os.path.join(Mo.REPO, 'data', 'all-items.json'); M = os.path.join(Mo.V2, 'merged.json'); LS = os.path.join(Mo.V2, 'data', 'linesheet-v2.json')
    sizes, protos, recipes, blocks, util = Mo.load_all(A, M, LS)
    nets, chk = Mo.build_netlist(blocks, sizes, os.path.join(Mo.V2, 'handover'))
    W, H, rows = Pl.place(blocks, nets, side_gap=a.side_gap, channel=a.channel)
    log(f'placed {len(blocks)} blocks in {W} x {H} = {W * H} tiles; {len(nets)} nets')
    for r in rows: log(f"  band {r['band'][0]}..: rows {r['top']}-{r['bottom']}, {r['packers']} packers, {r['dists']} distributors")
    G = static_grid(blocks, W, H, sizes, protos, recipes)
    # final product: robot brains leave through a loader into a void chest under each output
    extra = []
    for p in blocks['8:robot_brain_4'].ports:
        if p['dir'] == 'out':
            (x, y), _ = blocks['8:robot_brain_4'].access(p)
            for t, e in (((x, y), dict(name=LOADER, position=dict(x=x + .5, y=y + .5), direction=8, type='input')), ((x, y + 1), dict(name=VOID, position=dict(x=x + .5, y=y + 1.5)))):
                if G.blk[G.idx(*t)] & 1: raise SystemExit(f'sink tile {t} blocked')
                G.blk[G.idx(*t)] |= 1; extra.append(e)
    for n in nets:
        for end in (n['src'], n['dst']):
            if end[0] != 'block': continue
            if 'joined' in blocks[end[1]].port(end[2]): continue
            b = blocks[end[1]]; t = b.access(b.port(end[2]))[0]; i = G.idx(*t)
            if G.blk[i] & 1: raise SystemExit(f"net {n['id']}: access tile {t} of {end[1]} {end[2]} is blocked by {G.ent.get(t)}")
            if G.owner[i] not in (-1, n['id']): raise SystemExit(f"access tile {t} shared by nets {G.owner[i]} and {n['id']}")
            G.owner[i] = n['id']
    log(f'static grid: {int((G.blk & 1).sum())} blocked tiles, {len(G.fa)} fluid-adjacent tiles ({time.time() - t0:.0f} s)')
    fl = route_fluids(G, nets, blocks, log)
    log(f'fluids: {len(fl)} of {sum(1 for n in nets if n["kind"] == "fluid")} routed ({time.time() - t0:.0f} s)')
    L = lib()
    paths, failed, nover = route_belts(G, nets, blocks, L, log, iters=a.iters, stall_from=a.stall_from)
    log(f'belts: {len(paths)} routed, {len(failed)} failed, {nover} overused resources ({time.time() - t0:.0f} s)')
    json.dump(dict(W=W, H=H, place={b.id: [b.ox, b.oy] for b in blocks.values()}, fluids={str(k): v for k, v in fl.items()},
                   belts={str(k): v for k, v in paths.items()}, failed=failed, overused=nover, extra=extra), open(a.out + '_routes.json', 'w'))
    if failed or nover or len(fl) < sum(1 for n in nets if n['kind'] == 'fluid'): raise SystemExit('routing incomplete')
    ents, wires, tags = emit(blocks, nets, fl, paths, extra)
    ff = foreign_feeds(ents, tags, sizes, protos, blocks, nets, paths)
    log(f'foreign feeds: {len(ff)} {ff[:5]}')
    pe = pairing_errors(ents, tags, sizes, protos); log(f'underground pairing: {len(pe)} errors {pe[:5]}')
    # power plant (810 MW, coal and water from its own infinity sources) west of the factory
    from tesi.validate import validate, load_power
    from tesi.connect import check
    from tesi.wires import load_wire_reach, validate_wires
    from tesi.blueprint import encode
    plant = json.load(open(os.path.join(Mo.V2, 'gen', 'plant_feed.json')))['blueprint']
    pb = Mo.Block('plant', 'plant', plant['entities'], [], sizes, label='810 MW steam plant', wires=plant.get('wires'))
    pb.ox, pb.oy = -(pb.w + 6), max(0, (H - pb.h) // 2)
    num = {}
    for e in pb.ents:
        g = dict(e); g['position'] = dict(x=e['position']['x'] + pb.ox, y=e['position']['y'] + pb.oy); g['entity_number'] = len(ents) + 1
        num[e['entity_number']] = g['entity_number']; ents.append(g); tags.append(('block', 'plant'))
    for x_, cx, y_, cy in pb.wires: wires.append([num[x_], cx, num[y_], cy])
    reach = load_wire_reach(A); supply, consumers = load_power(A)
    supply = {k: v for k, v in supply.items()}
    wires = add_power(ents, wires, tags, sizes, reach, W, H, log, G=G)
    bp = dict(blueprint=dict(item='blueprint', label='tesi v2 final assembly: 1.0 robot brain 4 /s', entities=ents, wires=wires, version=562949954076673))
    log(f'entities {len(ents)}, wires {len(wires)} ({time.time() - t0:.0f} s)')
    ee = {e['entity_number'] for e in ents if e['name'] == EELOADER}
    e1 = [m for m in validate(bp, sizes) if not any(m.startswith(f'loader#{n} has nothing') for n in ee)]
    log(f'validate: {len(e1)} errors {e1[:5]}')
    rates = recipe_rates(ents, protos, recipes, LS)
    r = check(bp, protos, sizes, recipes, rates, strict=True); log(f"connect: {len(r['errors'])} errors {r['errors'][:5]}; {len(r['warnings'])} warnings")
    log(f"  info: { {k: v for k, v in r['info'].items() if not isinstance(v, list)} }")
    import re
    wk = collections.Counter()
    for w in r['warnings']:
        nums = [int(m) for m in re.findall(r'#(\d+)', w)]
        tg = tags[nums[0] - 1] if nums else ('?',)
        kind = re.sub(r'#\d+', '#N', re.sub(r'\(-?\d+, -?\d+\)', '(T)', re.sub(r'[\d.]+/s', 'R/s', re.sub(r'\d+%', 'P%', re.sub(r'\(\d+ pieces\)', '', w)))))
        wk[(kind[:90], tg[0], tg[1] if tg[0] != 'net' else 'routed')] += 1
    for k, v in sorted(wk.items(), key=lambda t: -t[1]): log(f'  {v:4d} {k}')
    e3 = validate_wires(bp, reach); log(f'wires: {e3[:3]}')
    sup = {n: v for n, v in supply.items()}
    e4 = powered(ents, sizes, sup, consumers); log(f'unpowered consumers: {len(e4)} {e4[:5]}')
    out, nerr = gate_outputs(a.out, dict(validate=e1, connect=r['errors'], wires=e3, unpowered=e4, pairing=pe, foreign_feeds=ff), log)
    json.dump(bp, open(out + '.json', 'w')); open(out + '.txt', 'w').write(encode(bp))
    rep = dict(W=W, H=H, rows=rows, entities=len(ents), counts=collections.Counter(e['name'] for e in ents).most_common(),
               validate_errors=e1, connect_errors=r['errors'], connect_warnings=r['warnings'], connect_info=r['info'], wire_errors=e3, unpowered=e4,
               foreign_feeds=ff, pairing_errors=pe, nets=len(nets))
    json.dump(rep, open(out + '_report.json', 'w'), indent=1, default=str)
    log(f'done in {time.time() - t0:.0f} s')
    if nerr: raise SystemExit(f'{nerr} mandatory check errors; see {out}_report.json')


if __name__ == '__main__':
    main()
