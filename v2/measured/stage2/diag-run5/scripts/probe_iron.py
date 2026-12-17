exec(open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "h.py")).read())
lua(r,"game.tick_paused=true game.speed=1000")
SETUP="""local s=game.surfaces.nauvis local B={dp={},pts={},fur={}}
local function at(x,y) return s.find_entities_filtered{position={x,y},type={'transport-belt','underground-belt','splitter'},limit=1}[1] end
for _,x in ipairs{356.5,357.5,358.5,359.5,360.5,361.5,362.5} do
  for _,y in ipairs{103.5,104.5,111.5,112.5} do local e=at(x,y) if e then B.pts[#B.pts+1]={name=x..','..y,e=e,prev={},nb={0,0}} end end
end
for _,m in ipairs(storage.dr5.mach) do if m.k=='iron-plate@S' then B.fur[#B.fur+1]={e=m.e,st={}} end end
for _,p in ipairs(B.pts) do for l=1,p.e.get_max_transport_line_index() do for _,it in ipairs(p.e.get_transport_line(l).get_detailed_contents()) do p.prev[it.unique_id]=true end end end
storage.dr5b=B storage.dr5.on=false
script.on_nth_tick(1,function() local B=storage.dr5b
  local t=game.tick if t%600==0 then local b=0 for _,c in pairs(game.surfaces.nauvis.find_entities_filtered{name='void-chest'}) do c.get_inventory(defines.inventory.chest).clear() end for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{name='crude-oil'}) do if e.amount<300000 then e.amount=300000 end end end
  if not B.on then return end
  for _,p in ipairs(B.pts) do local cur={} for l=1,p.e.get_max_transport_line_index() do for _,it in ipairs(p.e.get_transport_line(l).get_detailed_contents()) do cur[it.unique_id]=true if not p.prev[it.unique_id] then local k=(l-1)%2+1 p.nb[k]=p.nb[k]+1 end end end p.prev=cur end
  if t%6==0 then for _,f in ipairs(B.fur) do local st=f.e.status or 0 f.st[st]=(f.st[st] or 0)+1 end end
end)
rcon.print(#B.pts..' pts '..#B.fur..' furnaces')"""
print(lua(r,SETUP))
lua(r,"storage.dr5b.on=true")
step_ticks(r,3600)
lua(r,"storage.dr5b.on=false")
out=luaj(r,"""local B=storage.dr5b local o={pts={},fur={}} for _,p in ipairs(B.pts) do o.pts[#o.pts+1]={p.name,p.nb[1],p.nb[2]} end
for _,f in ipairs(B.fur) do o.fur[#o.fur+1]={f.e.position.x,f.e.position.y,f.st} end rcon.print(helpers.table_to_json(o))""")
dump("iron_probe.json",out)
print("done")
