"""Connectivity validator (offline). Complements tesi/validate.py (sizes, collisions, inserter endpoints).
Checks: inserter endpoints (default + custom vectors) and what they connect, belts (head-on, sideloads,
underground pairing, dead ends, unfed or never-emptied belt groups, one-lane fills, lanes filled over 80% by inserters or overloaded when machine
rates are given (laneflow.py: each lane on its own, splitters divide the flow); loaders count as sources and sinks at belt ends; a splitter with one open output side is a merge), pipes (machine fluid
ports connected, mixed fluids in one network), aggregate inserter throughput per machine vs recipe need.
Directions use the 16-way scale: 0 N, 4 E, 8 S, 12 W. Sizes: tesi.validate.load_sizes(all-items.json).
Inserter pickup/drop vectors are relative to the inserter centre (project convention).
Result: dict(errors=[...], warnings=[...], info={...}); errors fail validation, warnings are lane or flow notes."""
import json, math
from .laneflow import LaneFlow
from .underground import partner
DIRV = {0: (0, -1), 4: (1, 0), 8: (0, 1), 12: (-1, 0)}
OPP = {0: 8, 4: 12, 8: 0, 12: 4}
BELTS = ('transport-belt', 'underground-belt', 'splitter')
PIPES = ('pipe', 'pipe-to-ground', 'storage-tank', 'pump', 'infinity-pipe', 'offshore-pump')

def rot(v, d):
    x, y = v
    for _ in range((d // 4) % 4): x, y = -y, x
    return x, y

# Measured in game on the PC, Factorio 2.1.25, items/s (chest to chest, pickup from a belt, drop onto a belt). Long variants move as many items as the short ones.
# Equal pickup and drop distances keep the rate; 1 tile / 3 tiles halves express and bulk. bob-steam-inserter does not run (fluid powered).
MEASURED = {
    'fast-inserter': (17.8, 12.4, 12.5), 'long-fast-inserter': (17.8, 12.4, 12.5),
    'bob-express-inserter': (52.9, 30.4, 26.1), 'long-bob-express-inserter': (52.9, 30.4, 26.1),
    'bob-express-bulk-inserter': (136.0, 38.2, 32.0), 'long-bob-express-bulk-inserter': (136.0, 38.2, 32.0),
    'bulk-inserter': (44.5, None, None), 'long-bulk-inserter': (44.5, None, None),
    'inserter': (6.1, None, None), 'long-handed-inserter': (8.6, None, None),
}
NOT_RUNNABLE = {'bob-steam-inserter': 'fluid powered, status no_input_fluid in the test', 'long-bob-steam-inserter': 'fluid powered, status no_input_fluid in the test',
                'ee-super-inserter': 'editor cheat entity'}

def inserter_rate(name, src_kind, dst_kind, rotation_speed, hand=8, derate=0.8):
    """items/s of one inserter. kinds are 'belt' or anything else ('box'). Measured values when known, else the old formula (flagged by the caller)."""
    m = MEASURED.get(name)
    if m is None: return 60 * rotation_speed * hand * derate, False
    cc, pick, drop = m
    if src_kind == 'belt' and dst_kind != 'belt': v = pick
    elif dst_kind == 'belt' and src_kind != 'belt': v = drop
    elif src_kind == 'belt' and dst_kind == 'belt': v = min(x for x in (pick, drop) if x) if (pick and drop) else None
    else: v = cc
    if v is None: return cc * 0.70, False            # belt rate not measured: 70% of chest to chest is what fast and express showed
    return v, True

def load_protos(merged_path):
    with open(merged_path, encoding='utf-8') as f: return protos_from(json.load(f))

def protos_from(m):
    """(entity prototypes by name with their type, recipes) from data in data-raw-dump shape {type: {name: proto}}."""
    out = {}
    for t, d in m.items():
        if not isinstance(d, dict): continue
        if t in BELTS + PIPES + ('inserter', 'assembling-machine', 'furnace', 'container', 'infinity-container', 'logistic-container', 'loader', 'loader-1x1', 'boiler', 'generator'):
            for n, p in d.items(): out[n] = dict(p, _type=t)
    return out, m.get('recipe', {})

def _box(e, sizes):
    w, h = sizes[e['name']]
    if e.get('direction', 0) in (4, 12): w, h = h, w
    p = e['position']; return (p['x'] - w / 2, p['y'] - h / 2, p['x'] + w / 2, p['y'] + h / 2)

def _in(b, x, y): return b[0] - 1e-6 <= x <= b[2] + 1e-6 and b[1] - 1e-6 <= y <= b[3] + 1e-6
def _tiles(b):
    return [(i, j) for i in range(math.floor(b[0] + 1e-6), math.ceil(b[2] - 1e-6)) for j in range(math.floor(b[1] + 1e-6), math.ceil(b[3] - 1e-6))]

def _amt(x):
    """(name, mean amount per craft) of an ingredient or result; a range counts as its middle."""
    n = x.get('amount')
    if n is None and 'amount_min' in x:
        n = (x['amount_min'] + max(x['amount_min'], x.get('amount_max', x['amount_min']))) / 2    # the game raises a lower max to the min
    return x['name'], (1 if n is None else n) * x.get('probability', 1)

def group_rates(ents, protos, recipes, demand, group_of):
    """Design load per machine when one recipe is made in more than one block: demand {group: {recipe: crafts/s}}, group_of(entity) -> group.
    Each machine gets its own group's demand divided by that group's machines of the recipe, capped at full speed (0 where the group has no
    demand for it). Returns {entity_number: crafts/s}, to pass to check() as machine_rates."""
    ms = [(e, group_of(e)) for e in ents if e.get('recipe') in recipes and 'crafting_speed' in protos.get(e['name'], {})]
    cnt = {}
    for e, g in ms: cnt[g, e['recipe']] = cnt.get((g, e['recipe']), 0) + 1
    return {e['entity_number']: min(protos[e['name']]['crafting_speed'] / recipes[e['recipe']].get('energy_required', .5),
                                    demand.get(g, {}).get(e['recipe'], 0) / cnt[g, e['recipe']]) for e, g in ms}

def check(bp, protos, sizes, recipes=None, rates=None, hand=8, derate=0.8, strict=False, machine_rates=None):
    """strict=True also warns about belt groups that are picked from but have no feeder (a whole-factory blueprint
    must have none; a single block expects its inputs from outside, so they are only counted in info).
    rates = {recipe: crafts/s per machine}; machine_rates = {entity_number: crafts/s} takes precedence (see group_rates)."""
    ents = [e for e in bp['blueprint']['entities'] if e['name'] in sizes and e['name'] in protos]
    errs, warns, info = [], [], {}
    nid = lambda e: f"{e['name']}#{e.get('entity_number')}"
    def load(m):                                                              # design crafts/s of one machine, None if not given
        v = (machine_rates or {}).get(m.get('entity_number'))
        return v if v is not None else (rates or {}).get(m.get('recipe'))
    ty = lambda e: protos[e['name']]['_type']
    boxes = {id(e): _box(e, sizes) for e in ents}
    bb = (min(b[0] for b in boxes.values()), min(b[1] for b in boxes.values()), max(b[2] for b in boxes.values()), max(b[3] for b in boxes.values())) if ents else (0, 0, 0, 0)
    tile_belt = {}  # tile -> belt-like entity
    for e in ents:
        if ty(e) in BELTS:
            for t in _tiles(boxes[id(e)]): tile_belt[t] = e
    tile_pipe = {}
    for e in ents:
        if ty(e) in PIPES:
            for t in _tiles(boxes[id(e)]): tile_pipe[t] = e
    order = {id(e): i for i, e in enumerate(ents)}
    tile_any = {}                                                            # tile -> entities (not inserters) covering it, for at()
    for e in ents:
        if ty(e) == 'inserter': continue
        for t in _tiles(boxes[id(e)]): tile_any.setdefault(t, []).append(e)
    def at(x, y, skip):                                                      # first entity in blueprint order whose box holds the point
        cand = {id(e): e for i in {math.floor(x - 1e-6), math.floor(x + 1e-6)} for j in {math.floor(y - 1e-6), math.floor(y + 1e-6)} for e in tile_any.get((i, j), [])}
        hit = [e for e in cand.values() if e is not skip and _in(boxes[id(e)], x, y)]
        return min(hit, key=lambda e: order[id(e)]) if hit else None
    # ---- inserters
    ins = []
    for e in ents:
        if ty(e) != 'inserter': continue
        p = protos[e['name']]; d = e.get('direction', 0)
        pv = e.get('pickup_position') or rot(p.get('pickup_position', [0, -1]), d)
        dv = e.get('drop_position') or rot(p.get('insert_position', [0, 1.2]), d)
        pv = (pv['x'], pv['y']) if isinstance(pv, dict) else pv; dv = (dv['x'], dv['y']) if isinstance(dv, dict) else dv
        x, y = e['position']['x'], e['position']['y']
        a, b = at(x + pv[0], y + pv[1], e), at(x + dv[0], y + dv[1], e)
        if a is None: errs.append(f"inserter {nid(e)} pickup hits nothing")
        if b is None: errs.append(f"inserter {nid(e)} drop hits nothing")
        kind = lambda t: None if t is None else ('machine' if 'crafting_speed' in protos[t['name']] else 'belt' if ty(t) in BELTS else 'pipe' if ty(t) in PIPES else 'box')
        if a is not None and b is not None and kind(a) == 'belt' and kind(b) == 'belt': warns.append(f"inserter {nid(e)} moves belt to belt")
        lane = None
        if b is not None and kind(b) == 'belt':
            bd = DIRV[b.get('direction', 0)]; cx, cy = b['position']['x'], b['position']['y']
            if ty(b) == 'splitter':  # lane vs the nearest half
                cx, cy = (math.floor(x + dv[0]) + .5, cy) if bd[0] == 0 else (cx, math.floor(y + dv[1]) + .5)
            side = bd[0] * (y + dv[1] - cy) - bd[1] * (x + dv[0] - cx)
            lane = 'R' if side > 1e-6 else 'L' if side < -1e-6 else '?'
        ka = 'belt' if kind(a) == 'belt' else 'box'; kb = 'belt' if kind(b) == 'belt' else 'box'
        tp, known = inserter_rate(e['name'], ka, kb, p['rotation_speed'], hand, derate)
        if e['name'] in NOT_RUNNABLE: errs.append(f"inserter {nid(e)} cannot be used: {NOT_RUNNABLE[e['name']]}")
        elif not known: warns.append(f"inserter {nid(e)} rate is not measured, estimate {tp:.1f}/s")
        ins.append(dict(e=e, src=a, dst=b, lane=lane, tp=tp, at=(x + dv[0], y + dv[1])))
    # ---- belts: edges
    def feeds(a):  # (target belt entity, how) for belt-like entity a, or ('end', tile) / boundary
        t = ty(a); d = a.get('direction', 0); out = []
        if t == 'underground-belt' and a.get('type', 'input') == 'input': return []  # via pairing
        tiles = _tiles(boxes[id(a)]); vx, vy = DIRV[d]
        for (i, j) in tiles: out.append((i + vx, j + vy))
        return out
    edges, ends, bnd_out, head_on = [], [], [], set()
    for a in [e for e in ents if ty(e) in BELTS]:
        d = a.get('direction', 0)
        if ty(a) == 'underground-belt' and a.get('type', 'input') == 'input':
            md = protos[a['name']].get('max_distance', 5)
            x, y = math.floor(a['position']['x']), math.floor(a['position']['y'])
            found = partner(x, y, d, a['name'], md, lambda i, j: tile_belt.get((i, j)))
            if found is None: errs.append(f"underground {nid(a)} has no exit within {md} tiles")
            else: edges.append((a, found[0]))
            continue
        for tl in feeds(a):
            b = tile_belt.get(tl)
            if b is None:
                (bnd_out if not (bb[0] - 1e-6 <= tl[0] + .5 <= bb[2] + 1e-6 and bb[1] - 1e-6 <= tl[1] + .5 <= bb[3] + 1e-6) else ends).append((a, tl)); continue
            if b is a: continue
            bd = b.get('direction', 0)
            if bd == OPP[d] and ty(b) != 'splitter':
                if (id(b), id(a)) not in head_on: head_on.add((id(a), id(b))); errs.append(f"head-on belts {nid(a)} and {nid(b)}")
                continue
            if ty(b) == 'underground-belt' and b.get('type', 'input') == 'output' and bd == d:
                errs.append(f"belt {nid(a)} runs into underground exit {nid(b)} from behind"); continue
            if ty(b) == 'splitter' and bd != d: warns.append(f"belt {nid(a)} meets splitter {nid(b)} from the side"); continue
            edges.append((a, b))
    # sideloads
    feeders = {}
    for a, b in edges: feeders.setdefault(id(b), []).append(a)
    for e in ents:
        if ty(e) != 'transport-belt': continue
        fs = feeders.get(id(e), []); d = e.get('direction', 0)
        straight = [f for f in fs if f.get('direction', 0) == d]; side = [f for f in fs if f.get('direction', 0) != d]
        if side and (straight or len(side) > 1):
            for f in side: warns.append(f"sideload {nid(f)} -> {nid(e)} (one lane only)")
    # groups
    par = {id(e): id(e) for e in ents if ty(e) in BELTS}
    def find(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    for a, b in edges: par[find(id(a))] = find(id(b))
    grp = {}
    for e in ents:
        if ty(e) in BELTS: grp.setdefault(find(id(e)), []).append(e)
    pick = {}; drop = {}; n_out_of = {}
    for r in ins:
        if r['src'] is not None and r['dst'] is not None and ty(r['dst']) in BELTS: n_out_of[id(r['src'])] = n_out_of.get(id(r['src']), 0) + 1
    for r in ins:
        if r['src'] is not None and ty(r['src']) in BELTS: pick.setdefault(find(id(r['src'])), []).append(r)
        if r['dst'] is not None and ty(r['dst']) in BELTS: drop.setdefault(find(id(r['dst'])), []).append(r)
    fed_ids = {id(b) for _, b in edges}
    loader_at = {}
    for e in ents:
        if ty(e) in ('loader', 'loader-1x1'):
            for t in _tiles(boxes[id(e)]): loader_at[t] = e
    def into_loader(a, tl):   # belt end that runs into an input loader (items leave the belts there)
        l = loader_at.get(tl); return l is not None and l.get('type', 'input') == 'input' and l.get('direction', 0) == a.get('direction', 0)
    loader_fed = set()
    for e in ents:            # belt start fed by an output loader behind it
        if ty(e) != 'transport-belt': continue
        vx, vy = DIRV[e.get('direction', 0)]; l = loader_at.get((math.floor(e['position']['x']) - vx, math.floor(e['position']['y']) - vy))
        if l is not None and l.get('type', 'input') == 'output' and l.get('direction', 0) == e.get('direction', 0): loader_fed.add(id(e))
    def behind_outside(e):
        vx, vy = DIRV[e.get('direction', 0)]; x, y = math.floor(e['position']['x']), math.floor(e['position']['y'])
        return not (bb[0] <= x - vx + .5 <= bb[2] and bb[1] <= y - vy + .5 <= bb[3])
    starts = [e for e in ents if ty(e) in BELTS and id(e) not in fed_ids and not (ty(e) == 'underground-belt' and e.get('type', 'input') == 'output')]
    outside_in = {id(e) for e in starts if behind_outside(e)} | loader_fed     # belts that items enter from outside or a loader
    leave = [a for a, _ in bnd_out] + [a for a, tl in ends if into_loader(a, tl)]
    bnd_in = {find(i) for i in outside_in}
    bnd_out_g = {find(id(a)) for a in leave}
    # items move one way: what an inserter takes must be upstream of nothing but what feeds it, and what it puts must flow to a taker
    succ, pred = {}, {}
    for a, b in edges: succ.setdefault(id(a), []).append(id(b)); pred.setdefault(id(b), []).append(id(a))
    def reach(seeds, nxt):
        seen, todo = set(seeds), list(seeds)
        while todo:
            for n in nxt.get(todo.pop(), ()):
                if n not in seen: seen.add(n); todo.append(n)
        return seen
    fed = reach(outside_in | {id(r['dst']) for r in ins if r['dst'] is not None and ty(r['dst']) in BELTS}, succ)
    taken = reach({id(a) for a in leave} | {id(r['src']) for r in ins if r['src'] is not None and ty(r['src']) in BELTS}, pred)
    onelane = 0
    for g, es in grp.items():
        src = bool(drop.get(g)) or g in bnd_in
        snk = bool(pick.get(g)) or g in bnd_out_g
        if pick.get(g) and not src:
            if strict: warns.append(f"belt group of {nid(es[0])} ({len(es)} pieces) is picked from but never fed")
            else: info['input_groups_from_outside'] = info.get('input_groups_from_outside', 0) + 1
        if drop.get(g) and not snk: warns.append(f"belt group of {nid(es[0])} ({len(es)} pieces) is filled but never emptied")
        lost = [r['dst'] for r in drop.get(g, []) if id(r['dst']) not in taken]
        if snk and lost: warns.append(f"belt {nid(lost[0])} is filled but nothing downstream takes it ({len(lost)} inserters)")
        dry = [r['src'] for r in pick.get(g, []) if id(r['src']) not in fed]
        if strict and src and dry: warns.append(f"belt {nid(dry[0])} is picked from but nothing upstream feeds it ({len(dry)} inserters)")
        lanes = {r['lane'] for r in drop.get(g, []) if r['lane'] in ('L', 'R')}
        if drop.get(g) and len(lanes) == 1:
            onelane += 1; info.setdefault('one_lane_groups', []).append(nid(es[0]))
    if (rates or machine_rates) and recipes:                                      # flow of each belt lane, splitters dividing it
        put, putters = {}, {}
        for r in ins:
            m, b = r['src'], r['dst']
            if m is None or b is None or ty(b) not in BELTS or r['lane'] not in ('L', 'R'): continue
            if 'crafting_speed' not in protos.get(m['name'], {}) or load(m) is None: continue
            res = [x for x in (recipes.get(m.get('recipe')) or {}).get('results', []) if x.get('type', 'item') == 'item']
            if not res: continue
            t = (math.floor(r['at'][0]), math.floor(r['at'][1]))
            put.setdefault(t, [0.0, 0.0])['LR'.index(r['lane'])] += _amt(res[0])[1] * load(m) / n_out_of.get(id(m), 1)
            putters.setdefault(t, set()).add(r['lane'])
        lf = LaneFlow([e for e in ents if ty(e) in BELTS], ty, lambda e: _tiles(boxes[id(e)]),
                      [(a, b) for a, b in edges if ty(a) == 'underground-belt' and a.get('type', 'input') == 'input'],
                      lambda e: protos[e['name']].get('speed', 0.15625) * 240,        # items/s per lane (ultimate belt 37.5)
                      [tl for _, tl in bnd_out] + [tl for a, tl in ends if into_loader(a, tl)])
        if not lf.solve(put): warns.append("lane flow did not settle: the lane loads are not reliable")
        worst = {}                                                                  # (group, lane) -> [share, tile, tiles over the limit]
        for t, lanes in putters.items():
            for ln in lanes:
                i = 'LR'.index(ln); share = lf.load[t][i] / max(lf.room[t][i], 1e-9)
                if lf.load[t][i] <= 0.8 * lf.cap[t] + 1e-3 and share <= 1 + 1e-3: continue
                w = worst.setdefault((find(id(lf.at[t])), ln), [0, t, 0]); w[2] += 1
                if share > w[0]: w[:2] = [share, t]
        info['lanes_over_80'] = len(worst); info['lanes_overloaded'] = sum(w[0] > 1 + 1e-3 for w in worst.values())
        for (g, ln), (share, t, n) in worst.items():
            i = 'LR'.index(ln); v, room = lf.load[t][i], lf.room[t][i]
            why = f"overloaded: the belts from here can take {room:.1f}/s" if share > 1 + 1e-3 else "over 80%: the last inserters wait for gaps, slice 3 test"
            warns.append(f"belt {nid(lf.at[t])} at {t}: lane {ln} gets {v:.1f}/s from inserters = {v / lf.cap[t]:.0%} of {lf.cap[t]:g} ({why}; {n} such tiles)")
    out_of = {}
    for a, b in edges: out_of.setdefault(id(a), []).append(b)
    for a, tl in ends:
        if into_loader(a, tl): continue
        if ty(a) == 'splitter' and out_of.get(id(a)): continue                 # merge: one output side open on purpose, the splitter sends everything to the other
        pk = {id(r['src']) for r in ins if r['src'] is not None}
        prev = [f for f in feeders.get(id(a), [])]
        if id(a) not in pk and not any(id(f) in pk for f in prev): warns.append(f"belt {nid(a)} dead end at {tl} without pickup")
    info['belt_pieces'] = sum(len(v) for v in grp.values()); info['belt_groups'] = len(grp); info['one_lane_fills'] = onelane
    info['open_belt_ends_out_of_blueprint'] = len(bnd_out)
    # ---- pipes / fluids
    def opens(e, tl):  # does pipe-like e connect toward tile tl?
        if ty(e) == 'pump':                                              # a pump connects only at its two ends, along its direction
            return (tl[0] == math.floor(e['position']['x'])) if e.get('direction', 0) in (0, 8) else (tl[1] == math.floor(e['position']['y']))
        if ty(e) != 'pipe-to-ground': return True
        vx, vy = DIRV[e.get('direction', 0)]; x, y = math.floor(e['position']['x']), math.floor(e['position']['y'])
        return (x + vx, y + vy) == tl
    fluid_port = []  # (machine, port tile, fluid): ports whose pipe connects to them
    for e in ents:
        p = protos[e['name']]
        if 'crafting_speed' not in p or not p.get('fluid_boxes') or not e.get('recipe'): continue
        rc = (recipes or {}).get(e['recipe'])
        if rc is None: continue
        fi = [x['name'] for x in rc.get('ingredients', []) if x.get('type') == 'fluid']
        fo = [_amt(x)[0] for x in (rc.get('results') or []) if x.get('type') == 'fluid']
        ci = co = 0; d = e.get('direction', 0)
        for fb in p['fluid_boxes']:
            pt = fb.get('production_type')
            if pt == 'input': fl = fi[ci] if ci < len(fi) else None; ci += 1
            elif pt == 'output': fl = fo[co] if co < len(fo) else None; co += 1
            else: continue
            if fl is None: continue
            for pc in fb.get('pipe_connections', []):
                if 'position' not in pc: continue
                lp = rot(pc['position'], d); ld = (pc['direction'] + d) % 16; vx, vy = DIRV[ld]
                tx, ty_ = e['position']['x'] + lp[0] + vx, e['position']['y'] + lp[1] + vy
                tl = (math.floor(tx), math.floor(ty_)); inner = (math.floor(tx - vx), math.floor(ty_ - vy)); pe = tile_pipe.get(tl)
                if pe is None: errs.append(f"{nid(e)} fluid port ({fl}) at tile {tl} has no pipe")
                elif not opens(pe, inner): errs.append(f"{nid(e)} fluid port ({fl}) at tile {tl}: {nid(pe)} does not face the machine")
                else: fluid_port.append((e, tl, fl))
    ppar = {id(e): id(e) for e in ents if ty(e) in PIPES}
    def pf(x):
        while ppar[x] != x: ppar[x] = ppar[ppar[x]]; x = ppar[x]
        return x
    def pjoin(a, b): ppar[pf(id(a))] = pf(id(b))
    for tl, e in tile_pipe.items():
        for vx, vy in DIRV.values():
            n = tile_pipe.get((tl[0] + vx, tl[1] + vy))
            if n is not None and n is not e and opens(e, (tl[0] + vx, tl[1] + vy)) and opens(n, tl): pjoin(e, n)
    ptg_pairs = []
    for e in ents:
        if ty(e) == 'pipe-to-ground':
            ud = (e.get('direction', 0) + 8) % 16; vx, vy = DIRV[ud]; x, y = math.floor(e['position']['x']), math.floor(e['position']['y'])
            md = next((c.get('max_underground_distance', 11) for c in protos[e['name']].get('fluid_box', {}).get('pipe_connections', []) if c.get('connection_type') == 'underground'), 11)
            for k in range(1, md + 1):                                     # prototype reach: 11 plain (10 tiles between), 27 copper-tungsten
                o = tile_pipe.get((x + vx * k, y + vy * k))
                if o is not None and ty(o) == 'pipe-to-ground' and (o.get('direction', 0) + 8) % 16 == OPP[ud]: pjoin(e, o); ptg_pairs.append((e, o)); break
    net = {}
    for m, tl, fl in fluid_port:
        pe = tile_pipe.get(tl)
        if pe is not None: net.setdefault(pf(id(pe)), {}).setdefault(fl, (m, tl))
    for k, fs in net.items():
        if len(fs) > 1: errs.append(f"pipe network mixes fluids {sorted(fs)}: " + ', '.join(f"{fl} at {nid(m)} port {tl}" for fl, (m, tl) in sorted(fs.items())))
    info['pipe_networks_with_machines'] = len(net)
    # ---- fluid segment extent (game: "overextended"). Pumps split segments; the limit is the prototype's max_pipeline_extent (Factorio 2 default 320).
    # Joseph's rule (2026-12-12): where a line is overextended, put a 4,800 /s pump (bob-pump-4, 80 per tick) in it.
    spar = {id(e): id(e) for e in ents if ty(e) in PIPES and ty(e) != 'pump'}
    def sf(x):
        while spar[x] != x: spar[x] = spar[spar[x]]; x = spar[x]
        return x
    for tl, e in tile_pipe.items():
        if ty(e) == 'pump': continue
        for vx, vy in DIRV.values():
            n = tile_pipe.get((tl[0] + vx, tl[1] + vy))
            if n is not None and n is not e and ty(n) != 'pump' and opens(e, (tl[0] + vx, tl[1] + vy)) and opens(n, tl): spar[sf(id(e))] = sf(id(n))
    for e, o in ptg_pairs: spar[sf(id(e))] = sf(id(o))                       # pipe-to-ground pairs found above
    seg = {}
    for e in ents:
        if id(e) in spar:
            g = seg.setdefault(sf(id(e)), [[], [], 10 ** 9]); ts = _tiles(boxes[id(e)]); g[0] += [t[0] for t in ts]; g[1] += [t[1] for t in ts]
            g[2] = min(g[2], protos[e['name']].get('fluid_box', {}).get('max_pipeline_extent') or 320)
    longest = 0
    for k, (xs, ys, lim) in seg.items():
        span = max(max(xs) - min(xs) + 1, max(ys) - min(ys) + 1); longest = max(longest, span)
        if span > lim: warns.append(f"fluid segment spans {span} tiles > {lim} (game: overextended): put a bob-pump-4 (4,800 /s) in the line")
    if seg: info['longest_fluid_segment_tiles'] = longest
    # ---- aggregate inserter throughput
    if (rates or machine_rates) and recipes:
        for e in ents:
            r = e.get('recipe')
            if 'crafting_speed' not in protos.get(e['name'], {}) or load(e) is None or r not in recipes: continue
            rc = recipes[r]; cps = load(e)  # crafts/s per machine at design load
            need_in = sum(_amt(x)[1] for x in rc['ingredients'] if x.get('type', 'item') == 'item') * cps
            need_out = sum(_amt(x)[1] for x in (rc.get('results') or []) if x.get('type', 'item') == 'item') * cps
            cap_in = sum(q['tp'] for q in ins if q['dst'] is e); cap_out = sum(q['tp'] for q in ins if q['src'] is e)
            if cap_in + 1e-9 < need_in: errs.append(f"{nid(e)} ({r}) input inserters {cap_in:.1f}/s < need {need_in:.1f}/s")
            if cap_out + 1e-9 < need_out: errs.append(f"{nid(e)} ({r}) output inserters {cap_out:.1f}/s < need {need_out:.1f}/s")
    info['inserters'] = len(ins)
    return dict(errors=errs, warnings=warns, info=info)

