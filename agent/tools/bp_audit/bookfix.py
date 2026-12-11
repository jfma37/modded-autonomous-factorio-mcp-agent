"""Write a corrected copy of the component book (the original is not touched) and list every change.
Fixes: (1) electronic circuit board: missing belt tile (160,43) in the top BEC input row (2 machines got nothing);
(2) advanced processing board: the middle machine's output inserter dropped boards onto an input belt (row 43/54),
    and the third machine dropped onto a one-tile stub that side-loads the output row: both now drop on the output row, stubs removed;
(3) producer output belts filled on one lane only: every second output inserter of a belt drops on the other lane;
(4) milestone 93: lines with a single output inserter get a second one on the other lane (gilded wires, phenolic, fibreglass,
    module case, robot brain 4), and the wooden board's two drops use both lanes."""
import sys,json,math,collections,copy,pathlib
sys.path.insert(0,'.')
import bpaudit as A
from tesi import blueprint as B
ROOT=pathlib.Path(__file__).resolve().parents[3]
SRC=ROOT/'blueprints'/'components'/'components automation blueprint book.txt'
DST=ROOT/'blueprints'/'components'/'components automation blueprint book (fixed).txt'
from belts import Net
def fix(bp,log):
    lab=bp['label']; ents=bp['entities']; nxt=max(e['entity_number'] for e in ents)+1
    byp=lambda x,y,name=None:[e for e in ents if abs(e['position']['x']-x)<0.01 and abs(e['position']['y']-y)<0.01 and (name is None or name in e['name'])]
    if lab=='tesi bobs electronic circuit board':
        assert not [e for e in ents if math.floor(e['position']['x'])==160 and math.floor(e['position']['y'])==43]
        ents.append({'entity_number':nxt,'name':'bob-ultimate-transport-belt','position':{'x':160.5,'y':43.5},'direction':4}); nxt+=1
        log.append((lab,'added the missing belt at (160.5,43.5) facing east: the top BEC input row had a gap, so the 3rd and 4th machines of the top row got no basic electronic components'))
    if lab=='tesi bobs advanced processing board':
        for y,stub in ((46.5,43),(57.5,54)):
            for x in (241.5,247.5):
                e=byp(x,y,'inserter'); assert len(e)==1; e=e[0]; old=list(e['drop_position'])
                e['drop_position']=[1.19921875,-3.80078125]
                log.append((lab,'output inserter at (%s,%s): drop %s -> %s, onto the output row %d instead of %s'%(x,y,old,e['drop_position'],stub-1,'the input belt row %d'%stub if x==241.5 else 'a one-tile stub that side-loaded the output row')))
            s=[e for e in ents if 'transport-belt' in e['name'] and math.floor(e['position']['x'])==248 and math.floor(e['position']['y'])==stub]
            assert len(s)==1; ents.remove(s[0]); log.append((lab,'removed the stub belt at (248.5,%s.5)'%stub))
    # (3) lanes: output inserters grouped by output belt end, every second one mirrored to the other lane
    E=A.to_model(ents); occ={}
    for m in E:
        for t in A.tiles(m): occ[t]=m
    net=Net(E); byun={e['entity_number']:e for e in ents}
    succ=collections.defaultdict(set)
    for (u,l),vs in net.out.items():
        for (v,l2) in vs: succ[u].add(v)
    def end_of(t):
        seen={t}; q=[t]; ends=[]
        while q:
            u=q.pop(); nx=succ.get(u,set())
            if not nx and isinstance(u[0],int): ends.append(u)
            for v in nx:
                if v not in seen: seen.add(v); q.append(v)
        return tuple(sorted(ends))
    groups=collections.defaultdict(list)
    for m in E:
        if m['type']!='inserter': continue
        pt=tuple(math.floor(float(v)) for v in m['pu'].split(',')); dt=tuple(math.floor(float(v)) for v in m['dr'].split(','))
        if occ.get(pt,{}).get('type')=='assembling-machine' and dt in net.belt:
            dx,dy=map(float,m['dr'].split(',')); ln=net.lane_of_drop(dt,dx,dy)
            groups[end_of(dt)].append((m,dt,ln))
    nflip=0
    for k,lst in groups.items():
        lanes=collections.Counter(ln for _,_,ln in lst)
        if len(lst)<3 or min(lanes.get(0,0),lanes.get(1,0))>0: continue
        lst.sort(key=lambda z:(z[1][0],z[1][1]))
        for i,(m,dt,ln) in enumerate(lst):
            if i%2==0: continue
            e=byun[m['un']]; dx,dy=map(float,m['dr'].split(','))
            if net.belt[dt]['dir'] in (4,12): dy=2*(dt[1]+0.5)-dy
            else: dx=2*(dt[0]+0.5)-dx
            e['drop_position']=[round(dx-e['position']['x'],8),round(dy-e['position']['y'],8)]
            nflip+=1
    if nflip: log.append((lab,'%d output inserters now drop on the other lane of their output belt, so every output belt is filled on both lanes'%nflip))
def main():
    bk=B.decode(open(SRC).read().strip()); fixed=copy.deepcopy(bk); log=[]
    import bookfix_ic as IC   # milestone 93: lines grouped per output belt (wooden board) and second output inserters (L4)
    for b in fixed['blueprint_book']['blueprints']: fix(b['blueprint'],log); IC.lanes(b['blueprint'],log); IC.second_output(b['blueprint'],log)
    fixed['blueprint_book']['description']=bk['blueprint_book']['description']+' (fixed copy: see CHANGELOG-fixed-book.md)'
    s=B.encode(fixed)
    assert B.decode(s)==fixed
    open(DST,'w').write(s)
    # re-audit
    after={}
    for b in fixed['blueprint_book']['blueprints']:
        iss,info=A.audit(b['blueprint'],A.recipe); after[b['blueprint']['label']]=iss
    return log,after
if __name__=='__main__':
    log,after=main()
    for l in log: print(*l,sep=' | ')
    for k,v in after.items():
        if v: print('LEFT',k,v)
