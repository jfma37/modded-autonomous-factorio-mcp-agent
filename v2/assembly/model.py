"""Final assembly model: the 26 tested blocks (slices 1a to 8), the hand-over modules (distributors, lane packers) and the nets between their ports.
Every block and module runs its belts south: inputs enter at the top row from the tile above, outputs leave the bottom row onto the tile below,
fluid feeds take the tile above their topmost pipe. A net joins one source to one sink:
  out-port of a block -> in-column of its item's distributor; distributor out-column -> consumer in-port (or one side of a lane packer);
  lane packer output -> consumer in-port; the boundary (any free tile on the factory perimeter) -> consumer in-port, packer side or fluid feed."""
import json, math, os, sys, copy, collections
HERE = os.path.dirname(os.path.abspath(__file__)); V2 = os.path.normpath(os.path.join(HERE, '..')); REPO = os.path.normpath(os.path.join(V2, '..'))
for p in (os.path.join(REPO, 'agent'), os.path.join(V2, 'handover'), os.path.join(V2, 'gen')):
    if p not in sys.path: sys.path.insert(0, p)
from tesi.validate import load_sizes
from tesi.connect import load_protos, rot, DIRV, OPP
import flows as F

N_, E_, S_, W_ = 0, 4, 8, 12
BELT, UG, SPLIT = 'bob-ultimate-transport-belt', 'bob-ultimate-underground-belt', 'bob-ultimate-splitter'
PTG, PIPE, IPIPE, PUMP = 'bob-copper-tungsten-pipe-to-ground', 'pipe', 'infinity-pipe', 'bob-pump-4'
EELOADER, LOADER, VOID = 'ee-infinity-loader', 'mdrn-ultimate-loader', 'void-chest'
UG_REACH, PTG_REACH = 23, 27          # exit at most this many tiles from the entrance (prototype max_distance / max_underground_distance)


def ent_tiles(e, sizes):
    w, h = sizes[e['name']]
    if e.get('direction', 0) in (4, 12): w, h = h, w
    x0, y0 = math.floor(e['position']['x'] - w / 2 + 1e-6), math.floor(e['position']['y'] - h / 2 + 1e-6)
    return [(x0 + i, y0 + j) for i in range(w) for j in range(h)]


class Block:
    """A blueprint chunk in its own coordinates, shifted so that its occupied tiles start at (0, 0). ports: list of dicts
    dir ('in'/'out'), kind ('belt'/'pipe'), x, y (the port tile: head of an input belt, tail of an output belt, top pipe of a fluid feed),
    items, rate {item: items/s at need}, key (unique within the block)."""
    def __init__(self, bid, kind, ents, ports, sizes, label='', wires=None, reserve=None):
        self.id, self.kind, self.label = bid, kind, label
        self.wires = [list(w) for w in (wires or [])]              # [a, connector, b, connector] by the blueprint's own entity_number
        res = [(x, y) for (x0, y0, x1, y1) in (reserve or []) for x in range(x0, x1) for y in range(y0, y1)]   # tiles kept empty (water)
        tiles = [t for e in ents for t in ent_tiles(e, sizes)] + res
        mx, my = min(t[0] for t in tiles), min(t[1] for t in tiles)
        self.reserve = [(x - mx, y - my) for x, y in res]; self.mx, self.my = mx, my     # shift from the blueprint's own coordinates
        self.ents = copy.deepcopy(ents)
        for e in self.ents: e['position'] = dict(x=e['position']['x'] - mx, y=e['position']['y'] - my)
        self.w, self.h = max(t[0] for t in tiles) - mx + 1, max(t[1] for t in tiles) - my + 1
        self.ports = []
        for p in ports:
            q = dict(p); q['x'] = math.floor(p['x']) - mx; q['y'] = math.floor(p['y']) - my
            if 'acc' in p: q['acc'] = (p['acc'][0] - mx, p['acc'][1] - my, p['acc'][2])       # access tile and direction other than the top/bottom default
            self.ports.append(q)
        self.ox = self.oy = None                                   # placement (top left tile)

    def port(self, key): return next(p for p in self.ports if p['key'] == key)

    def access(self, p):
        """(tile next to the port in global coordinates, direction items move there)."""
        if 'acc' in p: return ((self.ox + p['acc'][0], self.oy + p['acc'][1]), p['acc'][2])
        x, y = self.ox + p['x'], self.oy + p['y']
        return ((x, y - 1), S_) if p['dir'] == 'in' else ((x, y + 1), S_)


def load_all(all_items, merged, linesheet):
    sizes = load_sizes(all_items); protos, recipes = load_protos(merged); F.SIZES = sizes
    need = {r['recipe']: r['crafts_per_s'] for r in json.load(open(linesheet))['recipes']}
    units = F.load(sizes, protos, recipes)
    rows, util, count = F.belt_flows(units, protos, recipes, need)
    rate = {(r['slice'], r['block'], r['x'], r['dir']): r for r in rows}
    blocks = {}
    for s, b, bp, ports in units:
        ps = []
        for p in ports:
            x = math.floor(p['x']); r = rate.get((s, b, x, p['dir']))
            q = dict(dir=p['dir'], kind=p['kind'], x=p['x'], y=p['y'], items=list(p['items'] or []), rate=(r or {}).get('rate', {}),
                     key=f"{p['dir']}{'F' if p['kind'] == 'pipe' else ''}{x}")
            ps.append(q)
        keys = collections.Counter(q['key'] for q in ps)
        if any(v > 1 for v in keys.values()): raise SystemExit(f'{s} {b}: two ports in one column {keys.most_common(3)}')
        blocks[f'{s}:{b}'] = Block(f'{s}:{b}', 'unit', bp['blueprint']['entities'], ps, sizes, label=f'slice {s} {b}', wires=bp['blueprint'].get('wires'))
    return sizes, protos, recipes, blocks, util


def mirror_packer(ents):
    """Lane packer mirrored left to right (5 tiles wide): positions x -> 5 - x, inserters turned west <-> east; belts run south either way."""
    out = []
    for e in ents:
        e = dict(e); e['position'] = dict(e['position'], x=5 - e['position']['x'])
        if 'inserter' in e['name']: e['direction'] = {4: 12, 12: 4}.get(e.get('direction', 0), e.get('direction', 0))
        for k in ('pickup_position', 'drop_position'):
            if k in e: e[k] = dict(e[k], x=-e[k]['x'])
        out.append(e)
    return out


def build_netlist(blocks, sizes, handover_dir):
    """Adds distributor and packer blocks; returns nets: dict(id, kind, item(s), rate, src=('block', bid, key) | ('wall', items),
    dst=('block', bid, key))."""
    H = json.load(open(os.path.join(handover_dir, 'handover.json')))
    ub = lambda s, b: f'{s}:{b}'
    nets = []
    def net(kind, items, rate, src, dst, note=''):
        nets.append(dict(id=len(nets), kind=kind, items=items, rate=rate, src=src, dst=dst, note=note))
    # lane packers, one per two-item consumer belt
    pack_of = {}
    for pk in H['packers']:
        mod = json.load(open(os.path.join(handover_dir, pk['file'].replace('.txt', '.json'))))
        for j, u in enumerate(pk['used_by']):
            _, s, b, xs = u.split(' '); x = int(xs.split('=')[1])
            bid = f"pack{pk['id']}@{s}:{b}:{x}"; Hh = pk['height']
            # Every second copy of a packer kind is mirrored. A packer's inserters stand on one side of each input belt and empty the near lane
            # first (run 4, 2026-12-13: the 4 copies of packer 9 took 102 /s of electronic components from the right lane and 2 /s from the left,
            # so the right lane ran out at its supply limit, half of the makers' output, while the left lane backed up into the makers: 0.963 /s).
            # A mirrored copy has P on the east and Q on the west input, so it empties the other lane of each item.
            mir = bool(j % 2)
            ents_ = mirror_packer(mod['blueprint']['entities']) if mir else mod['blueprint']['entities']
            xP, xQ = (4, 0) if mir else (0, 4)
            ports = [dict(dir='in', kind='belt', x=xP, y=0, items=[pk['P']], rate={pk['P']: pk['rate_P']}, key='P'),
                     dict(dir='in', kind='belt', x=xQ, y=0, items=[pk['Q']], rate={pk['Q']: pk['rate_Q']}, key='Q'),
                     dict(dir='out', kind='belt', x=2, y=Hh - 1, items=[pk['P'], pk['Q']], rate={pk['P']: pk['rate_P'], pk['Q']: pk['rate_Q']}, key='O')]
            blk = Block(bid, 'packer', ents_, ports, sizes, label=f"lane packer {pk['id']}{' (mirrored)' if mir else ''} for slice {s} {b} x={x}", wires=mod['blueprint'].get('wires'))
            assert blk.w == 5 and blk.h == Hh, (blk.w, blk.h, Hh)
            blocks[bid] = blk; pack_of[(s, b, x)] = blk
            ublk = blocks[ub(s, b)]; key = f'in{x - 0}'
            # unit port keys use the blueprint's own x; find the port whose original column is x
            cand = [p for p in ublk.ports if p['dir'] == 'in' and p['kind'] == 'belt' and p['key'] == f'in{x}']
            assert len(cand) == 1, (u, [p['key'] for p in ublk.ports][:10])
            net('belt', [pk['P'], pk['Q']], cand[0]['rate'], ('block', bid, 'O'), ('block', ublk.id, cand[0]['key']), 'packer out')
    def consumer_dst(c, item):
        if c['split']:
            pb = pack_of[(c['slice'], c['block'], c['x'])]
            side = 'P' if pb.port('P')['items'][0] == item else 'Q'
            assert pb.port(side)['items'][0] == item
            return ('block', pb.id, side)
        return ('block', ub(c['slice'], c['block']), f"in{c['x']}")
    # distributors
    for it, e in H['intermediate'].items():
        d = H['distributors'][it]
        mod = json.load(open(os.path.join(handover_dir, d['file'].replace('.txt', '.json'))))
        bid = f'dist:{it}'
        ports = [dict(dir='in', kind='belt', x=c, y=0, items=[it], rate={it: p['rate']}, key=f'i{i}') for i, (c, p) in enumerate(zip(d['input_columns'], e['producers']))]
        ports += [dict(dir='out', kind='belt', x=c, y=d['height'] - 1, items=[it], rate={it: cns['rate']}, key=f'o{i}') for i, (c, cns) in enumerate(zip(d['output_columns'], e['consumers']))]
        blk = Block(bid, 'dist', mod['blueprint']['entities'], ports, sizes, label=f'distributor {it}', wires=mod['blueprint'].get('wires'))
        assert blk.w == d['width'] and blk.h == d['height'], (it, blk.w, blk.h, d['width'], d['height'])
        blocks[bid] = blk
        for i, p in enumerate(e['producers']):
            net('belt', [it], p['rate'], ('block', ub(p['slice'], p['block']), f"out{p['x']}"), ('block', bid, f'i{i}'), 'to distributor')
        for i, c in enumerate(e['consumers']):
            net('belt', [it], c['rate'], ('block', bid, f'o{i}'), consumer_dst(c, it), 'from distributor')
    # boundary items
    for it, e in H['boundary'].items():
        for c in e['consumers']:
            net('belt', [it], c['rate'], ('wall', [it]), consumer_dst(c, it), 'from the wall')
    # fluids
    for bid, blk in blocks.items():
        tops = {(p['x'], p['y']): p for p in blk.ports if p['kind'] == 'pipe'}
        for p in blk.ports:
            if p['kind'] != 'pipe': continue
            left = tops.get((p['x'] - 1, p['y']))
            if left is not None and left['items'] == p['items']: p['joined'] = left['key']; continue     # adjacent tops = one pipe network, one feed
            net('fluid', p['items'], None, ('wall', p['items']), ('block', bid, p['key']), 'fluid from the wall')
    # check every port is used once
    used = collections.Counter()
    for n in nets:
        for end in (n['src'], n['dst']):
            if end[0] == 'block': used[(end[1], end[2])] += 1
    missing = [(bid, p['key'], p['items']) for bid, blk in blocks.items() for p in blk.ports if used[(bid, p['key'])] == 0 and 'joined' not in p]
    double = [k for k, v in used.items() if v > 1]
    unknown = [k for k in used if k[0] not in blocks or not any(p['key'] == k[1] for p in blocks[k[0]].ports)]
    return nets, dict(missing=missing, double=double, unknown=unknown)


if __name__ == '__main__':
    A = os.path.join(REPO, 'data', 'all-items.json'); M = os.path.join(V2, 'merged.json'); L = os.path.join(V2, 'data', 'linesheet-v2.json')
    sizes, protos, recipes, blocks, util = load_all(A, M, L)
    nets, chk = build_netlist(blocks, sizes, os.path.join(V2, 'handover'))
    print(len(blocks), 'blocks', collections.Counter(b.kind for b in blocks.values()))
    print(len(nets), 'nets', collections.Counter(n['note'] for n in nets))
    print('missing', chk['missing']); print('double', chk['double']); print('unknown', chk['unknown'])
