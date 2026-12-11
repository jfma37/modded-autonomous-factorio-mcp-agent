"""Milestone 93, L3 and L4.
L3 silver and glass (REVERTED in the world: silver and glass share belt x 105 and a filter splitter sorts them;
with both items on both lanes a backed-up glass line blocks silver, so keep one item per lane): silver furnaces (x 102.5) drop on the east half of belt x 105 and glass furnaces (x 108.5)
on the west half; the glass filter splitter at (105..106,95) then sends each item to its own line, one lane each.
Every second furnace of each column now drops on the other half, so both lines carry their item on both lanes.
L4 one machine, one output inserter, one lane: gilded copper cable (292,42), module case (292,143),
phenolic board (351,215) and fibreglass board (351,232) get a second output inserter on the free tile beside the
first, dropping on the other lane; steel (229.5,417.5) gets a second output inserter on the same side."""
import sys; sys.path.insert(0,'.')
from patch import *
SECOND=[('bob-express-inserter',291.5,40.5,(291.5,41.5),(291.5,39.7)),   # gilded: first drops 39.30
        ('fast-inserter',291.5,141.5,(291.5,142.5),(291.5,140.7)),        # module case: first drops 140.30
        ('fast-inserter',350.5,213.5,(350.5,214.5),(350.5,212.7)),        # phenolic: first drops 212.30
        ('fast-inserter',350.5,230.5,(350.5,231.5),(350.5,229.7))]        # fibreglass: first drops 229.30
BELTS=[(291,39),(291,140),(350,212),(350,229)]   # one belt tile in front of each output belt's first tile, so the new drop lands on it
def build(E):
    return [],[belt(x,y,'E') for x,y in BELTS]+[ins(n,x,y,pu,dr,8) for n,x,y,pu,dr in SECOND]
STEEL=[['fast-inserter',227.5,418.5,4,'']]          # pickup (228.5,418.5) furnace, drop (226.7,418.5): left lane of belt x 226
def l3():
    C=[]
    for k in range(8):
        if k%2==1:
            y=72.5+3*k; C+= [(104.5,y,105.7,105.3),(106.5,y,105.3,105.7)]
    return C
if __name__=='__main__':
    import model,collections
    E=model.load(); rm,new=build(E); print(validate(apply(E,rm,new),new)); print(l3())
