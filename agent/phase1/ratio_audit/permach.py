import sys,collections; sys.path.insert(0,'.')
from model import *
tag=sys.argv[1]; recs=sys.argv[2:]
E=load(); byun={e['un']:e for e in E if e['type']=='assembling-machine'}
snaps=[s for s in open('mstat_%s.txt'%tag).read().split('#\n') if s.strip()]
per=collections.defaultdict(collections.Counter)
for sn in snaps[1:]:
    for l in sn.split('\n')[1:]:
        if not l: continue
        u,st,miss,pf=l.split(':'); u=int(u)
        if u in byun and byun[u]['rec'] in recs: per[u][st+('<'+miss.rstrip('+') if miss else '')]+=1
rows=collections.defaultdict(list)
for u,c in per.items():
    m=byun[u]; tot=sum(c.values())
    rows[(m['rec'],m['y'])].append((m['x'],{k.replace('item_ingredient_shortage','short').replace('bob-',''):round(100*v/tot) for k,v in c.most_common(2)}))
for k in sorted(rows):
    print(k)
    for x,d in sorted(rows[k]): print('    ',x,d)
