"""Generic machine column for stage 2 (offline): any crafting machine whose fluid connections face sideways after rotation
(bob-chemical-plant-4, bob-electrolyser-5, bob-oil-refinery-4, bob-electric-chemical-mixing-furnace-2, bob-distillery-5, bob-air-pump-4,
bob-void-pump), with fluid trunks and item belts beside the column.

One column = n machines of one recipe stacked along y with no gap (pitch = machine height). Every side (west, east) of the column has a zone:

    [P] [belt] [exit T1] [T1] [exit T2] [T2] ...        (east zone, mirrored on the west)

  P      the column next to the machines: a pipe-to-ground on every fluid port row (surface toward the machine, underground outward), an
         inserter on the item rows (input from the belt, or output onto the belt, far and near lane alternating)
  belt   one belt for the side's items (two items: one per lane), runs south; inputs enter at the top, outputs leave at the bottom
  T      one vertical plain-pipe trunk per fluid on that side; the port's pipe-to-ground surfaces in the column just before it, facing it.
         Input trunks are fed at their top tile, output trunks give at their bottom tile.
A side with one fluid, no items and every port of that fluid gets its trunk straight in P (plain pipes against the machines).
Fluid boxes take the recipe's fluids in order (first fluid ingredient -> first input box; first fluid result -> first output box), as the
game does for unfiltered boxes (checked in game with plastic, slice 4).
Pipe-to-ground pairs never cross another pipe-to-ground in their row (the validators treat the first one met as the partner)."""
import math
from tesi.connect import rot, DIRV

BELT, POLE, PIPE, PTG = 'bob-ultimate-transport-belt', 'bob-medium-electric-pole-4', 'pipe', 'pipe-to-ground'
FAST, LFAST, EXP, LEXP = 'fast-inserter', 'long-fast-inserter', 'bob-express-inserter', 'long-bob-express-inserter'
PICK = {'fast': 12.4, 'express': 30.4}          # measured items/s from a belt (same table as celllib)
DROP = {'fast': 12.5, 'express': 26.1}          # measured items/s onto a belt
DERATE = 0.8
N, E, S, W = 0, 4, 8, 12
PTG_GAP = 10                                   # plain pipe-to-ground: at most 10 tiles between the two ends


def fluid_ports(proto, recipe, d):
    """[(side 'W'/'E', dy from the machine's top row, fluid, 'in'/'out')] for every used fluid connection of a machine with direction d."""
    fi = [x['name'] for x in recipe['ingredients'] if x.get('type') == 'fluid']
    fo = [x['name'] for x in (recipe.get('results') or []) if x.get('type') == 'fluid']
    w = proto['_size']; out = []; ci = co = 0
    for fb in proto.get('fluid_boxes') or []:
        pt = fb.get('production_type')
        if pt == 'input': fl = fi[ci] if ci < len(fi) else None; ci += 1; io = 'in'
        elif pt == 'output': fl = fo[co] if co < len(fo) else None; co += 1; io = 'out'
        else: continue
        if fl is None: continue
        for pc in fb.get('pipe_connections', []):
            lp = rot(pc['position'], d); fd = (pc['direction'] + d) % 16
            if fd not in (E, W): raise ValueError(f"{proto['name']} {recipe['name']}: port faces {fd}, not sideways at direction {d}")
            dy = int(round(lp[1] + (w[1] - 1) / 2))
            out.append(('E' if fd == E else 'W', dy, fl, io))
    return out


def column(proto, recipe, n, d, in_side=None, cps=None):
    """Plan of one column: zones per side, rows, items. Returns dict with 'width', 'mx' (machine left x), 'ents' builder."""
    mw, mh = proto['_size']
    ports = fluid_ports(proto, recipe, d)
    item_in = [x['name'] for x in recipe['ingredients'] if x.get('type', 'item') == 'item']
    item_out = [x['name'] for x in (recipe.get('results') or []) if x.get('type', 'item') == 'item']
    used = {'W': {dy for s, dy, _, _ in ports if s == 'W'}, 'E': {dy for s, dy, _, _ in ports if s == 'E'}}
    free = {s: [r for r in range(mh) if r not in used[s]] for s in 'WE'}
    fins = {s for s, _, _, io in ports if io == 'in'}
    items = {'W': None, 'E': None}                                   # (dir, [items], rows, [(row, entity name)])
    def amt(x): return (x.get('amount') if x.get('amount') is not None else (x.get('amount_min', 0) + x.get('amount_max', 0)) / 2) * x.get('probability', 1)
    need = {x['name']: amt(x) * (cps or 0) for x in recipe['ingredients'] if x.get('type', 'item') == 'item'}
    def in_rows(rows):
        """Inserter rows for the item inputs on a side with free `rows`: fast where 80% of its measured rate is enough, express otherwise,
        more rows when one express is not enough. None if the side cannot carry it."""
        if len(item_in) == 3:
            if len(rows) < 2: return None
            b1 = need[item_in[0]] + need[item_in[2]]; b2 = need[item_in[1]]
            for k in range(1, len(rows) - 1 + 1):                     # k rows for belt 1 (row 1 is the long inserter for belt 2)
                if k + 1 > len(rows): break
                l1 = b1 / k
                if l1 <= DERATE * PICK['express'] and b2 <= DERATE * PICK['express']:
                    r1 = [rows[0]] + rows[2:2 + k - 1]
                    if len(r1) < k: break
                    return [(r, FAST if l1 <= DERATE * PICK['fast'] else EXP) for r in r1] + [(rows[1], LFAST if b2 <= DERATE * PICK['fast'] else LEXP)]
            return None
        L = sum(need.values()); k0 = 1 if len(item_in) == 1 else min(2, len(rows))
        for k in range(k0, len(rows) + 1):
            if L / k <= DERATE * PICK['fast'] and k == k0: return [(r, FAST) for r in rows[:k]]
            if L / k <= DERATE * PICK['express']: return [(r, FAST if L / k <= DERATE * PICK['fast'] else EXP) for r in rows[:k]]
        return None
    if item_in:
        if len(item_in) > 3: raise ValueError(f"{recipe['name']}: more than 3 item inputs")
        pref = in_side or (next(iter(fins)) if len(fins) == 1 else ('E' if len(free['E']) >= len(free['W']) else 'W'))
        for s in (pref, 'W' if pref == 'E' else 'E'):
            if free[s] and in_rows(free[s]): items[s] = ('in', item_in, free[s], in_rows(free[s])); break
        else: raise ValueError(f"{recipe['name']}: no side has enough inserter rows for {sum(need.values()):.1f} items/s")
    if item_out:
        s = 'W' if items['W'] is None else 'E'
        if items[s] is not None: raise ValueError(f"{recipe['name']}: no side left for the item output")
        if not free[s]: raise ValueError(f"{recipe['name']}: no free row for the output inserter on side {s}")
        o = [x for x in recipe['results'] if x.get('type', 'item') == 'item'][0]; orate = amt(o) * (cps or 0)
        if orate > DERATE * DROP['express']: raise ValueError(f"{recipe['name']}: output {orate:.1f}/s per machine is more than one express inserter")
        items[s] = ('out', item_out[:1], free[s], [(free[s][0], FAST if orate <= DERATE * DROP['fast'] else EXP)])
    zones = {}
    for s in 'WE':
        fl = []
        for side, dy, f, io in ports:
            if side == s and f not in [x[0] for x in fl]: fl.append((f, io))
        direct = len(fl) == 1 and items[s] is None
        cols = ['P'] + (['belt'] if items[s] else []) + (['belt2'] if items[s] and len(items[s][1]) == 3 else [])
        if not direct:
            for f, io in fl: cols += [('exit', f), ('trunk', f, io)]
        zones[s] = dict(fluids=fl, direct=direct, cols=cols)
    zw = {s: (1 if zones[s]['direct'] else len(zones[s]['cols'])) if (zones[s]['fluids'] or items[s]) else 0 for s in 'WE'}
    return dict(proto=proto, recipe=recipe, n=n, d=d, mw=mw, mh=mh, ports=ports, items=items, zones=zones, zw=zw,
                width=zw['W'] + mw + zw['E'])


def build_column(plan, x0, add, rate_out=None):
    """Place one column with its left edge at tile x0 (top row 0). add(name, x, y, **kw) places an entity centred at (x, y).
    Returns (ports, pole_tiles) with ports = [dict(dir, kind, x, y, items)] in block tiles."""
    p = plan; mw, mh, n = p['mw'], p['mh'], p['n']; H = n * mh
    mx = x0 + p['zw']['W']                                           # machine column left tile
    ports_out = []; occupied = set()
    def tcol(s, i):                                                  # tile x of zone column i on side s (0 = P)
        return mx - 1 - i if s == 'W' else mx + mw + i
    toward_m = {'W': E, 'E': W}; away = {'W': W, 'E': E}
    for k in range(n):
        top = k * mh
        add(p['proto']['name'], mx + mw / 2, top + mh / 2, recipe=p['recipe']['name'], direction=p['d'])
    for s in 'WE':
        z = p['zones'][s]
        if not z['fluids'] and not p['items'][s]: continue
        if z['direct']:
            f, io = z['fluids'][0]; x = tcol(s, 0)
            for y in range(H): add(PIPE, x + .5, y + .5); occupied.add((x, y))
            ports_out.append(dict(dir=io, kind='pipe', x=x, y=0 if io == 'in' else H - 1, items=[f], machines=n))
            continue
        colx = {}
        for i, c in enumerate(z['cols']):
            colx[c if isinstance(c, str) else c[:2]] = tcol(s, i)
        for c in z['cols']:
            if isinstance(c, tuple) and c[0] == 'trunk':
                x = colx[('trunk', c[1])]
                for y in range(H): add(PIPE, x + .5, y + .5); occupied.add((x, y))
                ports_out.append(dict(dir=c[2], kind='pipe', x=x, y=0 if c[2] == 'in' else H - 1, items=[c[1]], machines=n))
        for k in range(n):
            top = k * mh
            for side, dy, f, io in p['ports']:
                if side != s: continue
                y = top + dy; px = colx['P']; ex = colx[('exit', f)]
                if abs(ex - px) - 1 > PTG_GAP: raise ValueError(f'pipe-to-ground gap {abs(ex - px) - 1} > {PTG_GAP}')
                add(PTG, px + .5, y + .5, direction=toward_m[s]); add(PTG, ex + .5, y + .5, direction=away[s])
                occupied.add((px, y)); occupied.add((ex, y))
        it = p['items'][s]
        if it:
            io, its, rows, _ = it; bx = colx['belt']
            b1 = list(its) if len(its) <= 2 else [its[0], its[2]]             # three inputs: belt 1 the first and third item (one per lane), belt 2 the second (long inserter)
            b2 = [its[1]] if len(its) == 3 else []
            for bxx, bi in ((bx, b1), (colx.get('belt2'), b2)):
                if not bi: continue
                for y in range(H): add(BELT, bxx + .5, y + .5, direction=S); occupied.add((bxx, y))
                ports_out.append(dict(dir=io, kind='belt', x=bxx, y=0 if io == 'in' else H - 1, items=list(bi), machines=n))
            px = colx['P']
            for k in range(n):
                top = k * mh
                if io == 'in':
                    for r, nm in it[3]:
                        add(nm, px + .5, top + r + .5, direction=away[s]); occupied.add((px, top + r))
                else:
                    r, nm = it[3][0]; kw = dict(direction=toward_m[s])
                    if k % 2 == 1:                                   # near lane: custom drop vector (adjustable inserter)
                        v = 1 if s == 'E' else -1
                        kw.update(pickup_position=[-v, 0], drop_position=[v * .8, 0])
                    add(nm, px + .5, top + r + .5, **kw); occupied.add((px, top + r))
    return ports_out, occupied, mx


def place_poles(add, occupied, x_lo, x_hi, H, mx, mw, step=11):
    """Medium poles (supply 6.5, wire 15) on free tiles, one every `step` rows, as close to the machine column as possible."""
    poles = []
    y = min(4, H - 1)
    while True:
        best = None
        for dy in range(0, 6):
            for yy in (y - dy, y + dy):
                if not 0 <= yy < H: continue
                for x in sorted(range(x_lo, x_hi), key=lambda x: abs(x + .5 - (mx + mw / 2))):
                    if mx <= x < mx + mw: continue
                    if (x, yy) not in occupied: best = (x, yy); break
                if best: break
            if best: break
        if best is not None: add(POLE, best[0] + .5, best[1] + .5); occupied.add(best); poles.append(best)
        if y + 7 >= H: break
        y = min(y + step, H - 1)
    return poles
