"""Item flows between the v2 slices at the need rate (1.0 robot brain 4/s): for every slice blueprint, every input and output belt with the
items/s it carries, from the inserters that touch it and the machines behind them (machines run at need / (machines x crafts per machine))."""
import json, math, sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); GEN = os.path.join(HERE, '..', 'gen')
sys.path.insert(0, GEN)
import harnesslib as HL

# slice blueprints: (slice, file, port source). Hints = the generators' own belt layout where recipes alone cannot tell two shared belts apart.
SLICES = [('1a', 'cable_slice_slice.json', {}), ('1b', 'cable_slice_1b.json', {}),
          ('2', 'solder_slice.json', {(7, 16): ['bob-tin-plate'], (8, 16): ['copper-plate', 'bob-silver-plate']}),
          ('3', 'wafer_slice.json', {}), ('4', 'slice4.json', {})]
BLOCKS = {'5': 'slice5', '6': 'slice6', '7': 'slice7', '8': 'slice8'}


def load(sizes, protos, recipes):
    """[(slice, block, bp, ports)] with ports in the blueprint's own coordinates."""
    out = []
    for s, f, hints in SLICES:
        bp = json.load(open(os.path.join(GEN, f))); ports, notes = HL.infer_ports(bp, sizes, protos, recipes)
        for p in ports:
            for (x, step), its in hints.items():
                px = math.floor(p['x'])
                if p['dir'] == 'in' and p['kind'] == 'belt' and (px == x or (step and px >= x and (px - x) % step == 0)): p['items'] = its
        bad = [p for p in ports if p['kind'] == 'belt' and not p['items']]
        if bad: raise SystemExit(f'slice {s}: unresolved belts {[p["x"] for p in bad]}')
        out.append((s, f.replace('.json', ''), bp, ports))
    for s, name in BLOCKS.items():
        rep = json.load(open(os.path.join(GEN, name + '_report.json')))
        for b, r in rep.items():
            if b.startswith('_'): continue
            out.append((s, b, json.load(open(os.path.join(GEN, f'{name}_{b}.json'))), r['ports']))
    return out


def belt_flows(units, protos, recipes, need_crafts):
    """Per belt port: items/s per item at need. need_crafts: recipe -> crafts/s the chain needs."""
    from tesi.connect import rot
    count, cps = {}, {}
    for s, b, bp, ports in units:
        for e in bp['blueprint']['entities']:
            if e.get('recipe') and 'crafting_speed' in protos.get(e['name'], {}):
                count[e['recipe']] = count.get(e['recipe'], 0) + 1
                cps[e['recipe']] = protos[e['name']]['crafting_speed'] / recipes[e['recipe']].get('energy_required', .5)
    util = {r: min(1.0, need_crafts.get(r, 0) / (count[r] * cps[r])) for r in count}
    rows = []
    for s, b, bp, ports in units:
        ents = bp['blueprint']['entities']
        from tesi.validate import load_sizes
        cells, belts = {}, {}
        for e in ents:
            if e.get('recipe') and 'crafting_speed' in protos.get(e['name'], {}):
                w, h = SIZES[e['name']]; x0, y0 = math.floor(e['position']['x'] - w / 2 + 1e-6), math.floor(e['position']['y'] - h / 2 + 1e-6)
                for dx in range(w):
                    for dy in range(h): cells[(x0 + dx, y0 + dy)] = e
            elif e['name'] == HL.BELT: belts[(math.floor(e['position']['x']), math.floor(e['position']['y']))] = e
        col = {math.floor(p['x']): p for p in ports if p['kind'] == 'belt'}
        picks, drops = {}, {}
        for e in ents:
            p = protos.get(e['name'], {})
            if p.get('type') != 'inserter': continue
            d = e.get('direction', 0); x, y = e['position']['x'], e['position']['y']
            pu = e.get('pickup_position') or rot(p['pickup_position'], d); dr = e.get('drop_position') or rot(p['insert_position'], d)
            pt = (math.floor(x + pu[0]), math.floor(y + pu[1])); dt = (math.floor(x + dr[0]), math.floor(y + dr[1]))
            if pt in belts and dt in cells and pt[0] in col: picks.setdefault(id(cells[dt]), []).append((pt[0], cells[dt]))
            elif pt in cells and dt in belts and dt[0] in col: drops.setdefault(id(cells[pt]), []).append((dt[0], cells[pt]))
        load = {x: {} for x in col}
        for lst in picks.values():
            m = lst[0][1]; r = m['recipe']; c = cps[r] * util[r]
            for it in [i for i in recipes[r]['ingredients'] if i.get('type', 'item') == 'item']:
                xs = [x for x, _ in lst if it['name'] in col[x]['items']]
                for x in xs: load[x][it['name']] = load[x].get(it['name'], 0) + it.get('amount', 1) * c / len(xs)
        for lst in drops.values():
            m = lst[0][1]; r = m['recipe']; c = cps[r] * util[r]
            out = [o for o in recipes[r]['results'] if o.get('type', 'item') == 'item'][0]
            for x, _ in lst: load[x][out['name']] = load[x].get(out['name'], 0) + out.get('amount', 1) * c / len(lst)
        for x, p in col.items():
            rows.append(dict(slice=s, block=b, x=x, dir=p['dir'], items=p['items'], split=len(p['items']) == 2, rate={k: round(v, 3) for k, v in load[x].items()}))
        for p in ports:
            if p['kind'] == 'pipe': rows.append(dict(slice=s, block=b, x=math.floor(p['x']), dir='in', items=p['items'], split=False, rate={}, fluid=True))
    return rows, util, count


SIZES = None
