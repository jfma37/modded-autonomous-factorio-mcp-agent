exec(open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "h.py")).read())
lua(r,"game.tick_paused=true game.speed=1000")
# which feed index is 547/549/551
F=json.load(open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "feeds2.json")))
idx={f['id']:i+1 for i,f in enumerate(F)}
out={}
for fid in (547,549,551):
    i=idx[fid]
    out[fid]=luaj(r,"""local D=storage.dr5 local f=D.feeds[%d] local e=f.e local id=e.get_fluid_segment_id(1)
local s=game.surfaces.nauvis local mem=0 local x0,y0,x1,y1=1e9,1e9,-1e9,-1e9 local ext={} local cnt={}
local fl=e.get_fluid_segment_fluid(1)
for _,p in pairs(s.find_entities_filtered{type={'pipe','pipe-to-ground','storage-tank'}}) do
  if p.get_fluid_segment_id(1)==id then mem=mem+1 local q=p.position if q.x<x0 then x0=q.x end if q.x>x1 then x1=q.x end if q.y<y0 then y0=q.y end if q.y>y1 then y1=q.y end
  end
end
local mc={} for _,m in ipairs(D.mach) do if m.e.valid then local q=m.e.position if q.x>=x0-2 and q.x<=x1+2 and q.y>=y0-2 and q.y<=y1+2 then mc[m.k]=(mc[m.k] or 0)+1 end end end
local ek={} for k,v in pairs(ext) do ek[#ek+1]=k end table.sort(ek)
rcon.print(helpers.table_to_json({id=id,members=mem,bbox={x0,y0,x1,y1},cap=e.get_fluid_segment_capacity(1),amount=fl and fl.amount or 0,fluid=fl and fl.name or '',pos={e.position.x,e.position.y},ext=ek,mach=mc}))"""%i)
    print(fid,json.dumps(out[fid])[:1800])
dump("pg_segments.json",out)
