"""Check and place entity lists anywhere in the world (outside the component dump area too).
Entity rows: [name, x, y, direction, underground_type or ''] with x, y the entity centre."""
import sys; sys.path.insert(0,'.')
from rc import rc
PLACE='''local s=game.surfaces.nauvis local ok,f=0,{} for _,v in pairs({%s}) do local a={name=v[1],position={v[2],v[3]},direction=v[4],force="player"} if v[5]~="" then a.type=v[5] end local e=s.create_entity(a) if e then ok=ok+1 else f[#f+1]=v[1].."@"..v[2]..","..v[3] end end rcon.print(ok.." "..table.concat(f,";"))'''
CHECK='''local s=game.surfaces.nauvis local o={} for _,v in pairs({%s}) do local n=0 for _,x in pairs(s.find_entities_filtered{position={v[2],v[3]},radius=0.3}) do if x.type~="resource" then n=n+1 end end if n>0 then o[#o+1]=v[1].."@"..v[2]..","..v[3] end end rcon.print(table.concat(o,";"))'''
def rows(L): return ','.join('{"%s",%s,%s,%d,"%s"}'%tuple(c) for c in L)
def occupied(L,r=None):
    r=r or rc(); out=[]
    for i in range(0,len(L),120):
        o=r.run('/sc '+CHECK%rows(L[i:i+120])).strip()
        if o: out.append(o)
    return out
def place(L,r=None):
    r=r or rc(); n=0; fails=[]
    for i in range(0,len(L),80):
        k,_,f=r.run('/sc '+PLACE%rows(L[i:i+80])).strip().partition(' '); n+=int(k)
        if f: fails.append(f)
    return n,fails
