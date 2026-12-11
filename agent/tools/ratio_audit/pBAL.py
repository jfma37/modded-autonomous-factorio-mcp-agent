"""Milestone 90: every lane merge in the component area replaced by splitter balancing.
- 4 lane doublers (milestone 86) removed: the producer belts now fill both lanes (milestone 87).
- 19 side-loads of a second producer belt onto a trunk -> splitter merges (pSL, options A/B).
- IE x372/x373/x374 into x375, wafer x317 into x318, BEC x365 into x369, EC x377 into row 71: hand-made splitter merges."""
import sys,math,json; sys.path.insert(0,'.')
from patch import *
import pSL
def at(E,t,types=None):
    out=[]
    for e in E:
        if types and e['type'] not in types: continue
        if t in tiles(e): out.append(e['un'])
    assert len(out)==1,(t,out)
    return out[0]
BL=('transport-belt','underground-belt','splitter')
def build(E):
    rm=[];new=[]
    def R(*ts):
        for t in ts: rm.append(at(E,t,BL))
    # --- lane doublers
    R((306,-1),(305,0),(303,0),(302,0),(302,-1),(303,-1)); new+= [belt(306,-1,'W'),belt(305,-1,'W')]; R((305,-1))
    R((307,7),(306,6),(304,6),(303,6),(303,7),(304,7)); new+= [belt(307,7,'W'),belt(306,7,'W')]; R((306,7))
    R((308,18),(309,19),(309,21),(309,22),(308,22),(308,21)); new+= [belt(308,18,'S'),belt(308,19,'S')]; R((308,19))
    R((308,40),(309,41),(311,41),(312,41),(312,40),(311,40)); new+= [belt(308,40,'E'),belt(309,40,'E')]; R((309,40))
    # --- IE: x374 at row 111 (option A), x373 and x372 shift east and merge with splitters at rows 115 and 119
    R((374,111),(375,111)); new.append(splitter(374,111,'S'))
    R((373,114),(373,115),(374,115),(375,115),(376,115),(377,115),(377,116),(376,116))
    new+= [belt(373,114,'E'),belt(374,114,'S'),splitter(374,115,'S')]
    R((372,118),(372,119),(373,119),(374,119),(375,119),(376,119),(377,119),(377,120),(376,120))
    new+= [belt(372,118,'E'),belt(373,118,'E'),belt(374,118,'S'),splitter(374,119,'S')]
    # --- wafer x317 into x318 at row 128
    R((317,128),(318,128),(319,128),(320,128),(320,129),(319,129)); new.append(splitter(317,128,'S'))
    # --- BEC x365 into x369: x367 dips under row 13, splitter at row 14
    R((366,13),(367,13),(368,13),(367,12),(367,14),(369,14))
    new+= [belt(366,13,'E'),belt(367,13,'E'),belt(368,13,'S'),ug(367,12,'S','input'),ug(367,14,'S','output'),splitter(368,14,'S')]
    # --- EC x377 branch: surface belt down to row 70, splitter on row 70/71 at x 378
    R((377,62),(377,72),(377,73),(376,73),(376,72),(378,71))
    new+= [belt(377,y,'S') for y in range(62,70)]+[belt(377,70,'E'),splitter(378,70,'E')]
    # --- generic merges
    skip={(375,116),(375,120),(318,129),(375,111)}
    ev=[e for e in json.load(open('sideloads.json')) if e['behind'] and tuple(e['dst']) not in skip]
    r2,n2,done,sk=pSL.plan(E,ev,verbose=False)
    rm+=r2; new+=n2
    return rm,new
def check_existing_inserters(E2):
    occ={}
    for e in E2:
        for t in tiles(e): occ[t]=e
    bad=[]
    for e in E2:
        if e['type']!='inserter': continue
        for k in ('pu','dr'):
            if not e[k]: continue
            px,py=map(float,e[k].split(',')); t=(math.floor(px),math.floor(py))
            if t not in occ: bad.append((e['x'],e['y'],k,t))
    return bad
if __name__=='__main__':
    import model,collections
    E=model.load(); rm,new=build(E)
    assert len(rm)==len(set(rm)),collections.Counter(rm).most_common(3)
    E2=apply(E,rm,new)
    print('remove',len(rm),'add',len(new),collections.Counter(e['type'] for e in new))
    print('validate',validate(E2,new))
    before=check_existing_inserters(E); after=check_existing_inserters(E2)
    print('inserters losing their pickup/drop:',[b for b in after if b not in before])
