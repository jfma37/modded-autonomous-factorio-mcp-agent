"""World fix matching the fixed book: the third advanced processing board machine of each row (x 471)
drops straight onto its output row (382/393) instead of a one-tile stub that side-loaded it; stubs removed."""
import sys; sys.path.insert(0,'.')
from patch import *
from pBAL import at,BL
def build(E):
    rm=[];new=[]
    for y,row in ((386.5,382),(397.5,393)):
        e=[e for e in E if e['type']=='inserter' and abs(e['x']-472.5)<0.01 and abs(e['y']-y)<0.01]; assert len(e)==1; e=e[0]
        rm.append(e['un']); px,py=e['pu'].split(',')
        new.append(ins(e['name'],e['x'],e['y'],(px,py),('473.69921875','%s.69921875'%row),e['dir']))
        rm.append(at(E,(473,row+1),BL))
    return rm,new
if __name__=='__main__':
    import model
    from pBAL import check_existing_inserters
    E=model.load(); rm,new=build(E); E2=apply(E,rm,new)
    print(rm,validate(E2,new),[b for b in check_existing_inserters(E2) if b not in check_existing_inserters(E)])
