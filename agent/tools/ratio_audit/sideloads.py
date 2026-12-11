"""List every side-load (a belt feeding into the side of another belt) in the component area, with the items on both."""
import sys,json,math,collections
sys.path.insert(0,'.')
from model import load
from belts import Net,D,left_off
E=load('comp.txt'); net=Net(E)
ev=[]
for t,n in net.belt.items():
    if n['kind']=='ug' and n['ug']=='input': continue
    d=n['dir']; dx,dy=D[d]; b=(t[0]+dx,t[1]+dy); nb=net.belt.get(b)
    if not nb or nb['kind']=='split' or (nb['kind']=='ug' and nb['ug']=='output'): continue
    db=nb['dir']
    if (db-d)%16 not in (4,12): continue
    behind=net.feeds_from_behind(b); sides=net.side_feeders(b)
    if nb['kind']=='belt' and not behind and len(sides)==1: continue   # a curve
    off=(t[0]-b[0],t[1]-b[1]); lane=0 if off==left_off(db) else 1
    ev.append(dict(src=t,dst=b,lane=lane,behind=behind,nsides=len(sides),dstkind=nb['kind']))
json.dump([dict(e,src=list(e['src']),dst=list(e['dst'])) for e in ev],open('sideloads.json','w'))
print(len(ev),'side-loads;',collections.Counter((e['behind'],e['nsides'],e['dstkind']) for e in ev))
