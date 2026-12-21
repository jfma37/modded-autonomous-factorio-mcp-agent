"""Milestone 93, L1 and L2: alternate the output lane of every second machine in the two blocks whose
output belts were filled on one lane only.
L1 copper plates from oxide (x 15.5 and x 24.5 furnace columns): output inserters at x 17.5 drop on belts x 18
(copper, fast inserter) and x 19 (cobalt oxide, long inserter); at x 22.5 on x 21 (copper) and x 20 (cobalt).
L2 sodium bicarbonate (x 115.5 and x 124.5): x 117.5 drops on x 118 (fast) and x 119 (long); x 122.5 on x 121 and x 120.
Every second machine of each column now drops on the other half of the same belt (x +-0.4), so each belt
carries the column on both lanes. The sorting splitters below both blocks filter by item, so the change of lane
does not mix the products.
usage: python pLanes.py check | apply"""
import sys; sys.path.insert(0,'.')
from rc import rc
def changes():
    C=[]
    def col(xi,ys,drops):          # drops: {dy: (old_x, new_x)}
        for k,cy in enumerate(ys):
            if k%2==1:
                for dy,(ox,nx) in drops.items(): C.append((xi,cy+dy,ox,nx))
    col(17.5,[73.5+4*k for k in range(11)],{0:(18.7,18.3),1:(19.7,19.3)})
    col(22.5,[73.5+4*k for k in range(12)],{0:(21.3,21.7),1:(20.3,20.7)})
    col(117.5,[420.5+4*k for k in range(4)],{0:(118.7,118.3),1:(119.7,119.3)})
    col(122.5,[420.5+4*k for k in range(4)],{0:(121.3,121.7),1:(120.3,120.7)})
    return C
LUA='''local s=game.surfaces.nauvis local o={} for _,v in pairs({%s}) do local e=s.find_entities_filtered{type="inserter",position={v[1],v[2]},radius=0.2}[1]
 if not e then o[#o+1]="missing "..v[1]..","..v[2] elseif math.abs(e.drop_position.x-v[3])>0.05 and math.abs(e.drop_position.x-v[4])>0.05 then o[#o+1]="unexpected "..v[1]..","..v[2].." drop "..e.drop_position.x
 else if %s then e.drop_position={v[4],v[2]} end local t=e.drop_target o[#o+1]=string.format("%%.1f,%%.1f drop %%.2f to %%s",v[1],v[2],e.drop_position.x,t and t.name or "-") end end rcon.print(table.concat(o,"\\n"))'''
if __name__=='__main__':
    C=changes(); apply=sys.argv[1]=='apply'
    rows=','.join('{%s,%s,%s,%s}'%c for c in C)
    out=rc().run('/sc '+LUA%(rows,'true' if apply else 'false'))
    bad=[l for l in out.splitlines() if 'missing' in l or 'unexpected' in l or 'to -' in l]
    print(len(C),'inserters', 'bad:',bad or 'none'); print('\n'.join(out.splitlines()[:4]))
