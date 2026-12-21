"""Milestone 92, C1: more copper cable for the basic circuit board rows.
The board trunk (x 453, from y 12 down to the board rows at y 199/206) brings 64.5 cable/s for a need of 62.4/s,
so the last board machines wait for cable. The advanced circuit cable trunk on y 11 has cable to spare
(its east lane stands full). A splitter on y 11 at x 450 (priority to the y 11 output, so advanced circuits
always get theirs first) sends the overflow down a branch (y 12 -> x 452 -> y 15), and a splitter facing south
at (452..453, 16) merges it into the board trunk (priority to the x 453 output; the x 452 output has no belt)."""
import sys; sys.path.insert(0,'.')
from patch import *
from pBAL import at,BL
def build(E):
    rm=[at(E,(450,11),BL),at(E,(453,16),BL)]
    new=[splitter(450,11,'E'),belt(451,12,'E'),belt(452,12,'S'),belt(452,13,'S'),belt(452,14,'S'),belt(452,15,'S'),splitter(452,16,'S')]
    return rm,new
# after placing: (450,11) splitter output priority "left" (= north, the y 11 trunk); (452..453,16) output priority "left" (= east, x 453)
PRIO=[((450.5,12.0),'left'),((453.0,16.5),'left')]
if __name__=='__main__':
    import model,collections
    from pBAL import check_existing_inserters
    E=model.load(); rm,new=build(E); E2=apply(E,rm,new)
    print(len(rm),collections.Counter(e['name'] for e in new),validate(E2,new))
