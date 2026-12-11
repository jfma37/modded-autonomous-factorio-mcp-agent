"""Milestone 91 step 2: a 5-belt splitter balancer on the five copper cable output columns x 306..310 (rows -9..-6),
so the spare cable of row -8 (it fed only the advanced circuits) reaches the tinned rows A/B and the basic circuit boards."""
import sys; sys.path.insert(0,'.')
from patch import *
from pBAL import at,BL
PAIRS={-9:(306,308),-8:(307,309),-7:(306,308),-6:(307,309)}
def build(E):
    rm=[];new=[]
    for y,xs in PAIRS.items():
        for x in xs:
            for t in ((x,y),(x+1,y)):
                u=at(E,t,BL); e=[e for e in E if e['un']==u][0]
                assert e['type']=='transport-belt' and e['dir']==8,(t,e['name'],e['dir'])
                rm.append(u)
            new.append(splitter(x,y,'S'))
    return rm,new
if __name__=='__main__':
    import model
    from pBAL import check_existing_inserters
    E=model.load(); rm,new=build(E); E2=apply(E,rm,new)
    print(len(rm),len(new),validate(E2,new),[b for b in check_existing_inserters(E2) if b not in check_existing_inserters(E)])
