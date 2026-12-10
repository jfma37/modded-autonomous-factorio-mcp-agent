import sys,math,collections,json; sys.path.insert(0,'.')
from model import load,tiles_of,SIZES
BELT='bob-ultimate-transport-belt'; UG='bob-ultimate-underground-belt'; SPL='bob-ultimate-splitter'
DIRS={'N':0,'E':4,'S':8,'W':12}
_id=[-1]
def _e(name,typ,x,y,d=0,x2='',pu='',dr='',rec=''):
    _id[0]-=1
    return dict(name=name,type=typ,x=x,y=y,dir=d,x2=x2,pu=pu,dr=dr,rec=rec,tg='',un=_id[0])
def belt(tx,ty,d): return _e(BELT,'transport-belt',tx+0.5,ty+0.5,DIRS[d] if isinstance(d,str) else d)
def ug(tx,ty,d,t): return _e(UG,'underground-belt',tx+0.5,ty+0.5,DIRS[d] if isinstance(d,str) else d,t)
def splitter(tx,ty,d):
    """tx,ty = the left/top tile of the pair; facing d"""
    d=DIRS[d] if isinstance(d,str) else d
    if d in (0,8): return _e(SPL,'splitter',tx+1.0,ty+0.5,d,'none/none/')
    return _e(SPL,'splitter',tx+0.5,ty+1.0,d,'none/none/')
def ins(name,x,y,pu,dr,d=8):
    return _e(name,'inserter',x,y,d,'','%s,%s'%pu,'%s,%s'%dr)
def mach(name,cx,cy,rec): return _e(name,'assembling-machine',cx,cy,0,rec=rec)
def run(tx,ty,d,n):
    dx,dy={'N':(0,-1),'E':(1,0),'S':(0,1),'W':(-1,0)}[d]
    return [belt(tx+dx*i,ty+dy*i,d) for i in range(n)]
def tiles(e):
    x0,y0,x1,y1=tiles_of(e)
    return [(tx,ty) for tx in range(math.floor(x0+0.01),math.ceil(x1-0.01)) for ty in range(math.floor(y0+0.01),math.ceil(y1-0.01))]
def apply(E,remove_un=(),new=()):
    rm=set(remove_un)
    return [e for e in E if e['un'] not in rm]+list(new)
def validate(E,new):
    occ={}
    errs=[]
    newids=set(e['un'] for e in new)
    for e in E:
        if e['type'] in ('lamp',): continue
        for t in tiles(e):
            if t in occ and (e['un'] in newids or occ[t]['un'] in newids):
                errs.append('collision %s at %s with %s'%(e['name'],t,occ[t]['name']))
            occ[t]=e
    for e in new:
        if e['type']=='inserter':
            for k in ('pu','dr'):
                px,py=map(float,e[k].split(',')); t=(math.floor(px),math.floor(py))
                if t not in occ or occ[t]['type'] not in ('transport-belt','underground-belt','splitter','assembling-machine','container'):
                    errs.append('inserter %s,%s %s lands on %s'%(e['x'],e['y'],k,occ.get(t,{}).get('name')))
    # underground pairs: every new ug input must find an output within 23 tiles, no other ug of same axis in between
    ugs={}
    for e in E:
        if e['type']=='underground-belt': ugs[(math.floor(e['x']),math.floor(e['y']))]=e
    for e in new:
        if e['type']=='underground-belt' and e['x2']=='input':
            dx,dy={0:(0,-1),4:(1,0),8:(0,1),12:(-1,0)}[e['dir']]; t=(math.floor(e['x']),math.floor(e['y']))
            ok=False
            for k in range(1,24):
                q=(t[0]+dx*k,t[1]+dy*k); m=ugs.get(q)
                if m and m['dir']==e['dir']:
                    ok=(m['x2']=='output'); break
            if not ok: errs.append('ug input %s has no matching output'%(t,))
    return errs
def lua_place(new):
    items=[]
    for e in new:
        t=e['type']
        if t=='inserter':
            items.append('{"%s",%s,%s,%d,"","%s","%s",""}'%(e['name'],e['x'],e['y'],e['dir'],e['pu'],e['dr']))
        elif t=='assembling-machine':
            items.append('{"%s",%s,%s,0,"","","","%s"}'%(e['name'],e['x'],e['y'],e['rec']))
        else:
            items.append('{"%s",%s,%s,%d,"%s","","",""}'%(e['name'],e['x'],e['y'],e['dir'],e['x2'] if t=='underground-belt' else ''))
    return items
PLACE_LUA='''local s=game.surfaces.nauvis local f={} local ok=0
for _,v in pairs({%s}) do
 local a={name=v[1],position={v[2],v[3]},direction=v[4],force="player"}
 if v[5]~="" then a.type=v[5] end
 local e=s.create_entity(a)
 if not e then f[#f+1]=v[1].."@"..v[2]..","..v[3] else ok=ok+1
  if v[6]~="" then local p={} for n in string.gmatch(v[6],"[^,]+") do p[#p+1]=tonumber(n) end e.pickup_position={p[1],p[2]} end
  if v[7]~="" then local p={} for n in string.gmatch(v[7],"[^,]+") do p[#p+1]=tonumber(n) end e.drop_position={p[1],p[2]} end
  if v[8]~="" then e.set_recipe(v[8]) end
 end
end
rcon.print(ok.." placed; failed: "..table.concat(f,";"))'''
def place(r,new,chunk=60):
    out=[]
    its=lua_place(new)
    for i in range(0,len(its),chunk):
        out.append(r.run('/sc '+(PLACE_LUA%','.join(its[i:i+chunk])).replace('\n',' ')).strip())
    return out
def remove(r,uns,chunk=150):
    uns=list(uns); n=0
    for i in range(0,len(uns),chunk):
        part=uns[i:i+chunk]
        res=r.run('/sc local want={} for _,u in pairs({%s}) do want[u]=true end local n=0 for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{area={{280,-80},{700,480}}}) do if e.unit_number and want[e.unit_number] then e.destroy() n=n+1 end end rcon.print(n)'%','.join(map(str,part)))
        n+=int(res.strip() or 0)
    return n
