"""Lane use of every output belt in a book: which output belts get products on one lane only.
usage: python lanecheck.py book.txt [more books]"""
import sys,json,math,collections,pathlib
import bpaudit as A
from belts import Net
from tesi import blueprint as B
PR=json.load(open(pathlib.Path(__file__).parent/'protos_rates.json')) if (pathlib.Path(__file__).parent/'protos_rates.json').exists() else {}
D=A.D
def lines(bp):
    E=A.to_model(bp.get('entities',[])); occ={}
    for m in E:
        for t in A.tiles(m): occ[t]=m
    net=Net(E); out=collections.defaultdict(lambda:dict(l=[0,0],items=collections.Counter(),rate=[0.0,0.0],drops=[]))
    def stop(t):
        seen=set()
        while t in net.belt and t not in seen:
            seen.add(t); n=net.belt[t]
            if n['kind']=='split': return t
            d=n['dir']; nx=(t[0]+D[d][0],t[1]+D[d][1])
            if n['kind']=='ug' and n['ug']=='input':
                for k in range(1,25):
                    c=(t[0]+D[d][0]*k,t[1]+D[d][1]*k); nc=net.belt.get(c)
                    if nc and nc['kind']=='ug' and nc['ug']=='output' and nc['dir']==d: nx=(c[0]+D[d][0],c[1]+D[d][1]); break
            nn=net.belt.get(nx)
            if not nn: return t
            if nn['kind']=='belt' and (nn['dir']-d)%16 in (4,12) and (net.feeds_from_behind(nx) or len(net.side_feeders(nx))>1): return t
            t=nx
        return t
    for e in [m for m in E if m['type']=='inserter']:
        pt=tuple(math.floor(float(v)) for v in e['pu'].split(',')); dt=tuple(math.floor(float(v)) for v in e['dr'].split(','))
        P=occ.get(pt); Dd=occ.get(dt)
        if P is None or Dd is None or P['type']!='assembling-machine' or dt not in net.belt: continue
        dx,dy=map(float,e['dr'].split(',')); ln=net.lane_of_drop(dt,dx,dy)
        if ln is None: continue
        r=P['rec']; rr=A.recipe(r); prods=(rr[2] if rr and len(rr)>2 else [rr[0]]) if rr else ['?']
        L=out[stop(dt)]; L['l'][ln]+=1; L['drops'].append((e['x'],e['y'],ln))
        for p in prods: L['items'][p]+=1
    return out
if __name__=='__main__':
    res={}
    for f in sys.argv[1:]:
        d=B.decode(open(f,encoding='utf-8').read().strip())
        bk=d['blueprint_book']['blueprints'] if 'blueprint_book' in d else [d]
        for b in bk:
            bp=b['blueprint']; L=lines(bp); bad=[(t,v) for t,v in L.items() if min(v['l'])==0]
            res[bp['label']]=dict(lines=len(L),one_lane=[dict(end=t,lanes=v['l'],items=dict(v['items'])) for t,v in bad])
            print('== %-55s output belts %3d, one lane only %3d'%(bp['label'],len(L),len(bad)))
            for t,v in bad: print('     end %-14s lanes %-8s %s'%(t,v['l'],dict(v['items'])))
    json.dump(res,open(pathlib.Path(__file__).parent/'lanecheck_result.json','w'),indent=1,default=str)
