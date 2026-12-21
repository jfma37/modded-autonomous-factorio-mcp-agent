import sys,math; sys.path.insert(0,'.')
from rc import rc
def check(r,new):
    want={(e['x'],e['y']):e for e in new if e['type']=='inserter'}
    xs=[k[0] for k in want]; ys=[k[1] for k in want]
    out=r.run('/sc local o={} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{type="inserter",area={{%f,%f},{%f,%f}}}) do o[#o+1]=e.name.."|"..e.position.x.."|"..e.position.y.."|"..e.pickup_position.x..","..e.pickup_position.y.."|"..e.drop_position.x..","..e.drop_position.y.."|"..tostring(e.energy>0) end rcon.print(table.concat(o,"\\n"))'%(min(xs)-1,min(ys)-1,max(xs)+1,max(ys)+1))
    got={}
    for l in out.strip().split('\n'):
        n,x,y,pu,dr,pw=l.split('|'); got[(float(x),float(y))]=(n,pu,dr,pw)
    bad=0
    for k,e in want.items():
        g=got.get(k)
        if not g or g[0]!=e['name']: print('MISSING/WRONG',k,g); bad+=1; continue
        for a,b in ((g[1],e['pu']),(g[2],e['dr'])):
            pa=list(map(float,a.split(','))); pb=list(map(float,b.split(',')))
            if max(abs(pa[0]-pb[0]),abs(pa[1]-pb[1]))>0.01: print('VEC',k,g,e['pu'],e['dr']); bad+=1; break
    print('checked',len(want),'bad',bad,'unpowered',sum(1 for k in want if got.get(k) and got[k][3]=='false'))
if __name__=='__main__':
    import model,pB
    E=model.load(); rm,new,why=pB.build(E); check(rc(),new)
