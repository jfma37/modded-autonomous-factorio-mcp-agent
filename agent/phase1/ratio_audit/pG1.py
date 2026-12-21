"""Milestone 91 step 1, green circuit chain:
- the 8 BEC input inserters of the electronic circuit board machines (x 457..467, rows 239/247): fast -> express (they capped a machine at 3.44 of 4 boards/s);
- the two BEC lines x453 (row 236) and x454/x455 (row 244 and the advanced circuit board rows) joined by a splitter at (453..454,232)."""
import sys,math; sys.path.insert(0,'.')
import model
from patch import *
from pBAL import at,BL
UP={'fast-inserter':'bob-express-inserter','long-fast-inserter':'long-bob-express-inserter'}
def upgrade(E,pred):
    it=model.samples(E=E); machines,ii,io=model.build(E,it)
    rm=[];new=[]
    for m in machines:
        for e,role in [(x,'in') for x in ii[m['un']]]+[(x,'out') for x in io[m['un']]]:
            if e['name'] in UP and pred(m,e,role,it.get(e['un'],set())):
                rm.append(e['un']); px,py=e['pu'].split(','); dx,dy=e['dr'].split(',')
                new.append(ins(UP[e['name']],e['x'],e['y'],(px,py),(dx,dy),e['dir']))
    return rm,new
def build(E):
    rm,new=upgrade(E,lambda m,e,role,its: m['rec']=='cp-electronic-circuit-board' and role=='in' and 'bob-basic-electronic-components' in its)
    for t in ((453,232),(454,232),(453,234)): rm.append(at(E,t,BL))
    new+=[splitter(453,232,'S'),belt(453,233,'S'),belt(453,234,'S')]
    return rm,new
if __name__=='__main__':
    import collections
    from pBAL import check_existing_inserters
    E=model.load(); rm,new=build(E); E2=apply(E,rm,new)
    print(len(rm),collections.Counter(e['name'] for e in new),validate(E2,new),[b for b in check_existing_inserters(E2) if b not in check_existing_inserters(E)])
