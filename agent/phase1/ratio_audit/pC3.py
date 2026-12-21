"""Milestone 93, C3: a second tinned cable feed for the electronic components rows 24 and 32.
The tinned trunk x 347 (75/s) feeds 26 basic electronic components machines (52/s at full speed) before the
electronic components rows 24/32 (14 machines x 3.43/s = 48/s), so the last 3 machines of each row wait for
tinned cable. Row C's tinned line (y 26, 3 machines, output-full) has spare cable: a splitter at (318, 25..26)
branches it north along x 319, east along y 14 (under the x 325 branch and the x 347 trunk), and back west into
x 348, which runs south into the free second input (348,19) of the existing splitter (347..348, 20) that feeds
row 24 (y 21) and row 32 (x 347 then y 29). No side-loads: every join is a splitter input or a belt curve.
usage: python pC3.py check | place"""
import sys; sys.path.insert(0,'.')
from rc import rc
from place_world import occupied, place
B='bob-ultimate-transport-belt'; U='bob-ultimate-underground-belt'; S='bob-ultimate-splitter'
N,E,Sd,W=0,4,8,12
def rows():
    L=[[B,319.5,y+0.5,N,''] for y in range(15,26)]          # x 319, y 25 -> 15, north
    L+=[[B,319.5,14.5,E,'']]                                 # curve north -> east
    L+=[[B,x+0.5,14.5,E,''] for x in range(320,324)]
    L+=[[U,324.5,14.5,E,'input'],[U,326.5,14.5,E,'output']]  # under the x 325 branch
    L+=[[B,x+0.5,14.5,E,''] for x in range(327,346)]
    L+=[[U,346.5,14.5,E,'input'],[U,348.5,14.5,E,'output']]  # under the x 347 trunk
    L+=[[B,349.5,14.5,Sd,''],[B,349.5,15.5,W,'']]            # turn back west
    L+=[[B,348.5,y+0.5,Sd,''] for y in range(15,20)]         # x 348, y 15 -> 19 south into the splitter input
    return L
SPLIT=[S,318.5,26.0,E,'']                                    # replaces the belt (318,26)
if __name__=='__main__':
    r=rc(); L=rows()
    occ=occupied(L,r); print(len(L),'entities; occupied:',occ or 'none')
    if sys.argv[1:]==['place'] and not occ:
        print(r.run('/sc local s=game.surfaces.nauvis local b=s.find_entities_filtered{name="%s",position={318.5,26.5},radius=0.2}[1] rcon.print(b and b.destroy() or "no belt")'%B))
        print(place([SPLIT]+L,r))
