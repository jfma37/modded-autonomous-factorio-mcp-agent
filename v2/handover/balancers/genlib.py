import sys, json, collections, math
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from comp import *; sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__)))); import balsim as sim2
d = load(); lib = []
for path, bp in flat(d):
    l = bp.get('label', ''); p = parse_label(l)
    if p is None or not bp.get('entities') or not all(e['name'].startswith('express-') for e in bp['entities']): continue
    n, m, tags = p
    ents, W, H = rotated(bp['entities']); i, o = ports(ents, W, H)
    if len(i) != n or len(o) != m: continue
    ents = [{k: v for k, v in e.items() if k in ('name', 'position', 'direction', 'type', 'input_priority', 'output_priority', 'filter')} for e in ents]
    # tests: (a) one full input -> outputs equal; (b) all inputs full -> every output gets min(1, n/m)*75
    res = {}
    outs = {(c, H - 1): 75.0 for c in o}
    for name, ins in (('first', {(i[0], 0): 75.0}), ('last', {(i[-1], 0): 75.0}), ('all', {(c, 0): 75.0 for c in i})):
        r = sim2.simulate(ents, ins, outs, T=40, measure=15)
        tot = sum(ins.values()); want = min(tot, 75 * m) / m
        res[name] = round(min(r.values()) / want, 3)
    cnt = collections.Counter(e['name'] for e in ents)
    lib.append(dict(label=l, n=n, m=m, tags=tags, W=W, H=H, in_cols=i, out_cols=o, test=res, belts=cnt['bob-ultimate-transport-belt'], ug=cnt['bob-ultimate-underground-belt'], splitters=cnt['bob-ultimate-splitter'], ents=ents))
    print(l, res, flush=True)
json.dump(lib, open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), 'balancers_all.json'), 'w'))
