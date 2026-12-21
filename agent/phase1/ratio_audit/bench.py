import sys,json; sys.path.insert(0,'.')
from rc import rc
# (label, role, inserter, reach/pickup, drop)
IN=[('in fast r1','in','fast-inserter',1,1.2),('in long-fast r2','in','long-fast-inserter',2,1.7),('in long-fast r3','in','long-fast-inserter',3,1.7),
    ('in express r1','in','bob-express-inserter',1,1.2),('in long-express r2','in','long-bob-express-inserter',2,1.7),('in long-express r3','in','long-bob-express-inserter',3,1.7)]
OUT=[('out fast p1d1.2','out','fast-inserter',1,1.2),('out long-fast p2d2.2','out','long-fast-inserter',2,2.2),('out long-fast p1d3.2','out','long-fast-inserter',1,3.2),
    ('out express p1d1.2','out','bob-express-inserter',1,1.2),('out long-express p2d2.2','out','long-bob-express-inserter',2,2.2),('out long-express p1d3.2','out','long-bob-express-inserter',1,3.2)]
XS=[390,400,410,420,430,440]
R3=[('in bulk-express r1','in','bob-express-bulk-inserter',1,1.2),('in long-bulk-express r2','in','long-bob-express-bulk-inserter',2,1.7),
    ('out bulk-express p1d1.2','out','bob-express-bulk-inserter',1,1.2),('out long-bulk-express p2d2.2','out','long-bob-express-bulk-inserter',2,2.2)]
def cells(only3=False):
    if not only3:
        for i,c in enumerate(IN): yield c,XS[i],-58
        for i,c in enumerate(OUT): yield c,XS[i],-40
    for i,c in enumerate(R3): yield c,XS[i],-48
LUA_HEAD='''local s=game.surfaces.nauvis local f=game.forces.player
local function E(a) a.force=f local e=s.create_entity(a) if not e then error("fail "..a.name.." "..serpent.line(a.position)) end return e end
local function chest(x,y,item) local c=E{name="ee-infinity-chest",position={x,y}} c.set_infinity_container_filter(1,{name=item,count=100,mode="exactly"}) return c end
local function ins(name,x,y,px,py,dx,dy) local e=E{name=name,position={x,y},direction=defines.direction.north} e.pickup_position={px,py} e.drop_position={dx,dy} return e end
local function mach(x,y,mods) local m=E{name="bob-electronics-machine-3",position={x,y}} m.set_recipe("bob-tinned-copper-cable") if mods then m.get_module_inventory().insert{name="creative-mod_super-speed-module",count=6} end return m end
local function beltrow(x0,x1,y,src) if src then local c=chest(x0-1.5,y,src) E{name="mdrn-ultimate-loader",position={x0-0.5,y},direction=defines.direction.east,type="output"} end
  for x=x0,x1 do E{name="bob-ultimate-transport-belt",position={x+0.5,y},direction=defines.direction.east} end
  E{name="mdrn-ultimate-loader",position={x1+1.5,y},direction=defines.direction.east,type="input"} local v=E{name="void-chest",position={x1+2.5,y}} v.remove_unfiltered_items=true end
'''
def build_lua(cell,bx,by,mods=True):
    lab,role,name,p,d=cell
    L=[]
    L.append('local m=mach(%s,%s,%s)'%(bx+1,by+1,'true' if mods else 'false'))
    if role=='in':
        yb=by-0.5-p
        L.append('beltrow(%d,%d,%s,"copper-cable")'%(bx-1,bx+2,yb))
        L.append('ins("%s",%s,%s,%s,%s,%s,%s)'%(name,bx+0.5,by-0.5,bx+0.5,yb,bx+0.5,by-0.5+d))
        # tin from chest (east), outputs to void chests (south)
        L.append('chest(%s,%s,"bob-tin-plate") ins("bob-express-bulk-inserter",%s,%s,%s,%s,%s,%s)'%(bx+3.5,by+0.5,bx+2.5,by+0.5,bx+3.5,by+0.5,bx+1.5,by+0.5))
        for k in (0,1):
            L.append('ins("bob-express-bulk-inserter",%s,%s,%s,%s,%s,%s) local v=E{name="void-chest",position={%s,%s}} v.remove_unfiltered_items=true'%(bx+k+0.5,by+2.5,bx+k+0.5,by+1.5,bx+k+0.5,by+3.5,bx+k+0.5,by+3.5))
    else:
        iy=by+1.5+p
        L.append('ins("%s",%s,%s,%s,%s,%s,%s)'%(name,bx+0.5,iy,bx+0.5,by+1.5,bx+0.5,iy+d))
        yb=int((iy+d)//1)+0.5
        L.append('beltrow(%d,%d,%s,nil)'%(bx-1,bx+2,yb))
        L.append('chest(%s,%s,"copper-cable") ins("bob-express-bulk-inserter",%s,%s,%s,%s,%s,%s)'%(bx-1.5,by+0.5,bx-0.5,by+0.5,bx-1.5,by+0.5,bx+0.5,by+0.5))
        L.append('chest(%s,%s,"bob-tin-plate") ins("bob-express-bulk-inserter",%s,%s,%s,%s,%s,%s)'%(bx-1.5,by+1.5,bx-0.5,by+1.5,bx-1.5,by+1.5,bx+0.5,by+1.5))
    return '\n'.join(L)
if __name__=='__main__':
    r=rc()
    if sys.argv[1]=='build':
        for c,bx,by in cells(len(sys.argv)>2):
            out=r.run('/sc '+(LUA_HEAD+build_lua(c,bx,by)+'\nrcon.print("ok")').replace('\n',' '))
            print(c[0],out.strip())
    elif sys.argv[1]=='clear':
        print(r.run('/sc local n=0 for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{area={{386,-66},{447,-25}}}) do if e.type~="character" then e.destroy() n=n+1 end end rcon.print(n)'))
