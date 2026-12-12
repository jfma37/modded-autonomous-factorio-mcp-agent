"""Placement of the final assembly: bands of blocks from top to bottom in the order the items are made.
band = [lane packers of the band's two-item inputs] [gap] [blocks, top aligned, side gaps] [funnel] [distributors of the items they make] [channel]
Lane packers stand above the block they feed (column 2 over the consumer belt when there is room), distributors stand under the block that
makes their item (centred under its output belts). The boundary is the perimeter of the whole area (sources face inwards)."""
import math

BANDS = [
    ['3:wafer_slice', '4:slice4', '1b:cable_slice_1b'],
    ['1a:cable_slice_slice', '2:solder_slice', '6:wooden_board', '6:phenolic_board', '6:fibreglass_board'],
    ['5:basic_components', '5:electronic_components', '5:integrated_electronics', '5:processing_electronics'],
    ['6:basic_circuit_board', '6:circuit_board', '6:superior_board', '6:multi_layer_board', '8:module_case'],
    ['6:cp_electronic_board', '6:cp_advanced_board', '6:cp_processing_board', '6:cp_advanced_processing_board'],
    ['7:electronic_circuit', '7:advanced_circuit', '7:processing_unit', '7:advanced_processing_unit', '8:robot_brain_4'],
]


def place(blocks, nets, side_gap=8, channel=20, margin=4, pk_gap=3, dist_gap=2):
    """Sets ox, oy of every block; returns (W, H, info)."""
    feeds = {}                                                          # consumer (bid, key) -> source block id for packers and distributors
    for n in nets:
        if n['src'][0] == 'block' and n['dst'][0] == 'block': feeds[(n['dst'][1], n['dst'][2])] = n['src'][1]
    makes = {}                                                          # distributor id -> producer unit id
    for n in nets:
        if n['dst'][0] == 'block' and n['dst'][1].startswith('dist:') and n['src'][0] == 'block': makes.setdefault(n['dst'][1], n['src'][1])
    placed = set(); y = margin; rows = []
    for band in BANDS:
        units = [blocks[b] for b in band]
        # packers of this band: one per two-item input of a unit
        pk = []
        for u in units:
            for p in u.ports:
                if p['dir'] == 'in' and p['kind'] == 'belt':
                    s = feeds.get((u.id, p['key']))
                    if s and blocks[s].kind == 'packer': pk.append((u, p, blocks[s]))
        PK = max((b.h for _, _, b in pk), default=0)
        # funnel rows above the unit: packers shifted away from their consumer column need room to come back
        x = margin; ux = {}
        for u in units: ux[u.id] = x; x += u.w + side_gap
        right = -10 ** 9; shifts = 0
        for u, p, b in sorted(pk, key=lambda t: ux[t[0].id] + t[1]['x']):
            want = ux[u.id] + p['x'] - 2; bx = max(want, right + 1); shifts = max(shifts, bx - want); b.ox = bx; right = bx + b.w - 1
        top = y + (PK + pk_gap + min(shifts, 12) if pk else 0)
        for b in [b for _, _, b in pk]: b.oy = top - pk_gap - b.h
        for u in units: u.ox, u.oy = ux[u.id], top; placed.add(u.id)
        bottom = max(u.oy + u.h for u in units)
        # distributors under their producer
        ds = sorted([blocks[d] for d, src in makes.items() if src in band], key=lambda d: d.id)
        cen = {}
        for d in ds:
            src = blocks[makes[d.id]]; xs = [src.ox + p['x'] for p in src.ports if p['dir'] == 'out']
            nin = sum(1 for p in d.ports if p['dir'] == 'in')
            cen[d.id] = (sum(xs) / len(xs), src.oy + src.h + dist_gap + math.ceil(nin / 2) + 1)
        right = -10 ** 9
        for d in sorted(ds, key=lambda d: cen[d.id][0]):
            bx = max(round(cen[d.id][0] - d.w / 2), right + 2); d.ox = bx; right = bx + d.w - 1
            d.oy = cen[d.id][1]
        # a distributor right of its neighbour may sit under another unit: keep it below every unit it overlaps
        for d in ds:
            over = [u for u in units if u.ox <= d.ox + d.w - 1 and d.ox <= u.ox + u.w - 1]
            d.oy = max([d.oy] + [u.oy + u.h + dist_gap + 2 for u in over])
        bottom = max([bottom] + [d.oy + d.h for d in ds])
        rows.append(dict(band=band, top=top, bottom=bottom, packers=len(pk), dists=len(ds)))
        y = bottom + channel
    for b in blocks.values():
        if b.ox is None: raise SystemExit(f'not placed: {b.id}')
    minx = min(b.ox for b in blocks.values()); miny = min(b.oy for b in blocks.values())
    for b in blocks.values(): b.ox += margin - minx; b.oy += margin - miny
    W = max(b.ox + b.w for b in blocks.values()) + margin; H = max(b.oy + b.h for b in blocks.values()) + margin
    return W, H, rows
