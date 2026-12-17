exec(open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "h.py")).read())
import time
SCRD=r"C:\projects\modded-bobs-automation-test\.claude\worktrees\stage2\v2\measured\stage2\diag-run5\scripts"
lua(r,"game.tick_paused=true game.speed=1000")
SETUP="""local D=storage.dr5 D.on=false
D.deep={} 
for i,f in ipairs(D.feeds) do if f.cfg.kind=='belt' then
  local ch={f.e} local cur=f.e local stop='end'
  for k=1,1500 do
    local prev
    if cur.type=='underground-belt' and cur.belt_to_ground_type=='output' then
      local dv={[0]={0,-1},[4]={1,0},[8]={0,1},[12]={-1,0}} local v=dv[cur.direction]
      for j=1,64 do local p=game.surfaces.nauvis.find_entities_filtered{position={cur.position.x-v[1]*j,cur.position.y-v[2]*j},type='underground-belt',limit=1}[1]
        if p and p.belt_to_ground_type=='input' and p.direction==cur.direction then prev=p break end end
    else prev=cur.belt_neighbours.inputs[1] end
    if not prev or not prev.valid then stop='nil' break end
    if prev.type=='splitter' then stop='splitter@'..prev.position.x..','..prev.position.y break end
    ch[#ch+1]=prev cur=prev
  end
  D.deep[i]={ch=ch,stop=stop,acc={},n=0}
end end
rcon.print('ok')"""
print(lua(r,SETUP))
SAMP="""local D=storage.dr5 for i,d in pairs(D.deep) do d.n=d.n+1 for k,e in ipairs(d.ch) do if e.valid and e.type=='transport-belt' then d.acc[k]=(d.acc[k] or 0)+e.get_transport_line(1).get_item_count()+e.get_transport_line(2).get_item_count() end end end rcon.print('s')"""
for s in range(6):
    lua(r,SAMP); step_ticks(r,60)
out=luaj(r,"""local D=storage.dr5 local o={} for i,d in pairs(D.deep) do local a={} local t={} for k,e in ipairs(d.ch) do t[k]=e.type=='transport-belt' and 'b' or 'u' a[k]=d.acc[k] or 0 end o[tostring(i)]={n=d.n,stop=d.stop,acc=a,types=table.concat(t),x={d.ch[#d.ch].position.x,d.ch[#d.ch].position.y}} end rcon.print(helpers.table_to_json(o))""")
dump("deep_chains.json",out)
print("saved",len(out))
