import json,math,collections,sys
ROOT=__import__('pathlib').Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT/'agent'))
from tesi.validate import load_sizes
SIZES=load_sizes(str(ROOT/'data'/'all-items.json'))
D=json.load(open(ROOT/'data'/'all-items.json'))
REC={};INS={}
for s in ('vanilla','modified_vanilla','added'): REC.update(D[s].get('recipe',{})); INS.update(D[s].get('inserter',{}))
SPEED={'bob-electronics-machine-3':4.0,'bob-assembling-machine-6':3.5}
HAND=8
def load(path='comp.txt'):
    E=[]
    for l in open(path).read().split('\n'):
        if not l: continue
        f=l.split('|'); E.append(dict(name=f[0],type=f[1],x=float(f[2]),y=float(f[3]),dir=int(f[4]),x2=f[5],pu=f[6],dr=f[7],rec=f[8],tg=f[10],un=int(f[11])))
    return E
def samples(path='samp.txt',E=None):
    it=collections.defaultdict(set)
    for l in open(path).read().split('\n'):
        if ':' not in l: continue
        u,v=l.split(':',1)
        for n in v.split('+'):
            if n: it[int(u)].add(n)
    if E is not None:
        # inserters on the same belt row (same pickup tile row, within 40 tiles) share the belt's items
        rows=collections.defaultdict(list)
        for e in E:
            if e['type']!='inserter' or not e['tg'].startswith('bob-ultimate'): continue
            px,py=map(float,e['pu'].split(','))
            rows[math.floor(py)].append((px,e['un']))
        for r,lst in rows.items():
            for px,u in lst:
                if it.get(u): continue
                near=[v for qx,v in lst if abs(qx-px)<40 and it.get(v)]
                for v in near: it[u]|=it[v]
    return it
def ins_cap(e,role,hand=HAND,name=None):
    """items/s for one inserter, calibrated on the bench (hand 7 and 8)."""
    n=name or e['name']; p=INS[n]
    x,y=e['x'],e['y']; px,py=map(float,e['pu'].split(',')); dx,dy=map(float,e['dr'].split(','))
    a=(px-x,py-y); b=(dx-x,dy-y); ra=math.hypot(*a); rb=math.hypot(*b)
    ang=math.degrees(math.acos(max(-1,min(1,(a[0]*b[0]+a[1]*b[1])/(ra*rb)))))
    rot=(ang/360)/p['rotation_speed']; ext=abs(ra-rb)/p['extension_speed']
    half=max(rot,ext)
    bulk=p.get('bulk',False)
    if bulk:
        return 44.0 if role=='in' else 33.0   # bench lower bounds (hand 21)
    express=p['rotation_speed']>=0.1
    if role=='in':
        k=5.0 if express else (9.9 if ra<1.5 else 12.4)
        k=k*hand/8
    else:
        k=hand*(0.9 if express else 1.05)
    return hand*60/(2*half+k)
def recipe(rn):
    r=REC[rn]; t=r.get('energy_required',0.5)
    ings=[(i['name'],i['amount']) for i in r['ingredients'] if i.get('type','item')=='item']
    flu=[(i['name'],i['amount']) for i in r['ingredients'] if i.get('type','item')=='fluid']
    res=r['results'][0]
    return t,ings,flu,(res['name'],res['amount'])
def tiles_of(e):
    w,h=SIZES.get(e['name'],(1,1))
    if e['dir'] in (4,12): w,h=h,w
    return (e['x']-w/2,e['y']-h/2,e['x']+w/2,e['y']+h/2)
def maxflow(cap_src,edges,cap_sink):
    # tiny Edmonds-Karp: nodes 's', ('j',k), ('i',name), 't'
    G=collections.defaultdict(lambda:collections.defaultdict(float))
    for j,c in cap_src.items(): G['s'][('j',j)]+=c
    for j,i in edges: G[('j',j)][('i',i)]+=1e9
    for i,c in cap_sink.items(): G[('i',i)]['t']+=c
    flow=0
    while True:
        par={'s':None}; q=collections.deque(['s'])
        while q and 't' not in par:
            u=q.popleft()
            for v,c in G[u].items():
                if c>1e-9 and v not in par: par[v]=u; q.append(v)
        if 't' not in par: return flow
        v='t'; aug=1e18
        while par[v] is not None: aug=min(aug,G[par[v]][v]); v=par[v]
        v='t'
        while par[v] is not None: u=par[v]; G[u][v]-=aug; G[v][u]+=aug; v=u
        flow+=aug
def machine_cap(m,ins_in,ins_out,items,hand=HAND,upgrade=None):
    t,ings,flu,(pn,pa)=recipe(m['rec']); sp=SPEED[m['name']]
    cmax=sp/t
    caps={}; edges=[]
    for e in ins_in:
        nm=upgrade(e,'in') if upgrade else e['name']
        caps[e['un']]=ins_cap(e,'in',hand,nm)
        carried=items.get(e['un'],set())
        for i,a in ings:
            if i in carried: edges.append((e['un'],i))
    missing=[i for i,a in ings if not any(ii==i for _,ii in edges)]
    lo,hi=0.0,cmax*1.0000001
    if missing: cin=0.0
    else:
        for _ in range(40):
            mid=(lo+hi)/2
            f=maxflow(caps,edges,{i:mid*a for i,a in ings})
            if f>=mid*sum(a for _,a in ings)-1e-6: lo=mid
            else: hi=mid
        cin=lo
    capout=sum(ins_cap(e,'out',hand,upgrade(e,'out') if upgrade else e['name']) for e in ins_out)
    cout=capout/pa
    return dict(cmax=cmax,cin=cin,cout=cout,c=min(cmax,cin,cout),missing=missing,
                bound=('machine' if min(cmax,cin,cout)>=cmax-1e-6 else ('input-inserter' if cin<=cout else 'output-inserter')),
                product=pn,pa=pa,ings=ings,nin=len(ins_in),nout=len(ins_out))
def build(E,items):
    machines=[e for e in E if e['type']=='assembling-machine']
    boxes=[(m,tiles_of(m)) for m in machines]
    def inside(px,py):
        for m,(x0,y0,x1,y1) in boxes:
            if x0<=px<x1 and y0<=py<y1: return m
    ins_in=collections.defaultdict(list); ins_out=collections.defaultdict(list)
    for e in E:
        if e['type']!='inserter': continue
        px,py=map(float,e['pu'].split(',')); dx,dy=map(float,e['dr'].split(','))
        md=inside(dx,dy); mp=inside(px,py)
        if md: ins_in[md['un']].append(e)
        if mp: ins_out[mp['un']].append(e)
    return machines,ins_in,ins_out
