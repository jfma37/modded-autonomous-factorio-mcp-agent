"""Post-pass: shorten underground belt jumps whose first or last tiles pass over nothing. The entrance moves forward to the last free tile
before the first occupied tile under the span, the exit moves back to the first free tile after the last one; the freed tiles become
straight surface belts. A tile is used only if no belt, underground exit, splitter or loader points into it from the side.
Usage (from the repo root): python3 v2/assembly/trim_ug.py v2/assembly/final.json out.json agent data/all-items.json
Result 2026-12-18: factory 824 of 1,188 pairs shortened, 4,339 tiles back on the surface; stage 2 1,398 pairs, 7,997 tiles; 0 new validate,
connect or pairing errors. The number of underground ends does not change (every remaining jump still crosses something)."""
import json, sys, math, collections
sys.path.insert(0, sys.argv[3]); from tesi.validate import load_sizes
from tesi.blueprint import load as load_blueprint  # reads the committed .txt string
bp = load_blueprint(sys.argv[1]); ents = bp['blueprint']['entities']
sizes = load_sizes(sys.argv[4])
V = {0: (0, -1), 4: (1, 0), 8: (0, 1), 12: (-1, 0)}; OPP = {0: 8, 8: 0, 4: 12, 12: 4}
def tiles(e):
    w, h = sizes.get(e['name'], (1, 1)); d = e.get('direction', 0)
    if d in (4, 12) and w != h: w, h = h, w
    x0 = math.floor(e['position']['x'] - w / 2 + 1e-6); y0 = math.floor(e['position']['y'] - h / 2 + 1e-6)
    return [(x0 + i, y0 + j) for i in range(w) for j in range(h)]
occ = {}
for e in ents:
    for t in tiles(e): occ[t] = e
def feeds_into(t, d_own):
    """Does any neighbour push items into tile t from a side (not from straight behind along d_own)?"""
    for d, (vx, vy) in V.items():
        n = occ.get((t[0] - vx, t[1] - vy))                 # neighbour standing behind t when looking along d
        if n is None: continue
        nm = n['name']; nd = n.get('direction', 0)
        pushes = ('transport-belt' in nm and nd == d) or ('underground-belt' in nm and n.get('type') == 'output' and nd == d) or \
                 ('splitter' in nm and nd == d) or ('loader' in nm and n.get('type', 'input') == 'output' and nd == d)
        if pushes and d != d_own: return True
    return False
UG = 'bob-ultimate-underground-belt'; BELT = 'bob-ultimate-transport-belt'
moved = collections.Counter(); freed = 0
for e in list(ents):
    if e['name'] != UG or e.get('type', 'input') != 'input': continue
    d = e.get('direction', 0); vx, vy = V[d]; x, y = math.floor(e['position']['x']), math.floor(e['position']['y'])
    span = []; ex = None
    for k in range(1, 25):
        t = (x + vx * k, y + vy * k); o = occ.get(t)
        if o is not None and o['name'] == UG and o.get('direction', 0) in (d, OPP[d]): ex = o; break
        span.append(t)
    if ex is None or ex.get('type') != 'output' or ex.get('direction', 0) != d: continue
    busy = [i for i, t in enumerate(span) if t in occ]
    if not busy: continue                                     # nothing under: leave it (would need a different check for pure surface)
    a, b = busy[0], busy[-1]
    lead = span[:a]; trail = span[b + 1:]
    # entrance: walk forward while the next free tile takes no side input
    ent_t = (x, y); new_belts = []
    i = 0
    while i < len(lead) and not feeds_into(lead[i], d) and not feeds_into(ent_t, d): new_belts.append(ent_t); ent_t = lead[i]; i += 1
    ex_t = (math.floor(ex['position']['x']), math.floor(ex['position']['y'])); j = len(trail) - 1; new_b2 = []
    def behind_pushes(c):
        n = occ.get((c[0] - vx, c[1] - vy))
        return n is not None and n.get('direction', 0) == d and ('transport-belt' in n['name'] or 'splitter' in n['name'] or ('underground-belt' in n['name'] and n.get('type') == 'output'))
    while j >= 0 and not feeds_into(ex_t, d) and not behind_pushes(trail[j]): new_b2.append(ex_t); ex_t = trail[j]; j -= 1
    # the exit's old tile becomes a belt: it must not receive side input; checked above for ex_t before moving
    if not new_belts and not new_b2: continue
    for t in new_belts + new_b2:
        if feeds_into(t, d): break
    else:
        for t in new_belts + new_b2:
            nb = dict(name=BELT, position=dict(x=t[0] + .5, y=t[1] + .5), direction=d, entity_number=len(ents) + 1); ents.append(nb); occ[t] = nb
        if new_belts: del occ[(x, y)]; e['position'] = dict(x=ent_t[0] + .5, y=ent_t[1] + .5); occ[ent_t] = e; occ[(x, y)] = next(z for z in ents[::-1] if z['position'] == dict(x=x + .5, y=y + .5))
        if new_b2:
            ox_, oy_ = math.floor(ex['position']['x']), math.floor(ex['position']['y'])
            ex['position'] = dict(x=ex_t[0] + .5, y=ex_t[1] + .5); occ[ex_t] = ex
            occ[(ox_, oy_)] = next(z for z in ents[::-1] if z['position'] == dict(x=ox_ + .5, y=oy_ + .5))
        moved['pairs'] += 1; freed += len(new_belts) + len(new_b2)
json.dump(bp, open(sys.argv[2], 'w'))
print('pairs shortened', moved['pairs'], 'tiles no longer under ground', freed)
