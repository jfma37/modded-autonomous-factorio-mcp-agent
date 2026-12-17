exec(open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "h.py")).read())
lua(r,"game.tick_paused=true")
code="""local s=game.surfaces.nauvis local o={} local dv={[0]={0,-1},[4]={1,0},[8]={0,1},[12]={-1,0}}
local function at(x,y) return s.find_entities_filtered{position={x,y},type={'transport-belt','underground-belt','splitter'},limit=1}[1] end
local cur=at(%f,%f) local seen={}
for k=1,400 do
  if not cur or not cur.valid then o[#o+1]={'END'} break end
  local key=cur.position.x..','..cur.position.y if seen[key] then o[#o+1]={'LOOP'} break end seen[key]=true
  local n=cur.get_max_transport_line_index() local c={} for l=1,n do c[l]=cur.get_transport_line(l).get_item_count() end
  o[#o+1]={cur.name,cur.type,cur.position.x,cur.position.y,cur.direction,c}
  local nxt
  if cur.type=='underground-belt' and cur.belt_to_ground_type=='input' then
    local v=dv[cur.direction]
    for j=1,64 do local p=at(cur.position.x+v[1]*j,cur.position.y+v[2]*j) if p and p.type=='underground-belt' and p.belt_to_ground_type=='output' and p.direction==cur.direction then nxt=p break end end
  elseif cur.type=='splitter' then
    local outs=cur.belt_neighbours.outputs nxt=outs[1] or outs[2]
    o[#o+1]={'SPLIT-OUTS',#cur.belt_neighbours.outputs}
  else nxt=cur.belt_neighbours.outputs[1] end
  cur=nxt
end
rcon.print(helpers.table_to_json(o))"""
res={}
for name,(x,y) in {"col370":(366.5,94.5),"col376":(378.5,94.5)}.items():
    res[name]=luaj(r,code%(x,y))
    print(name,len(res[name]))
dump("trace_out.json",res)
for name,L in res.items():
    print('==',name)
    prev=None
    for e in L:
        if e[0] in ('END','LOOP','SPLIT-OUTS'): print(e); continue
        key=(e[1],e[4])
        print('  %-30s %-17s (%.1f,%.1f) dir%d lanes %s'%(e[0][-24:],e[1],e[2],e[3],e[4],e[5]))
