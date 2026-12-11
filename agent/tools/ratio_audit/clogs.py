"""Find items stuck at belt dead ends that no inserter on that belt picks up (they clog the end)."""
import sys,math,collections,json,subprocess; sys.path.insert(0,'.')
import model
from belts import Net
from rc import rc
E=model.load(); net=Net(E)
it=model.samples(E=E); machines,ii,io=model.build(E,it)
succ=collections.defaultdict(set); pred=collections.defaultdict(set)
for u,vs in net.out.items():
    for v in vs:
        a=u[0]; b=v[0]
        if isinstance(a[0],str) and a[0]=='O': a=a[1]
        if isinstance(b[0],str) and b[0]=='O': b=b[1]
        if a!=b: succ[a].add(b); pred[b].add(a)
ends=[t for t in net.belt if isinstance(t[0],int) and not succ[t] and net.belt[t]['kind']=='belt']
# items the machines along the upstream chain of each end can take
recipe_ings={}
want=collections.defaultdict(set)
for m in machines:
    if not m['rec']: continue
    ings=set(i for i,a in model.recipe(m['rec'])[1])
    for e in ii[m['un']]:
        px,py=map(float,e['pu'].split(',')); want[(math.floor(px),math.floor(py))]|=ings
r=rc()
pts=','.join('{%d,%d}'%t for t in ends)
lua=open('beltq.lua').read().replace('$PTS',pts)
out=r.run('/sc '+lua.replace('\n',' '))
cont={}
for l in out.strip().split('\n'):
    k,v=l.split(':',1); x,y=map(int,k.split(',')); cont[(x,y)]=v
bad=[]
for t in ends:
    # walk upstream 60 tiles collecting wanted items
    seen={t}; q=[t]; w=set()
    while q:
        u=q.pop()
        w|=want.get(u,set())
        for p in pred[u]:
            if p not in seen and len(seen)<400: seen.add(p); q.append(p)
    c=cont.get(t,'')
    names=set(x.split('x')[0] for x in __import__('re').findall(r'([a-z0-9\-]+x\d+)',c))
    short=lambda n:n
    foreign=[n for n in names if not any(n in (i.replace('bob-','')[:14]) or (i.replace('bob-','')[:14]).startswith(n) for i in w)]
    if foreign and w: bad.append((t,c,sorted(w)[:6]))
for b in bad: print(b)
print(len(ends),'ends,',len(bad),'with items nobody there takes')
