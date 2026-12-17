"""Per-machine status/shortage of the APU chain groups (copy only). 5 game minutes, sample every 6 ticks."""
exec(open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "h.py")).read())
NMIN=int(sys.argv[1]) if len(sys.argv)>1 else 5
lua(r,"game.tick_paused=true game.speed=1000")
SETUP="""local D=storage.dr5 D.on=false
local keys={['bob-robot-brain-4@F']=1,['bob-advanced-processing-unit@F']=1,['processing-unit@F']=1,['advanced-circuit@F']=1,['cp-advanced-circuit-board@F']=1,['bob-electronic-components@F']=1,['plastic-bar@F']=1,['electronic-circuit@F']=1,['cp-electronic-circuit-board@F']=1,['bob-solder@F']=1,['bob-solder-alloy@F']=1,['cp-advanced-processing-board@F']=1,['bob-processing-electronics@F']=1,['bob-module-case@F']=1}
local P={m={},on=false}
for _,m in ipairs(D.mach) do if keys[m.k] and m.e.valid then P.m[#P.m+1]={e=m.e,k=m.k,x=m.e.position.x,y=m.e.position.y,st={},sh={},n=0} end end
storage.dr6p=P
local SIS=D.SIS local SFS=D.SFS
script.on_nth_tick(1,function() local t=game.tick
  if t%600==0 then local b=0 for _,c in pairs(game.surfaces.nauvis.find_entities_filtered{name='void-chest'}) do c.get_inventory(defines.inventory.chest).clear() end for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{name='crude-oil'}) do if e.amount<300000 then e.amount=300000 end end end
  local P=storage.dr6p if not P.on or t%6~=0 then return end
  for _,m in ipairs(P.m) do local e=m.e local st=e.status or 0 m.n=m.n+1 m.st[st]=(m.st[st] or 0)+1
    if st==SIS or st==SFS then local rc=e.get_recipe() local inv=e.get_inventory(defines.inventory.crafter_input)
      for _,ing in ipairs(rc.ingredients) do local have if ing.type=='item' then have=inv.get_item_count(ing.name) else have=e.get_fluid_count(ing.name) end
        if have<ing.amount then m.sh[ing.name]=(m.sh[ing.name] or 0)+1 end end end
  end
end)
rcon.print(#P.m..' machines')"""
print(lua(r,SETUP))
lua(r,"storage.dr6p.on=true")
for i in range(NMIN): step_ticks(r,3600)
lua(r,"storage.dr6p.on=false")
n=int(lua(r,"rcon.print(#storage.dr6p.m)"))
out=[]
for a in range(0,n,40):
    out+=luaj(r,"local o={} for i=%d,math.min(%d,#storage.dr6p.m) do local m=storage.dr6p.m[i] o[#o+1]={m.k,m.x,m.y,m.n,m.st,m.sh} end rcon.print(helpers.table_to_json(o))"%(a+1,a+40))
dump("machines_chain.json",out); print("saved",len(out))
