"""Game-test harness for any v2 slice blueprint (all belts run south, as in every v2 slice).

infer_ports(): reads the blueprint alone and finds its ports: input belts (picked from, never filled) with the item(s) they must carry,
output belts (filled, never picked from) with their product, and one feed tile per fluid pipe network with its fluid. Items on an input belt
come from the recipes of the machines its inserters feed, minus what the machine gets by direct insertion; a belt shared by machines that need
different items is resolved by elimination (the other belts of a machine already carry the rest). Two items left on one belt = one item per lane.
build_harness(): adds the sources (ee-infinity-loader, one filter per lane; infinity pipes) above every input, the sinks (powered ultimate loader
into a void chest) below every output, a pole row under the sinks, link poles where a block's network does not reach it, and the copper wires."""
import copy, math

BELT, POLE = 'bob-ultimate-transport-belt', 'bob-medium-electric-pole-4'
EELOADER, LOADER, VOID, IPIPE = 'ee-infinity-loader', 'mdrn-ultimate-loader', 'void-chest', 'infinity-pipe'
PIPES = ('pipe', 'pipe-to-ground')


def _tiles(e, sizes):
    w, h = sizes[e['name']]
    x0, y0 = math.floor(e['position']['x'] - w / 2 + 1e-6), math.floor(e['position']['y'] - h / 2 + 1e-6)
    return [(x0 + dx, y0 + dy) for dx in range(w) for dy in range(h)]


def infer_ports(bp, sizes, protos, recipes):
    from tesi.connect import rot, DIRV
    ents = bp['blueprint']['entities']
    machine_at, belt_at = {}, {}
    for e in ents:
        if 'crafting_speed' in protos.get(e['name'], {}) and e.get('recipe'):
            for t in _tiles(e, sizes): machine_at[t] = e
        elif e['name'] == BELT:
            belt_at[(math.floor(e['position']['x']), math.floor(e['position']['y']))] = e
    # belt groups: vertical runs of south belts
    group, groups = {}, []
    for (x, y) in sorted(belt_at, key=lambda t: (t[0], t[1])):
        if (x, y - 1) in belt_at: group[(x, y)] = group[(x, y - 1)]; groups[group[(x, y)]]['tail'] = y
        else: group[(x, y)] = len(groups); groups.append(dict(x=x, head=y, tail=y, picks=[], drops=[]))
    direct = {}                                                     # machine id -> items it gets by direct insertion
    for e in ents:
        p = protos.get(e['name'], {})
        if p.get('type') != 'inserter': continue
        d = e.get('direction', 0); x, y = e['position']['x'], e['position']['y']
        pu = e.get('pickup_position') or rot(p['pickup_position'], d); dr = e.get('drop_position') or rot(p['insert_position'], d)
        pt = (math.floor(x + pu[0]), math.floor(y + pu[1])); dt = (math.floor(x + dr[0]), math.floor(y + dr[1]))
        if pt in belt_at and dt in machine_at: groups[group[pt]]['picks'].append(machine_at[dt])
        elif pt in machine_at and dt in belt_at: groups[group[dt]]['drops'].append(machine_at[pt])
        elif pt in machine_at and dt in machine_at:
            src = recipes[machine_at[pt]['recipe']]
            direct.setdefault(id(machine_at[dt]), set()).update(r['name'] for r in src['results'] if r.get('type', 'item') == 'item')
    need = lambda m: {i['name'] for i in recipes[m['recipe']]['ingredients'] if i.get('type', 'item') == 'item'} - direct.get(id(m), set())
    items, notes = {}, []
    ins = [g for g, G in enumerate(groups) if G['picks'] and not G['drops']]
    feeds_of = {}
    for g in ins:
        for m in groups[g]['picks']: feeds_of.setdefault(id(m), (m, set()))[1].add(g)
    for _ in range(20):
        changed = False
        for g in ins:
            if g in items: continue
            cand = set.intersection(*[need(m) for m in groups[g]['picks']])
            for m in groups[g]['picks']:
                cand -= {i for h in feeds_of[id(m)][1] if h != g and h in items for i in items[h]}
            if len(cand) == 1 or (cand and all(not (feeds_of[id(m)][1] - {g} - set(items)) for m in groups[g]['picks'])):
                items[g] = sorted(cand); changed = True
        if not changed: break
    ports = []
    for g, G in enumerate(groups):
        if G['picks'] and not G['drops']:
            if g not in items: notes.append(f"input belt at x={G['x']}: items not resolved")
            elif len(items[g]) > 2: notes.append(f"input belt at x={G['x']}: {items[g]} (more than 2 items)")
            ports.append(dict(dir='in', kind='belt', x=G['x'], y=G['head'], items=items.get(g), candidates=sorted(set.intersection(*[need(m) for m in G['picks']]))))
        elif G['drops']:
            prod = sorted({r['name'] for m in G['drops'] for r in recipes[m['recipe']]['results'] if r.get('type', 'item') == 'item'})
            if G['picks']: notes.append(f"belt at x={G['x']} is filled and picked from (internal); a sink takes what reaches its end")
            ports.append(dict(dir='out', kind='belt', x=G['x'], y=G['tail'], items=prod))
    # fluid networks: union-find over pipes, fluid from the machine ports on them, feed = topmost tile
    pipes = {(math.floor(e['position']['x']), math.floor(e['position']['y'])): e for e in ents if e['name'] in PIPES}
    par = {t: t for t in pipes}
    def f(t):
        while par[t] != t: par[t] = par[par[t]]; t = par[t]
        return t
    opens = lambda e, d: e['name'] == 'pipe' or e.get('direction', 0) == d
    for (x, y), e in pipes.items():
        for d, (vx, vy) in DIRV.items():
            n = pipes.get((x + vx, y + vy))
            if n is not None and opens(e, d) and opens(n, (d + 8) % 16): par[f((x, y))] = f((x + vx, y + vy))
        if e['name'] == 'pipe-to-ground':
            ud = (e.get('direction', 0) + 8) % 16; vx, vy = DIRV[ud]
            for k in range(1, 12):
                o = pipes.get((x + vx * k, y + vy * k))
                if o is not None and o['name'] == 'pipe-to-ground':
                    if o.get('direction', 0) == ud: par[f((x, y))] = f((x + vx * k, y + vy * k))
                    break
    fluid_of = {}
    for e in ents:
        p = protos.get(e['name'], {})
        if 'crafting_speed' not in p or not p.get('fluid_boxes') or not e.get('recipe'): continue
        fi = [x['name'] for x in recipes[e['recipe']]['ingredients'] if x.get('type') == 'fluid']; ci = 0; d = e.get('direction', 0)
        for fb in p['fluid_boxes']:
            if fb.get('production_type') != 'input': continue
            fl = fi[ci] if ci < len(fi) else None; ci += 1
            for pc in fb.get('pipe_connections', []):
                if fl is None: continue
                lp = rot(pc['position'], d); vx, vy = DIRV[(pc['direction'] + d) % 16]
                t = (math.floor(e['position']['x'] + lp[0] + vx), math.floor(e['position']['y'] + lp[1] + vy))
                if t in pipes:
                    r = f(t)
                    if fluid_of.get(r, fl) != fl: notes.append(f'pipe network at {t} reaches two fluids')
                    fluid_of[r] = fl
    tops = {}
    for t in pipes:
        r = f(t)
        if r in fluid_of and (r not in tops or (t[1], t[0]) < (tops[r][1], tops[r][0])): tops[r] = t
    for r, (x, y) in tops.items(): ports.append(dict(dir='in', kind='pipe', x=x, y=y, items=[fluid_of[r]]))
    return ports, notes


def build_harness(whole, ports, label, ctx):
    """ctx: sizes, protos, recipes, supply, consumers, reach, rates, validate, validate_power, check, wire_poles, validate_wires.
    Measured 2026-12-12: one sink (mdrn-ultimate-loader + void-chest) drained only 56-59 items/s from a lane-packed belt (east lane of a south belt first; slice 3 wafer belts did pass 61.5 /s);
    an output above about 50 /s needs a splitter and two sinks (see v2/handover/pack_variants.py --set 3)."""
    sizes, reach = ctx['sizes'], ctx['reach']
    bp = copy.deepcopy(whole); ents = bp['blueprint']['entities']; bp['blueprint']['label'] = label
    occ = set()
    for e in ents: occ.update(_tiles(e, sizes))
    def add(name, x, y, **k):
        ents.append(dict(entity_number=len(ents) + 1, name=name, position=dict(x=x + .5, y=y + .5), **k)); occ.add((x, y))
    src = snk = 0; notes = []
    for p in ports:
        x, y = math.floor(p['x']), math.floor(p['y'])
        if p['dir'] == 'in':
            if (x, y - 1) in occ: notes.append(f"no free tile above the input at ({x},{y})"); continue
            if p['kind'] == 'belt':
                it = list(p['items']) * (2 if len(p['items']) == 1 else 1)
                add(EELOADER, x, y - 1, direction=8, type='output', filters=[dict(index=1, name=it[0]), dict(index=2, name=it[1])])
            else:
                add(IPIPE, x, y - 1, infinity_settings=dict(name=p['items'][0], percentage=1, mode='at-least'))
            src += 1
        else:
            if (x, y + 1) in occ or (x, y + 2) in occ: notes.append(f"no free tiles below the output at ({x},{y})"); continue
            add(LOADER, x, y + 1, direction=8, type='input'); add(VOID, x, y + 2); snk += 1
    outs = [p for p in ports if p['dir'] == 'out']
    ybot = max(math.floor(p['y']) for p in outs) if outs else max(t[1] for t in occ)
    sink_xs = sorted(math.floor(p['x']) for p in outs)
    # pole row under the sinks (supply +-6.5, wire 15): every sink within 6 tiles of a pole, poles at most 12 apart
    if sink_xs:
        x, last = sink_xs[0], None
        while x <= sink_xs[-1] + 6:
            add(POLE, x, ybot + 3); last = x; x += 12
    bp['blueprint']['wires'] = bp['blueprint'].get('wires', []) + ctx['wire_poles'](bp, reach)
    for _ in range(8):
        if not any('separate networks' in m for m in ctx['validate_wires'](bp, reach)): break
        _add_links(bp, ybot + 3, occ, ctx); bp['blueprint']['wires'] = bp['blueprint'].get('wires', []) + ctx['wire_poles'](bp, reach)
    e1 = ctx['validate'](bp, sizes)
    ee = {e['entity_number'] for e in ents if e['name'] == EELOADER}
    e1 = [m for m in e1 if not any(m.startswith(f'loader#{n} has nothing') for n in ee)]
    e2 = ctx['validate_power'](bp, sizes, ctx['supply'], ctx['consumers'], substation=POLE) + ctx['validate_wires'](bp, reach)
    r = ctx['check'](bp, ctx['protos'], sizes, ctx['recipes'], ctx['rates'])
    cnt = {}
    for e in ents: cnt[e['name']] = cnt.get(e['name'], 0) + 1
    rep = dict(entities=len(ents), sources=src, sinks=snk, counts=cnt, notes=notes, validate_errors=e1, power_errors=e2, connect_errors=r['errors'],
               connect_warnings_count=len(r['warnings']), connect_warnings_first=r['warnings'][:10])
    return bp, rep


def _add_links(bp, yrow, occ, ctx):
    """Every pole network that does not reach the sink row gets poles straight down from its lowest pole, on free tiles, at most 12 apart."""
    from tesi.wires import _poles, _groups, _find
    reach = ctx['reach']; ents = bp['blueprint']['entities']
    poles = _poles(bp, reach); par = _groups(bp, poles)
    groups = {}
    for p in poles: groups.setdefault(_find(par, p[0]), []).append(p)
    row = _find(par, max(poles, key=lambda p: p[2])[0])
    for root, ps in groups.items():
        if root == row: continue
        lo = max(ps, key=lambda p: p[2]); x, y = math.floor(lo[1]), math.floor(lo[2])
        while y + 12 < yrow:
            placed = False
            for ny in range(y + 12, y + 3, -1):
                for nx in (x, x - 1, x + 1, x - 2, x + 2, x - 3, x + 3):
                    if (nx, ny) not in occ:
                        ents.append(dict(entity_number=len(ents) + 1, name=POLE, position=dict(x=nx + .5, y=ny + .5))); occ.add((nx, ny)); x, y = nx, ny; placed = True; break
                if placed: break
            if not placed: break
