"""Print the belt path upstream from a tile (follows the single predecessor; at merges lists all)."""
import sys,collections; sys.path.insert(0,'.')
import model
from belts import Net
E=model.load(); net=Net(E)
rev=collections.defaultdict(set)
for u,vs in net.out.items():
    for v in vs:
        a=u[0]; b=v[0]
        if isinstance(a[0],str): a=a[1] if a[0]=='O' else a
        if isinstance(b[0],str): b=b[1] if b[0]=='O' else b
        if a!=b: rev[b].add(a)
t=(int(sys.argv[1]),int(sys.argv[2])); path=[t]; seen={t}
for _ in range(int(sys.argv[3]) if len(sys.argv)>3 else 400):
    ps=[p for p in rev[t] if p not in seen]
    if not ps: break
    if len(ps)>1: print('merge at',t,'from',ps)
    t=ps[0]; seen.add(t); path.append(t)
# compress: print turning points
out=[path[0]]
for i in range(1,len(path)-1):
    a,b,c=path[i-1],path[i],path[i+1]
    if any(isinstance(z[0],str) for z in (a,b,c)) or (b[0]-a[0],b[1]-a[1])!=(c[0]-b[0],c[1]-b[1]): out.append(b)
out.append(path[-1])
import model as _m
U={e['un']:e for e in E}
lab=lambda x:('S@%s,%s'%(U[x[1]]['x'],U[x[1]]['y'])) if isinstance(x[0],str) else str(x)
print(' <- '.join(lab(x) for x in out))
