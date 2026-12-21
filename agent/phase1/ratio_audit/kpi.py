import sys,collections,math,json; sys.path.insert(0,'.')
import model
from patch import tiles
E=model.load(sys.argv[1] if len(sys.argv)>1 else 'comp.txt')
c=collections.Counter(e['name'] for e in E)
t=collections.Counter(e['type'] for e in E)
occ=set(); xs=[];ys=[]
for e in E:
    if e['type'] in ('lamp',) : continue
    if e['name'].startswith('ee-') and e['type']!='electric-pole': continue
    for q in tiles(e): occ.add(q)
    xs.append(e['x']); ys.append(e['y'])
out=dict(
 machines={k:v for k,v in c.items() if k in ('bob-electronics-machine-3','bob-assembling-machine-6')},
 inserters={k:v for k,v in c.items() if 'inserter' in k},
 belts=c['bob-ultimate-transport-belt'], undergrounds=c['bob-ultimate-underground-belt'], splitters=c['bob-ultimate-splitter'],
 other_belts={k:v for k,v in c.items() if ('belt' in k or 'splitter' in k) and not k.startswith('bob-ultimate')},
 pipes={k:v for k,v in c.items() if 'pipe' in k or k=='pump'},
 substations=c['ee-super-substation'], occupied_tiles=len(occ),
 bbox=(math.floor(min(xs)),math.floor(min(ys)),math.ceil(max(xs)),math.ceil(max(ys))),
 types={k:v for k,v in t.items() if v>20})
print(json.dumps(out,indent=1))
