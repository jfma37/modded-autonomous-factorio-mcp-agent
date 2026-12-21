"""Write corrected copies of the two intermediate products books (smelting, chemicals); the originals are not touched.
Fixes (milestone 93, rows L1, L2 and L4 of analysis/blueprint-modifications-2026-12-11.md):
 L1 copper plates-oxide and L2 sodium bicarbonate and ammonium chloride: every output belt was filled on one lane
    only; every second output inserter of a belt now drops on the other lane (same rule as the component book fix).
 L4 steel plates: one furnace with one output inserter, so one lane; a second fast inserter one tile below the
    first drops on the other lane of the same belt.
usage: python bookfix_ic.py   (prints the change log and the re-audit, writes the two (fixed) books)"""
import sys,json,copy,pathlib
sys.path.insert(0,'.')
import bpaudit as A
from tesi import blueprint as B
import lanecheck
ROOT=pathlib.Path(__file__).resolve().parents[3]
D=ROOT/'blueprints'/'intermediates'
BOOKS=['intermediate products smelting blueprint book','intermediate products chemicals blueprint book']
def _steel_unused(bp,log):
    if bp['label']!='bobs steel plates': return
    ents=bp['entities']; nxt=max(e['entity_number'] for e in ents)+1
    first=[e for e in ents if e['name']=='fast-inserter' and abs(e['position']['x']-127.5)<.01 and abs(e['position']['y']-290.5)<.01]
    assert len(first)==1 and not [e for e in ents if abs(e['position']['x']-127.5)<.01 and abs(e['position']['y']-291.5)<.01]
    ents.append({'entity_number':nxt,'name':'fast-inserter','position':{'x':127.5,'y':291.5},'direction':4,'drop_position':[-0.8,0]})
    log.append((bp['label'],'added a second output fast inserter at (127.5,291.5), pickup the furnace, drop (126.7,291.5): the east lane of the output belt x 126, while the first inserter drops on the west lane'))
from belts import Net
import math
def lanes(bp,log):
    # group drops by output belt up to the first splitter (lanecheck.lines), not by the final end: the 4 oxide and
    # bicarbonate belts merge in sorting splitters, so grouped by end they look like they use both lanes
    L=lanecheck.lines(bp); E=A.to_model(bp['entities']); net=Net(E); n=0
    for t,v in L.items():
        if min(v['l'])>0 or len(v['drops'])<2: continue
        ds=sorted(v['drops'],key=lambda d:(d[1],d[0]))
        for i,(x,y,ln) in enumerate(ds):
            if i%2==0: continue
            e=[e for e in bp['entities'] if 'inserter' in e['name'] and abs(e['position']['x']-x)<.01 and abs(e['position']['y']-y)<.01]
            assert len(e)==1; e=e[0]
            m=[m for m in E if m['type']=='inserter' and abs(m['x']-x)<.01 and abs(m['y']-y)<.01][0]
            dx,dy=map(float,m['dr'].split(',')); dt=(math.floor(dx),math.floor(dy))
            if net.belt[dt]['dir'] in (4,12): dy=2*(dt[1]+0.5)-dy
            else: dx=2*(dt[0]+0.5)-dx
            e['drop_position']=[round(dx-x,8),round(dy-y,8)]; n+=1
    if n: log.append((bp['label'],'%d output inserters (every second one along each output belt) now drop on the other lane, so each of the %d output belts is filled on both lanes'%(n,sum(1 for v in L.values() if min(v['l'])==0))))
def second_output(bp,log):
    '''L4: a line fed by a single output inserter gets a second one beside it (same machine, same belt line), dropping
    on the other lane. If the tile in front of the new inserter has no belt and lies right behind the first belt tile
    of the line, one belt tile is added there, facing the same way, so the new drop lands on the line.'''
    L=lanecheck.lines(bp); E=A.to_model(bp['entities']); net=Net(E); occ={}
    for m in E:
        for tt in A.tiles(m): occ[tt]=m
    nxt=max(e['entity_number'] for e in bp['entities'])+1
    for t,v in L.items():
        if min(v['l'])>0 or len(v['drops'])!=1: continue
        x,y,ln=v['drops'][0]
        e=[e for e in bp['entities'] if 'inserter' in e['name'] and abs(e['position']['x']-x)<.01 and abs(e['position']['y']-y)<.01][0]
        m=[m for m in E if m['type']=='inserter' and abs(m['x']-x)<.01 and abs(m['y']-y)<.01][0]
        px,py=map(float,m['pu'].split(',')); dx,dy=map(float,m['dr'].split(','))
        pt=(math.floor(px),math.floor(py)); dt=(math.floor(dx),math.floor(dy)); d=e.get('direction',0)
        offs=[(-1,0),(1,0)] if d in (0,8) else [(0,-1),(0,1)]
        offs.sort(key=lambda o:(dt[0]+o[0],dt[1]+o[1]) not in net.belt)   # prefer a spot whose drop tile is already a belt
        done=False
        for ox,oy in offs:
            c=(math.floor(x)+ox,math.floor(y)+oy); p2=(pt[0]+ox,pt[1]+oy); d2=(dt[0]+ox,dt[1]+oy)
            if c in occ or occ.get(p2) is not occ.get(pt): continue
            add_belt=None
            if d2 in net.belt: bdir=net.belt[d2]['dir']
            elif d2 not in occ and net.belt.get(dt,{}).get('kind')=='belt':
                bdir=net.belt[dt]['dir']; V={0:(0,-1),4:(1,0),8:(0,1),12:(-1,0)}[bdir]
                if (d2[0]+V[0],d2[1]+V[1])!=dt or net.feeds_from_behind(dt): continue
                add_belt={'entity_number':nxt,'name':'bob-ultimate-transport-belt','position':{'x':d2[0]+0.5,'y':d2[1]+0.5},'direction':bdir}; nxt+=1
            else: continue
            nx,ny=dx+ox,dy+oy
            if bdir in (4,12): ny=2*(d2[1]+0.5)-ny
            else: nx=2*(d2[0]+0.5)-nx
            ins={'entity_number':nxt,'name':e['name'],'position':{'x':x+ox,'y':y+oy},'direction':d,'drop_position':[round(nx-x-ox,8),round(ny-y-oy,8)]}; nxt+=1
            if 'pickup_position' in e: ins['pickup_position']=list(e['pickup_position']) if isinstance(e['pickup_position'],list) else e['pickup_position']
            if add_belt: bp['entities'].append(add_belt)
            bp['entities'].append(ins); done=True
            log.append((bp['label'],'added a second output %s at (%s,%s) dropping at (%.2f,%.2f), the other lane of the same output belt%s'%(e['name'],x+ox,y+oy,nx,ny,', plus one belt tile at (%s,%s) facing the line, so the drop lands on it'%(d2[0]+0.5,d2[1]+0.5) if add_belt else '')))
            break
        if not done: log.append((bp['label'],'NO free tile for a second output inserter'))
def main():
    out={}
    for name in BOOKS:
        src=D/(name+'.txt'); dst=D/(name+' (fixed).txt')
        bk=B.decode(open(src,encoding='utf-8').read().strip()); fixed=copy.deepcopy(bk); log=[]
        for b in fixed['blueprint_book']['blueprints']:
            lanes(b['blueprint'],log); second_output(b['blueprint'],log)
        fixed['blueprint_book']['description']=(bk['blueprint_book'].get('description','')+' (fixed copy: see CHANGELOG-fixed-intermediates.md)').strip()
        s=B.encode(fixed); assert B.decode(s)==fixed
        before={};after={}
        for b0,b1 in zip(bk['blueprint_book']['blueprints'],fixed['blueprint_book']['blueprints']):
            lab=b1['blueprint']['label']
            before[lab]=len(A.audit(b0['blueprint'],A.recipe)[0]); after[lab]=A.audit(b1['blueprint'],A.recipe)[0]
            L=lanecheck.lines(b1['blueprint']); one=[(t,v['l']) for t,v in L.items() if min(v['l'])==0]
            if one: after[lab]=after[lab]+['one lane only: %s'%one]
            n0=len(b0['blueprint']['entities']); n1=len(b1['blueprint']['entities'])
            if n0!=n1: log.append((lab,'entities %d -> %d'%(n0,n1)))
        open(dst,'w',encoding='utf-8').write(s)
        out[name]=dict(log=log,issues_before=before,issues_after={k:v for k,v in after.items() if v})
    return out
if __name__=='__main__':
    out=main()
    for n,v in out.items():
        print('==',n)
        for l in v['log']: print('  ',*l,sep=' | ')
        print('   audit issues before (count per blueprint, non-zero):',{k:c for k,c in v['issues_before'].items() if c})
        print('   left after:',v['issues_after'] or 'none')
    json.dump(out,open(pathlib.Path(__file__).parent/'bookfix_ic_result.json','w'),indent=1,default=str)
