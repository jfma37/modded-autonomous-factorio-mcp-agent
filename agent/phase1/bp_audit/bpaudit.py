"""Static audit of every blueprint in a book (components, smelting, chemicals, power): inserters that pick or drop on nothing,
products dropped onto input belts (they clog them), machines with no output or missing inputs,
output belts filled on one lane only, side-loads.
usage: python bpaudit.py [book.txt]"""
import sys,json,math,collections,pathlib
ROOT=pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT/'agent')); sys.path.insert(0,str(ROOT/'agent'/'phase1'/'ratio_audit'))
from tesi import blueprint as B
D={0:(0,-1),4:(1,0),8:(0,1),12:(-1,0)}
SIZE={'bob-electronics-machine-3':(2,2),'bob-assembling-machine-6':(3,3)}
_P=json.load(open(ROOT/'agent'/'phase1'/'bp_audit'/'protos.json'))
SIZE.update({k:tuple(v) for k,v in _P['size'].items()}); MACH=set(_P['machine_types'])|{'bob-electronics-machine-3','bob-assembling-machine-6'}
RECIPES=json.load(open(ROOT/'agent'/'phase1'/'bp_audit'/'recipes.json')) if (ROOT/'agent'/'phase1'/'bp_audit'/'recipes.json').exists() else {}
def ins_vectors(e):
    d=e.get('direction',0); reach=2 if e['name'].startswith('long') else 1
    x,y=e['position']['x'],e['position']['y']
    pu=e.get('pickup_position'); dr=e.get('drop_position')
    pu=(x+pu[0],y+pu[1]) if pu else (x+D[d][0]*reach,y+D[d][1]*reach)
    dr=(x+dr[0],y+dr[1]) if dr else (x-D[d][0]*(reach+0.2),y-D[d][1]*(reach+0.2))
    return pu,dr
def to_model(ents):
    out=[]
    for e in ents:
        n=e['name']; x,y=e['position']['x'],e['position']['y']; d=e.get('direction',0)
        if 'splitter' in n: t='splitter'
        elif 'underground' in n: t='underground-belt'
        elif 'transport-belt' in n: t='transport-belt'
        elif 'inserter' in n: t='inserter'
        elif n in MACH: t='assembling-machine'
        elif n in SIZE: t='box'
        elif 'pipe' in n: t='pipe'
        else: t='other'
        m=dict(name=n,type=t,x=x,y=y,dir=d,x2=e.get('type',''),rec=e.get('recipe',''),un=e['entity_number'],pu='',dr='')
        if t=='inserter':
            pu,dr=ins_vectors(e); m['pu']='%s,%s'%pu; m['dr']='%s,%s'%dr
        out.append(m)
    return out
def tiles(m):
    if m['type'] in ('assembling-machine','box'):
        w,h=SIZE[m['name']]
        if m['dir'] in (4,12): w,h=h,w
        x0=m['x']-w/2; y0=m['y']-h/2
        return [(math.floor(x0+0.01)+i,math.floor(y0+0.01)+j) for i in range(w) for j in range(h)]
    if m['type']=='splitter':
        if m['dir'] in (0,8): return [(math.floor(m['x']-0.5),math.floor(m['y'])),(math.floor(m['x']+0.5),math.floor(m['y']))]
        return [(math.floor(m['x']),math.floor(m['y']-0.5)),(math.floor(m['x']),math.floor(m['y']+0.5))]
    return [(math.floor(m['x']),math.floor(m['y']))]
def audit(bp,recipe):
    from belts import Net
    E=to_model(bp.get('entities',[]))
    occ={}
    for m in E:
        for t in tiles(m): occ[t]=m
    net=Net(E)
    xs=[t[0] for t in occ]; ys=[t[1] for t in occ]; box=(min(xs),min(ys),max(xs),max(ys))
    machines=[m for m in E if m['type']=='assembling-machine']
    ins=[m for m in E if m['type']=='inserter']
    issues=[]
    role={}
    mi=collections.defaultdict(list); mo=collections.defaultdict(list)
    for e in ins:
        pt=tuple(math.floor(float(v)) for v in e['pu'].split(',')); dt=tuple(math.floor(float(v)) for v in e['dr'].split(','))
        P=occ.get(pt); Dd=occ.get(dt)
        if P is None: issues.append(('pickup on nothing',e['name'],e['x'],e['y'],pt))
        if Dd is None: issues.append(('drop on nothing',e['name'],e['x'],e['y'],dt))
        if P is not None and P['type']=='assembling-machine' and Dd is not None and Dd['type'] in ('transport-belt','underground-belt','splitter'):
            mo[P['un']].append((e,dt)); role[e['un']]='out'
        elif Dd is not None and Dd['type']=='assembling-machine' and P is not None and P['type'] in ('transport-belt','underground-belt','splitter'):
            mi[Dd['un']].append((e,pt)); role[e['un']]='in'
        elif Dd is not None and Dd['type']=='assembling-machine' and P is not None and P['type']=='box':
            mi[Dd['un']].append((e,pt)); role[e['un']]='in'
        elif P is not None and Dd is not None: issues.append(('inserter between %s and %s'%(P['type'],Dd['type']),e['name'],e['x'],e['y']))
    # downstream walk on tiles
    succ=collections.defaultdict(set)
    for (u,l),vs in net.out.items():
        for (v,l2) in vs:
            uu=u if isinstance(u[0],int) else (u[1] if u[0]=='O' else None)
            vv=v if isinstance(v[0],int) else (v[1] if v[0]=='O' else None)
            if isinstance(u[0],str) and u[0]=='S': uu=('S',u[1])
            if isinstance(v[0],str) and v[0]=='S': vv=('S',v[1])
            succ[u].add(v)
    def downstream(t):
        seen={t}; q=[t]; ends=[]
        while q:
            u=q.pop()
            nx=succ.get(u,set())
            real=[v for v in nx]
            if not real and isinstance(u[0],int): ends.append(u)
            for v in real:
                if v not in seen: seen.add(v); q.append(v)
        return set(x for x in seen if isinstance(x[0],int)),ends
    # which machines pick from which tiles
    pick=collections.defaultdict(list)
    for mu,lst in mi.items():
        for e,pt in lst: pick[pt].append(mu)
    byun={m['un']:m for m in machines}
    for m in machines:
        r=m['rec']
        if m['name']=='bob-boiler-5' or 'boiler' in m['name']:
            if not mi[m['un']]: issues.append(('boiler with no fuel inserter',m['name'],m['x'],m['y']))
            continue
        if not r:
            if m['name']!='flare-stack': issues.append(('machine without recipe',m['name'],m['x'],m['y']))
            continue
        rr=recipe(r)
        if not mo[m['un']] and (rr is None or (len(rr)>2 and rr[2]) or (len(rr)==2 and rr[0])): issues.append(('machine with no output inserter',r,m['x'],m['y']))
        if not mi[m['un']] and (rr is None or rr[1]): issues.append(('machine with no input inserter',r,m['x'],m['y']))
        prod=recipe(r)[0] if recipe(r) else None
        for e,dt in mo[m['un']]:
            seen,ends=downstream(dt)
            bad=set()
            for t in seen:
                for mu in pick.get(t,[]):
                    r2=byun[mu]['rec']; ings=recipe(r2)[1] if recipe(r2) else []
                    if prod and prod not in ings: bad.add((r2,byun[mu]['x'],byun[mu]['y']))
            inner=[t for t in ends if box[0]<t[0]<box[2] and box[1]<t[1]<box[3]]
            if bad: issues.append(('product dropped onto an input belt of other machines',r,m['x'],m['y'],'inserter',e['x'],e['y'],'reaches',sorted(bad)[:3]))
    # output belt lanes: per output belt end, lanes used by drops
    lanes=collections.defaultdict(lambda:[0,0])
    for mu,lst in mo.items():
        for e,dt in lst:
            dx,dy=map(float,e['dr'].split(','))
            ln=net.lane_of_drop(dt,dx,dy)
            seen,ends=downstream(dt)
            for t in ends: 
                if ln is not None: lanes[t][ln]+=1
    for t,(a,b) in lanes.items():
        if a+b>=3 and min(a,b)==0: issues.append(('output belt filled on one lane only',t,'drops',a+b))
    # side-loads
    for t,n in net.belt.items():
        if n['kind']=='ug' and n['ug']=='input': continue
        d=n['dir']; b=(t[0]+D[d][0],t[1]+D[d][1]); nb=net.belt.get(b)
        if not nb or nb['kind']=='split' or (nb['kind']=='ug' and nb['ug']=='output'): continue
        if (nb['dir']-d)%16 in (4,12):
            if nb['kind']=='belt' and not net.feeds_from_behind(b) and len(net.side_feeders(b))==1: continue
            issues.append(('side-load',t,'->',b))
    return issues,dict(machines=len(machines),inserters=len(ins),box=box)
def recipe(r):
    if r in RECIPES: return RECIPES[r]
    return None
if __name__=='__main__':
    f=sys.argv[1] if len(sys.argv)>1 else str(ROOT/'blueprints'/'components'/'components automation blueprint book.txt')
    d=B.decode(open(f,encoding='utf-8').read().strip())
    bk=d['blueprint_book'] if 'blueprint_book' in d else {'blueprints':[d]}
    res={}
    for b in bk['blueprints']:
        bp=b['blueprint']; iss,info=audit(bp,recipe)
        res[bp['label']]=dict(info=info,issues=[[str(x) for x in i] for i in iss])
        print('==',bp['label'],info,len(iss),'issues')
        for i in iss: print('   ',*i)
    json.dump(res,open(pathlib.Path(__file__).parent/('audit_result_%s.json'%pathlib.Path(f).stem.split()[0 if 'components' in f else -3 if 'book' in f else 0]),'w'),indent=1)
