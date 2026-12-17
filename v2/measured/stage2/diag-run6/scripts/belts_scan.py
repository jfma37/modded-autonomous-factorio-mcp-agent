exec(open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "h.py")).read())
X0,Y0,X1,Y1=[float(v) for v in sys.argv[1:5]]; tag=sys.argv[5]
lua(r,"game.tick_paused=true")
o=luaj(r,"""local s=game.surfaces.nauvis local o={} 
for _,e in ipairs(s.find_entities_filtered{area={{%f,%f},{%f,%f}},type={'transport-belt','underground-belt','splitter'}}) do
  local a=0 local b=0 local n=e.get_max_transport_line_index() local c={}
  for l=1,n do c[l]=e.get_transport_line(l).get_item_count() end
  o[#o+1]={e.name,e.type,e.position.x,e.position.y,e.direction,c,e.type=='underground-belt' and e.belt_to_ground_type or ''}
end rcon.print(helpers.table_to_json(o))"""%(X0,Y0,X1,Y1))
dump("belts_%s.json"%tag,o); print(len(o))
