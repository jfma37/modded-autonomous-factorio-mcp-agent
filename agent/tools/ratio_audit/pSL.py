"""Replace side-load merges of a second producer belt onto a trunk with splitter merges.
Option A: splitter on (src,dst) when the branch already runs parallel into src.
Option B: splitter one tile downstream on (src+f,dst+f); src turns to run parallel."""
import sys,math,json; sys.path.insert(0,'.')
from patch import *
from belts import Net,D
BELTLIKE=('transport-belt','underground-belt','splitter')
def plan(E,events,verbose=True):
    net=Net(E); occ={}
    for e in E:
        for t in tiles(e): occ[t]=e
    rm=[];new=[];done=[];skipped=[]
    def isbeltlike(t): return t in occ and occ[t]['type'] in BELTLIKE
    for ev in events:
        src,dst=tuple(ev['src']),tuple(ev['dst'])
        nb=net.belt[dst]; db=nb['dir']; f=D[db]
        ns=net.belt[src]
        # feeder of src
        feeders=[a for a,n in net.belt.items() if n['kind']!='split' and not (n['kind']=='ug' and n['ug']=='input') and (a[0]+D[n['dir']][0],a[1]+D[n['dir']][1])==src]
        back=(src[0]-f[0],src[1]-f[1])
        pair=lambda a,b: (min(a[0],b[0]),min(a[1],b[1]))
        A_ok=(ns['kind']=='belt' and back in feeders and net.belt[back]['dir']==db and not isbeltlike((src[0]+f[0],src[1]+f[1])))
        if A_ok:
            rm+= [occ[src]['un'],occ[dst]['un']]
            tx,ty=pair(src,dst); new.append(splitter(tx,ty,db)); done.append((src,dst,'A')); continue
        s1=(src[0]+f[0],src[1]+f[1]); d1=(dst[0]+f[0],dst[1]+f[1]); s2=(s1[0]+f[0],s1[1]+f[1]); d2=(d1[0]+f[0],d1[1]+f[1])
        fwd=(src[0]+f[0],src[1]+f[1])
        B_ok=(ns['kind']=='belt' and s1 not in occ and d1 in net.belt and net.belt[d1]['kind']=='belt' and net.belt[d1]['dir']==db
              and not isbeltlike(s2) and d2 in net.belt and net.belt[d2]['dir']==db and not (net.belt[d2]['kind']=='ug' and net.belt[d2]['ug']=='output')
              and not any(a==(src[0]+f[0],src[1]+f[1]) for a in feeders))
        if B_ok:
            rm+= [occ[src]['un'],occ[d1]['un']]
            new.append(belt(src[0],src[1],db))
            tx,ty=pair(s1,d1); new.append(splitter(tx,ty,db)); done.append((src,dst,'B')); continue
        skipped.append((src,dst,dict(kind=ns['kind'],feeders=feeders,s1=occ.get(s1,{}).get('name'),d1=net.belt.get(d1,{}).get('kind'),s2=occ.get(s2,{}).get('name'))))
    if verbose:
        for d in done: print('ok',d)
        for s in skipped: print('SKIP',s)
    return rm,new,done,skipped
SEL=None
def build(E):
    ev=json.load(open('sideloads.json'))
    ev=[e for e in ev if e['behind']]
    if SEL: ev=[e for e in ev if tuple(e['dst']) in SEL]
    rm,new,done,sk=plan(E,ev,verbose=False)
    return rm,new
if __name__=='__main__':
    import model
    E=model.load()
    ev=[e for e in json.load(open('sideloads.json')) if e['behind']]
    rm,new,done,sk=plan(E,ev)
    print(len(done),'planned',len(sk),'skipped; errors:',validate(apply(E,rm,new),new))
