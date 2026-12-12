#!/usr/bin/env python3
"""Strip construction for the reconciled floorplan (v3). Offline, nothing is placed in the game.

The construction is the PC session's (v2/measured/floorplan.py, 2026-12-12), ported unchanged so that the
unsplit chain reproduces its totals (76 strips, 20,526 strip tiles); the only addition is that plain copper cable
is split in two pseudo recipes (cc-T 54 machines for slice 1a, cc-P 33 for slice 1b) so that the strips can be
compared with the two generated slices.

A strip = two rows of machines facing a centre of at most 3 belts/pipes (adjustable inserters reach 3 tiles):
  [out belts][inserter][machine][inserter][centre][inserter][machine][inserter][out belts]
Strips are at most 60 tiles long.

Usage as module: build(rows, reg) -> list of strip dicts. CLI: strips.py  (prints the check against the PC totals
and the strip footprint of every block).
"""
import json, math, pathlib, sys

H = pathlib.Path(__file__).resolve().parent
V2 = H.parent
LANE, MAXLEN = 37.5, 60


def kind_of(reg, it):
    return reg['items'].get(it, {}).get('kind')


def build(rows, reg):
    """rows: linesheet-like recipe rows [{recipe, machine, n, ports:[[dir,item,rate_per_machine,..],..]}]."""
    out = []
    for r in rows:
        name = r['recipe']; base = r.get('base', name)
        w = reg['machines'][r['machine']]['size'][0]; n = r['n']
        solids = [p for p in r['ports'] if p[0] == 'in' and kind_of(reg, p[1]) == 'item']
        fluids = [x for x in reg['recipes'][base]['in'] if x['type'] == 'fluid']
        outs = [p for p in r['ports'] if p[0] == 'out' and kind_of(reg, p[1]) == 'item']
        S = max(1, math.ceil(math.ceil(n / 2) * w / MAXLEN))

        def cross(nm):
            lanes = sum(math.ceil(p[2] * nm / LANE) for p in solids)
            return math.ceil(lanes / 2), len(fluids)
        while S < n:
            nm_max = n // S + (1 if n % S else 0); k_in, k_f = cross(nm_max)
            if k_in + k_f <= 3: break
            S += 1
        for si in range(S):
            nm = n // S + (1 if si < n % S else 0)
            a = math.ceil(nm / 2); side = max(a, 1); L = side * w
            k_in, k_f = cross(nm)
            out_lanes_side = sum(math.ceil(p[2] * side / LANE) for p in outs); ko = max(1, math.ceil(out_lanes_side / 2))
            Wd = 2 * (ko + 2 + w) + k_in + k_f
            out.append(dict(recipe=name, idx=si, machine=r['machine'], machines=nm, w=w, L=L, W=Wd,
                            center_belts=k_in, center_pipes=k_f, out_belts_per_side=ko, reach_ok=(k_in + k_f) <= 3))
    return out


def split_cable(rows, cc_t=54, cc_p=33):
    """copper-cable -> cc-T / cc-P pseudo recipes with the machine counts that the two slices really build."""
    res = []
    for r in rows:
        if r['recipe'] == 'copper-cable':
            for tag, n in (('cc-T', cc_t), ('cc-P', cc_p)):
                q = dict(r); q['recipe'] = tag; q['base'] = 'copper-cable'; q['n'] = n
                res.append(q)
        else:
            res.append(r)
    return res


if __name__ == '__main__':
    reg = json.load(open(V2 / 'data' / 'registry-v2.json')); ls = json.load(open(V2 / 'data' / 'linesheet-v2.json'))
    plain = build(ls['recipes'], reg)
    print('unsplit chain: strips', len(plain), 'strip tiles', sum(s['W'] * s['L'] for s in plain),
          'machine tiles', sum(s['machines'] * s['w'] ** 2 for s in plain), 'machines', sum(s['machines'] for s in plain))
    print('PC session reported: strips 76, strip tiles 20,526, machine tiles 6,568, machines 1,237')
    sp = build(split_cable(ls['recipes']), reg)
    print('with cable split: strips', len(sp), 'strip tiles', sum(s['W'] * s['L'] for s in sp), 'machines', sum(s['machines'] for s in sp))
