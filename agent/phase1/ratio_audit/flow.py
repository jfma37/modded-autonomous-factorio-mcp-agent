import sys,math,collections,json; sys.path.insert(0,'.')
from model import *
from belts import Net,LANE_CAP
E=load(); items=samples(E=E)
net=Net(E)
machines,ii,io=build(E,items)
byun={m['un']:m for m in machines}
need={}
for l in open('need.txt'): k,v=l.split(); need[k]=float(v)
# consumption per item per consumer recipe at need
import importlib
def maxflow_nodes(cap_node,edges,S,T):
    # node-capacitated graph -> split nodes; Dinic-lite (BFS augment)
    G=collections.defaultdict(dict)
    def add(u,v,c):
        G[u][v]=G[u].get(v,0)+c; G[v].setdefault(u,0)
    for n,c in cap_node.items(): add(('in',n),('out',n),c)
    for u,v in edges: add(('out',u),('in',v),1e9)
    for s,c in S: add('SRC',('in',s),c)
    for t,c in T: add(('out',t),'SNK',c)
    flow=0
    while True:
        par={'SRC':None}; q=collections.deque(['SRC'])
        while q and 'SNK' not in par:
            u=q.popleft()
            for v,c in G[u].items():
                if c>1e-9 and v not in par: par[v]=u; q.append(v)
        if 'SNK' not in par: break
        v='SNK'; aug=1e18
        while par[v] is not None: aug=min(aug,G[par[v]][v]); v=par[v]
        v='SNK'
        while par[v] is not None: u=par[v]; G[u][v]-=aug; G[v][u]+=aug; v=u
        flow+=aug
    # residual reachability for min cut
    seen={'SRC'}; q=collections.deque(['SRC'])
    while q:
        u=q.popleft()
        for v,c in G[u].items():
            if c>1e-9 and v not in seen: seen.add(v); q.append(v)
    return flow,G,seen
def item_flow(item,prod_scale=1.0,verbose=True,upgrade=None,hand=8):
    """producers: machines making item (cap=min(machine,out-inserter)); consumers: machines using item, demand=need share."""
    S=[];T=[];cap={}
    nodes=set()
    for u,lst in net.out.items():
        nodes.add(u)
        for v in lst: nodes.add(v)
    for n in nodes: cap[n]=LANE_CAP if not (isinstance(n[0],tuple) and n[0][0]=='S') else 2*LANE_CAP
    edges=[(u,v) for u,lst in net.out.items() for v in lst]
    prodm=[m for m in machines if m['rec'] and recipe(m['rec'])[3][0]==item]
    consm=[m for m in machines if m['rec'] and any(i==item for i,a in recipe(m['rec'])[1])]
    # demand per consumer machine: need of its product * amount / product amount / n machines of that recipe
    nrec=collections.Counter(m['rec'] for m in machines if m['rec'])
    tot_prod=0
    for m in prodm:
        c=machine_cap(m,ii[m['un']],io[m['un']],items,hand,upgrade)
        r=min(c['cmax'],c['cin'],c['cout'])*c['pa']*prod_scale; tot_prod+=r
        outs=io[m['un']]
        for e in outs:
            dx,dy=map(float,e['dr'].split(',')); t=(math.floor(dx),math.floor(dy))
            ln=net.lane_of_drop(t,dx,dy)
            if ln is None: continue
            S.append(('P%d'%m['un'],r/len(outs),(t,ln)))
    tot_dem=0
    for m in consm:
        t_,ings,flu,(pn,pa)=recipe(m['rec']); a=dict(ings)[item]
        dem=need.get(pn,0)/pa*a/nrec[m['rec']]; tot_dem+=dem
        for e in ii[m['un']]:
            if item not in items.get(e['un'],set()): continue
            px,py=map(float,e['pu'].split(',')); t=(math.floor(px),math.floor(py))
            if t not in net.belt: continue
            T.append(('C%d'%m['un'],dem,[(t,0),(t,1)]))
    # build source/sink super nodes per machine
    capn=dict(cap); edges2=list(edges); SS=[];TT=[]
    for name,r,node in S:
        capn[name]=capn.get(name,0)+r; edges2.append((name,node))
    for name in set(s[0] for s in S): SS.append((name,capn[name]))
    for name,dem,nds in T:
        capn[name]=dem
        for nd in nds: edges2.append((nd,name))
    for name in set(t[0] for t in T): TT.append((name,capn[name]))
    f,G,seen=maxflow_nodes(capn,edges2,SS,TT)
    # per consumer recipe delivered
    got=collections.Counter(); want=collections.Counter()
    for name,dem,nds in T:
        m=byun[int(name[1:])]
        if (('out',name),'SNK') in [(k,'SNK') for k in G if 'SNK' in G[k]]: pass
    for name,c in TT:
        m=byun[int(name[1:])]; want[m['rec']]+=c
        got[m['rec']]+=G['SNK'].get(('out',name),0)
    # min cut belt nodes
    cut=[n for n in capn if ('in',n) in seen and ('out',n) not in seen]
    if verbose:
        print('== %s: producers cap %.1f, need %.1f, network delivers %.1f'%(item,tot_prod,tot_dem,f))
        for k in want: print('    %-32s %6.1f of %6.1f'%(k,got[k],want[k]))
        cb=[n for n in cut if not isinstance(n,str)]
        cs=[n for n in cut if isinstance(n,str)]
        print('    cut: %d belt lanes %s ; %d producer/consumer nodes'%(len(cb),sorted(set(x[0] for x in cb if isinstance(x[0][0],int)))[:12],len(cs)))
    return f,tot_prod,tot_dem,got,want,cut
if __name__=='__main__':
    its=sys.argv[1:] or ['copper-cable','bob-tinned-copper-cable']
    for it in its: item_flow(it)
