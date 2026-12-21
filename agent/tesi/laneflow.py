"""Steady flow on every belt lane, for connect.check: what inserters put on the belts is followed downstream piece by piece.

Rules (as the game moves items): a belt, a curve and an underground pair keep the lanes; a sideload puts both lanes of the side belt on the near lane;
a splitter works per lane and sends half to each connected output, to its priority side first, and nothing to the side reserved by a filter (the
balancers reserve a side for an item that is never on the belt). An output that is full pushes the rest to the other one, and what no output can take
backs up towards the inserters. Items already on a lane go before the ones an inserter wants to add.
Nothing is taken off at pickups and belt ends are assumed to be emptied, so the load along one line is never too low. Not modelled: items from drills,
loaders or outside the blueprint, belt-to-belt inserters (lane packers), and consumers that take less than their share (the splitter simulation in
v2/handover covers distributors)."""
import collections, math

DIRV = {0: (0, -1), 4: (1, 0), 8: (0, 1), 12: (-1, 0)}
TOL, MAX_VISITS = 1e-4, 400                                    # items/s; updates per tile before a loop counts as not settling


def side_of(d, dx, dy):
    """Lane ('L' / 'R', None = middle) of a point at offset (dx, dy) from the centre of a belt that runs in direction d."""
    v = DIRV[d]
    s = v[0] * dy - v[1] * dx
    return 'R' if s > 1e-6 else 'L' if s < -1e-6 else None


def share(room, rivals):
    """What one more taker can get of `room` next to rivals that want these amounts: even shares, and what a small rival leaves goes to the others."""
    left = len(rivals)
    for want in sorted(rivals):
        if want >= room / (left + 1): break
        room -= want; left -= 1
    return room / (left + 1)


class LaneFlow:
    """pieces: belt-like entities; kind(e) -> prototype type; tiles(e) -> its tiles; pairs: (entrance, exit) undergrounds; cap(e) -> items/s of one lane;
    leaves: tiles outside the pieces where items can go on (blueprint edge, input loader)."""

    def __init__(self, pieces, kind, tiles, pairs, cap, leaves=()):
        self.at, self.cap, self.kind = {}, {}, kind
        for e in pieces:
            for t in tiles(e):
                self.at[t] = e; self.cap[t] = cap(e)
        half = {}                                                    # splitter tile -> its other tile
        for e in pieces:
            if kind(e) == 'splitter':
                a, b = tiles(e); half[a], half[b] = b, a
        self.half = half
        pair = {tiles(a)[0]: tiles(b)[0] for a, b in pairs}
        leaves = set(leaves)
        nxt, self.open = {}, {}                                      # tile -> next tile; splitter tile -> can items leave there
        for t, e in self.at.items():
            if kind(e) == 'underground-belt' and e.get('type', 'input') == 'input':
                if t in pair: nxt[t] = pair[t]
                continue
            d = e.get('direction', 0); u = (t[0] + DIRV[d][0], t[1] + DIRV[d][1]); b = self.at.get(u)
            if b is not None and b is not e and self._accepts(b, d): nxt[t] = u
            if t in half: self.open[t] = t in nxt or u in leaves
        into = {}
        for a, b in nxt.items(): into.setdefault(b, []).append(a)
        self.links = {}                                              # tile -> [(source tile, None = lanes kept / lane both lanes go to)]
        for b, srcs in into.items():
            e = self.at[b]; d = e.get('direction', 0)
            straight = [a for a in srcs if self.at[a].get('direction', 0) == d]
            curve = kind(e) == 'transport-belt' and not straight and len(srcs) == 1
            self.links[b] = [(a, None if a in straight or curve else side_of(d, a[0] - b[0], a[1] - b[1])) for a in srcs]
        self.nxt = nxt

    def _accepts(self, b, d):
        bd = b.get('direction', 0)
        if bd == (d + 8) % 16: return False                          # head-on
        if self.kind(b) == 'splitter': return bd == d                # a splitter takes no items from the side
        return not (self.kind(b) == 'underground-belt' and b.get('type', 'input') == 'output' and bd == d)

    def _outputs(self, t, i):
        """Splitter with tiles t and its other half, lane i: (room at t, room at the other half, priority 't' / 'o' / None)."""
        o = self.half[t]; e = self.at[t]; prio = e.get('output_priority'); first = None
        rt, ro = (self._ahead(x, i) if self.open[x] else 0.0 for x in (t, o))
        if prio in ('left', 'right'):
            mine = side_of(e.get('direction', 0), t[0] - o[0], t[1] - o[1]) == ('L' if prio == 'left' else 'R')
            first = 't' if mine else 'o'
            if e.get('filter'): return (0.0, ro, None) if mine else (rt, 0.0, None)
        return rt, ro, first

    def _ahead(self, t, i):
        """Room for items leaving tile t on lane i."""
        u = self.nxt.get(t)
        if u is None: return self.cap[t]
        srcs = self.links[u]; side = next(s for a, s in srcs if a == t); lane = i if side is None else 'LR'.index(side)
        room = self.room[u][lane]
        rivals = [(a, j) for a, s in srcs for j in (0, 1) if (j if s is None else 'LR'.index(s)) == lane and (a, j) != (t, i)]
        return min(share(room, [self.wish[a][j] for a, j in rivals]), self.cap[t])

    def _update(self, t):
        """Recompute tile t from its neighbours; True if anything changed."""
        load, out, room, wish = [0.0, 0.0], [0.0, 0.0], [0.0, 0.0], [0.0, 0.0]
        for i in (0, 1):
            came = sum(self.out[a][j] for a, s in self.links.get(t, ()) for j in (0, 1) if (j if s is None else 'LR'.index(s)) == i)
            load[i] = came + self.drops.get(t, (0.0, 0.0))[i]
            if t in self.half:
                o = self.half[t]; rt, ro, first = self._outputs(t, i)
                here, there = min(load[i], self.cap[t]), min(self.load[o][i], self.cap[o])
                room[i] = min(self.cap[t], share(rt + ro, [there]))
                total = min(here + there, rt + ro)
                want = total if first == 't' else total - min(total, ro) if first == 'o' else total / 2
                wish[i] = max(want, total - ro) if self.open[t] else 0.0; out[i] = min(rt, wish[i])
            else:
                room[i] = self._ahead(t, i); wish[i] = min(load[i], self.cap[t]); out[i] = min(wish[i], room[i])
        new = (load, out, room, wish); old = (self.load[t], self.out[t], self.room[t], self.wish[t])
        if all(abs(x - y) <= TOL for n, p in zip(new, old) for x, y in zip(n, p)): return False
        self.load[t], self.out[t], self.room[t], self.wish[t] = new
        return True

    def solve(self, drops):
        """drops {tile: [left, right] items/s that inserters want to put there}. Returns True once settled; then load[tile] is the wanted flow per
        lane (what arrives plus the drops) and room[tile] what the belts from there on can take."""
        self.drops = drops
        self.load = {t: [0.0, 0.0] for t in self.at}; self.out = {t: [0.0, 0.0] for t in self.at}
        self.wish = {t: [0.0, 0.0] for t in self.at}
        self.room = {t: [c, c] for t, c in self.cap.items()}
        todo = collections.deque(self.at); queued = set(self.at); visits = collections.Counter()
        while todo:
            t = todo.popleft(); queued.discard(t)
            if not self._update(t): continue
            visits[t] += 1
            if visits[t] > MAX_VISITS: return False
            near = [self.nxt.get(t)] + [a for a, _ in self.links.get(t, ())]
            if t in self.half: near.append(self.half[t])
            if self.nxt.get(t): near += [a for a, _ in self.links[self.nxt[t]] if a != t]      # rivals for the same belt
            near += [self.half[a] for a in near if a in self.half]
            for u in near:
                if u is not None and u not in queued: queued.add(u); todo.append(u)
        return True
