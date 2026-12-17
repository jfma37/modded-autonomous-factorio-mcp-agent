exec(open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "h.py")).read())
import time, collections
SCR=__import__("os").path.dirname(__import__("os").path.abspath(__file__))
sys.path.insert(0, V2 + r"\stage2\game")
from topup_crude import topup

# ---- trace paths from belts_raw (captured from the live world)
d=json.load(open(OUT+"/belts_raw.json"))
B={}
for t in d["belts"]:
    if t[0]=='s':
        dr=t[3]
        tiles=[(t[1]-.5,t[2]),(t[1]+.5,t[2])] if dr in (0,8) else [(t[1],t[2]-.5),(t[1],t[2]+.5)]
        for tt in tiles: B[tt]=t
    else: B[(t[1],t[2])]=t
DX={0:(0,-1),4:(1,0),8:(0,1),12:(-1,0)}
def follow(x,y,stopy):
    path=[]
    while True:
        t=B.get((x,y))
        if not t or y>stopy: break
        path.append((x,y)); k=t[0]; dr=t[3]; dx,dy=DX[dr]
        if k=='u' and t[5]=='input':
            nx,ny=x,y
            for i in range(1,120):
                nx+=dx;ny+=dy;u=B.get((nx,ny))
                if u and u[0]=='u' and u[3]==dr and u[5]=='output': break
            path.append((nx,ny)); x,y=nx+dx,ny+dy; continue
        if k=='s': break
        x,y=x+dx,y+dy
    return path
pA0=follow(230.5,14.5,300); pA1=follow(231.5,14.5,300)
pHead=follow(231.5,5.5,300)+[(230.5,13.5)]  # drill belt .. splitter input (splitter tile)
paths={"drill_to_splitter":[(231.5,5.5+i) for i in range(6)]+[(231.5,11.5),(230.5,11.5),(230.5,12.5)],
       "A0_to_packer_230.5":pA0,"A1_to_packer_235.5":pA1}
paths["block_228.5"]=[p for p in sorted(B) if p[0]==228.5 and 234.5<=p[1]<=292]
paths["belt_233.5_to_229.5"]=[(233.5,y) for y in (234.5,235.5,236.5,237.5,238.5)]+[(x,239.5) for x in (233.5,232.5,231.5,230.5)]
paths["block_229.5"]=[(229.5,y) for y in [239.5+i for i in range(0,53)] if (229.5,y) in B]
paths["naoh_feed_226.5"]=[(226.5,y) for y in (230.5,231.5,232.5,233.5,234.5,235.5,236.5) if (226.5,y) in B]
paths["naoh_feed_231.5"]=[(231.5,y) for y in (230.5,231.5,232.5,233.5,234.5,235.5,236.5) if (231.5,y) in B]
cfg={
 "ins":[[x,y] for y in (234.5,235.5) for x in (227.5,229.5,232.5,234.5)],
 "pts":[["drill_belt_231.5_y8.5",231.5,8.5],["splitter_out_230.5_y14.5",230.5,14.5],["splitter_out_231.5_y14.5",231.5,14.5],
        ["A0_mid_229.5_y117.5",229.5,117.5],["A1_mid_235.5_y110.5",235.5,110.5],
        ["A0_head_230.5_y233.5",230.5,233.5],["A1_head_235.5_y232.5",235.5,232.5],
        ["A0_pick_230.5_y234.5",230.5,234.5],["A1_pick_235.5_y234.5",235.5,234.5],
        ["west_in_228.5_y237.5",228.5,237.5],["west_in_228.5_y240.5",228.5,240.5],["belt_233.5_y237.5",233.5,237.5],["east_in_229.5_y241.5",229.5,241.5]],
 "paths":{k:[list(p) for p in v] for k,v in paths.items()},
 "drills":[[229.5,5.5],[233.5,5.5]],
 "segs":[[99.5,245.5,1],[108.5,325.5,1],[111.5,325.5,1]],
}
print({k:len(v) for k,v in paths.items()})
js=json.dumps(cfg,separators=(",",":"))
lua(r,"storage.cfgs={}")
for i in range(0,len(js),2500):
    lua(r,"storage.cfgs[#storage.cfgs+1]=%s" % json.dumps(js[i:i+2500]).replace("\\","\\\\").replace('"','\\"').join(['"','"']) if False else "storage.cfgs[#storage.cfgs+1]=[==[%s]==]" % js[i:i+2500])
SETUP="""local s=game.surfaces.nauvis local C=helpers.json_to_table(table.concat(storage.cfgs)) local D={}
local function at(x,y,ty) local e=s.find_entities_filtered{position={x,y},type=ty,limit=1}[1] assert(e,'missing '..x..','..y) return e end
D.ins={} for i,p in ipairs(C.ins) do D.ins[i]=at(p[1],p[2],'inserter') end
D.pts={} for i,p in ipairs(C.pts) do D.pts[i]={name=p[1],e=at(p[2],p[3],{'transport-belt','underground-belt','splitter'})} end
D.paths={} D.pathpos=C.paths for k,l in pairs(C.paths) do D.paths[k]={} for j,p in ipairs(l) do D.paths[k][j]=at(p[1],p[2],{'transport-belt','underground-belt','splitter'}) end end
D.drills={} for i,p in ipairs(C.drills) do D.drills[i]=at(p[1],p[2],'mining-drill') end
D.segs={} for i,p in ipairs(C.segs) do local e=s.find_entities_filtered{position={p[1],p[2]},limit=1}[1] D.segs[i]={e=e,i=p[3]} end
D.mach={} D.groups={}
local want={['bob-alumina']=true,['bob-hydrogen-chloride']=true,['bob-calcium-chloride']=true,['bob-ferric-chloride-solution']=true}
for _,e in pairs(s.find_entities_filtered{type='assembling-machine'}) do local rc=e.get_recipe() if rc and want[rc.name] then
 D.groups[rc.name]=D.groups[rc.name] or {} table.insert(D.groups[rc.name],e) end end
for k,l in pairs(D.groups) do table.sort(l,function(a,b) if a.position.x~=b.position.x then return a.position.x<b.position.x end return a.position.y<b.position.y end) end
D.mach=D.groups['bob-alumina'] D.groups['bob-alumina']=nil
D.stat={} for k,v in pairs(defines.entity_status) do D.stat[tostring(v)]=k end
storage.dg=D rcon.print(#D.ins..' ins '..#D.pts..' pts '..#D.drills..' drills '..#D.mach..' alumina '..#D.groups['bob-hydrogen-chloride']..' hcl '..#D.groups['bob-calcium-chloride']..' cacl '..#D.groups['bob-ferric-chloride-solution']..' fecl')"""
print(lua(r,SETUP))
src=open(SCR+r"\diag_handler.lua").read()
lua(r,"storage.src={}")
for i in range(0,len(src),2500):
    lua(r,"storage.src[#storage.src+1]=[==[%s]==]" % src[i:i+2500])
print(lua(r,"local f,err=load(table.concat(storage.src)) if not f then rcon.print(err) else f() rcon.print('handler installed') end"))
