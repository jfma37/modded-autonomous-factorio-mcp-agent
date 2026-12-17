exec(open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "h.py")).read())
import time
sys.path.insert(0, V2 + r"\stage2\game")
from topup_crude import topup
NW=int(sys.argv[1]) if len(sys.argv)>1 else 3
def step(n600):
    t=time.time()
    for _ in range(n600):
        topup(r)
        step_ticks(r,600)
    return time.time()-t
lua(r,"game.speed=1 storage.dg.cmd='stop'")
print("tick at start", lua(r,"rcon.print(game.tick)"), flush=True)
for m in range(5):
    w=step(6)
    print("warm-up minute",m+1,"wall %.1fs (UPS %.0f)"%(w,3600/w), "brains-ish ... tick",lua(r,"rcon.print(game.tick)"),flush=True)
READ="""local D=storage.dg local st=helpers.table_to_json
local o={ticks=D.ticks,snaps=D.ns,names=D.stat,ist=D.ist,im=D.im,isw=D.isw,ihist=D.ihist,dst=D.dst,mst=D.mst,mbx=D.mbx,mna=D.mna,mbx0=D.mbx0,hseg=D.hseg,dens=D.dens,pathpos=D.pathpos}
o.pts={} for i,pt in ipairs(D.pts) do o.pts[i]={name=pt.name,nb=pt.nb,nn=pt.nn} end
o.mined=game.forces.player.get_item_production_statistics(game.surfaces.nauvis).get_input_count('bob-bauxite-ore')-D.mined0
o.alu={} for i,e in ipairs(D.mach) do o.alu[i]={x=e.position.x,y=e.position.y,crafts=e.products_finished+e.crafting_progress-D.fin0[i]} end
o.grp={} for k,g in pairs(D.grp) do local c=0 for i,e in ipairs(D.groups[k]) do c=c+e.products_finished+e.crafting_progress-g.fin0[i] end o.grp[k]={st=g.st,n=g.n,crafts=c} end
o.hclflow={made=game.forces.player.get_fluid_production_statistics(game.surfaces.nauvis).get_input_count('bob-hydrogen-chloride'),used=game.forces.player.get_fluid_production_statistics(game.surfaces.nauvis).get_output_count('bob-hydrogen-chloride')}
o.drillrate=nil
rcon.print(st(o))"""
res=[]
for w in range(1,NW+1):
    lua(r,"storage.dg.cmd='reset'")
    step(1)  # first 600 ticks include reset
    wall=step(5)
    j=luaj(r,READ)
    j["window"]=w; j["tick_end"]=int(lua(r,"rcon.print(game.tick)"))
    res.append(j)
    dump("window_%d.json"%w,j)
    print("window",w,"done; mined bauxite per s %.2f; ticks %s"%(j["mined"]/60.0,j["ticks"]),flush=True)
lua(r,"storage.dg.cmd='stop'")
dump("windows_all.json",res)
print("done",flush=True)
