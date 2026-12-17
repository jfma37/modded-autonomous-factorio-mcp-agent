exec(open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "h.py")).read())
lua(r,"game.tick_paused=true game.speed=1000")
SETUP="""local s=game.surfaces.nauvis local D=storage.dr5 local F={} local n=0
for _,m in ipairs(D.mach) do if m.k=='iron-plate@S' then n=n+1 if n%9==1 then
  local e=m.e local ins=s.find_entities_filtered{position=e.position,radius=4,type='inserter'}
  local rec={e=e,ins={},out={},stat={},gap={}}
  for _,i in ipairs(ins) do
    local pu,dr=i.pickup_target,i.drop_target
    if pu==e or dr==e then rec.ins[#rec.ins+1]={e=i,role=(pu==e) and 'out' or 'in',st={},moved=0,prevheld=0} end
  end
  F[#F+1]=rec end end end
storage.dr5c={F=F,on=false}
script.on_nth_tick(1,function() local t=game.tick if t%600==0 then for _,c in pairs(game.surfaces.nauvis.find_entities_filtered{name='void-chest'}) do c.get_inventory(defines.inventory.chest).clear() end for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{name='crude-oil'}) do if e.amount<300000 then e.amount=300000 end end end
  local C=storage.dr5c if not C.on then return end
  for _,r in ipairs(C.F) do
    local st=r.e.status or 0 r.stat[st]=(r.stat[st] or 0)+1
    local inv=r.e.get_inventory(defines.inventory.crafter_output) local c=inv.get_item_count('iron-plate') r.gap[c]=(r.gap[c] or 0)+1
    for _,i in ipairs(r.ins) do local s2=i.e.status or 0 i.st[s2]=(i.st[s2] or 0)+1
      local h=i.e.held_stack local cnt=0 if h.valid_for_read then cnt=h.count end
      if i.role=='out' and i.prevheld>0 and cnt==0 then i.moved=i.moved+i.prevheld end i.prevheld=cnt end
  end end)
rcon.print(#F..' furnaces sampled')"""
print(lua(r,SETUP))
lua(r,"storage.dr5c.on=true"); step_ticks(r,3600); lua(r,"storage.dr5c.on=false")
out=luaj(r,"""local o={} for _,r in ipairs(storage.dr5c.F) do local x={pos={r.e.position.x,r.e.position.y},stat=r.stat,gap=r.gap,ins={}} for _,i in ipairs(r.ins) do x.ins[#x.ins+1]={name=i.e.name,role=i.role,st=i.st,moved=i.moved,pu={i.e.pickup_position.x-i.e.position.x,i.e.pickup_position.y-i.e.position.y},dr={i.e.drop_position.x-i.e.position.x,i.e.drop_position.y-i.e.position.y}} end o[#o+1]=x end rcon.print(helpers.table_to_json(o))""")
dump("furnace_probe.json",out)
ST=json.load(open(OUT+"/status_names.json"))
for x in out[:6]:
    print(x["pos"],{ST[k]:v for k,v in x["stat"].items()},"output stock hist",x["gap"])
    for i in x["ins"]: print("   ",i["name"],i["role"],{ST[k]:v for k,v in i["st"].items()},"moved/s",i["moved"]/60,i["pu"],i["dr"])
