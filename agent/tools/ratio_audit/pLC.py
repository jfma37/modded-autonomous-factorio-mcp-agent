"""Milestone 92, copper cable lanes (L-cable) and plate (C7).
L-cable: each copper cable row drops 3 machines on the left lane (x 292, 298, 304) and 2 on the right (x 295, 301),
so the left lane is offered 48/s for 37.5/s and the last machine (x 304) stands 'output full' while the right lane
carries 32/s. A second output inserter for the x 304 machine of each row, at (303.5, row) dropping on the right lane,
fills both lanes: 37.5 + 37.5 = 75/s per row instead of 69.5/s. The output inserters of rows -14 and -8 are fast
inserters (13.8 cable/s each, below a machine's 16/s): they become express inserters with the same vectors.
C7: the copper plate trunk of rows -20, -14 and -8 is one belt (75 plates/s) for 15 machines that use 120/s, so
the machines of rows -14 and -8 wait for plate. The free north output of the plate splitter (272, -22..-21), whose two
input belts stand full, now feeds a second plate belt: y -23 east, x 287 south (underground under the y -21 belt),
and a splitter facing south at (287..288, -16) merges it into the x 288 plate column above row -14."""
import sys; sys.path.insert(0,'.')
import model
from patch import *
from pBAL import at,BL
ROWS={-32:-33.5,-26:-27.5,-20:-21.5,-14:-15.5,-8:-9.5}
def build(E):
    rm=[];new=[]
    for ry,iy in ROWS.items():
        new.append(ins('bob-express-inserter',303.5,iy,(303.5,iy+1),(303.5,iy-0.8),8))
    it=model.samples(E=E); M,ii,io=model.build(E,it)
    for m in M:
        if m['rec']=='copper-cable' and m['y'] in (-14.0,-8.0):
            for o in io[m['un']]:
                if o['name']=='fast-inserter':
                    rm.append(o['un']); px,py=o['pu'].split(','); dx,dy=o['dr'].split(',')
                    new.append(ins('bob-express-inserter',o['x'],o['y'],(px,py),(dx,dy),o['dir']))
    # C7 plate branch
    new.append(belt(273,-22,'N'))
    new+=run(273,-23,'E',14)                 # x 273..286
    new.append(belt(287,-23,'S'))
    new+=[ug(287,-22,'S','input'),ug(287,-20,'S','output')]
    new+=run(287,-19,'S',3)                  # y -19..-17
    rm.append(at(E,(288,-16),BL)); new.append(splitter(287,-16,'S'))
    return rm,new
PRIO=[((288.0,-15.5),'left')]   # south-facing: left = east = the x 288 column; the x 287 output has no belt
if __name__=='__main__':
    import collections
    E=model.load(); rm,new=build(E); E2=apply(E,rm,new)
    print(len(rm),collections.Counter(e['name'] for e in new),validate(E2,new))
    for e in new:
        if e['type']=='inserter': print(e['x'],e['y'],e['pu'],e['dr'])
