"""WHAT-IF (copy only): PG injected at feed 547 segment (120.5,408.5) at RATE/s while chain machines are sampled (every 6 ticks) for NMIN minutes."""
exec(open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "h.py")).read())
RATE=float(sys.argv[1]); NMIN=int(sys.argv[2]); TAG=sys.argv[3]; PX,PY=(float(v) for v in sys.argv[4].split(","))
lua(r,"game.tick_paused=true game.speed=1000")
SETUP="""local D=storage.dr5 D.on=false
local keys={['bob-robot-brain-4@F']=1,['bob-advanced-processing-unit@F']=1,['processing-unit@F']=1,['advanced-circuit@F']=1,['cp-advanced-circuit-board@F']=1,['bob-electronic-components@F']=1,['plastic-bar@F']=1,['electronic-circuit@F']=1}
local P={m={},on=false,inj=0,per=%f/60,brains=0}
P.pipe=game.surfaces.nauvis.find_entities_filtered{position={%f,%f},type='pipe',limit=1}[1]
for _,m in ipairs(D.mach) do if keys[m.k] and m.e.valid then P.m[#P.m+1]={e=m.e,k=m.k,x=m.e.position.x,y=m.e.position.y,st={},sh={},n=0} end end
storage.dr6p=P
local SIS=D.SIS local SFS=D.SFS
script.on_nth_tick(1,function() local t=game.tick local P=storage.dr6p
  if t%%600==0 then local b=0 for _,c in pairs(game.surfaces.nauvis.find_entities_filtered{name='void-chest'}) do local inv=c.get_inventory(defines.inventory.chest) b=b+inv.get_item_count('bob-robot-brain-4') inv.clear() end P.brains=P.brains+b for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{name='crude-oil'}) do if e.amount<300000 then e.amount=300000 end end end
  if not P.on then return end
  if P.per>0 then P.inj=P.inj+P.pipe.insert_fluid({name='petroleum-gas',amount=P.per}) end
  if t%%6~=0 then return end
  for _,m in ipairs(P.m) do local e=m.e local st=e.status or 0 m.n=m.n+1 m.st[st]=(m.st[st] or 0)+1
    if st==SIS or st==SFS then local rc=e.get_recipe() local inv=e.get_inventory(defines.inventory.crafter_input)
      for _,ing in ipairs(rc.ingredients) do local have if ing.type=='item' then have=inv.get_item_count(ing.name) else have=e.get_fluid_count(ing.name) end
        if have<ing.amount then m.sh[ing.name]=(m.sh[ing.name] or 0)+1 end end end
  end
end)
rcon.print(#P.m..' machines')"""%(RATE,PX,PY)
print(lua(r,SETUP))
lua(r,"storage.dr6p.on=true")
b0=int(lua(r,"rcon.print(storage.dr6p.brains)"))
for i in range(NMIN): step_ticks(r,3600)
lua(r,"storage.dr6p.on=false")
b1=int(lua(r,"rcon.print(storage.dr6p.brains)"))
n=int(lua(r,"rcon.print(#storage.dr6p.m)")); out=[]
for a in range(0,n,40):
    out+=luaj(r,"local o={} for i=%d,math.min(%d,#storage.dr6p.m) do local m=storage.dr6p.m[i] o[#o+1]={m.k,m.x,m.y,m.n,m.st,m.sh} end rcon.print(helpers.table_to_json(o))"%(a+1,a+40))
dump("machines_%s.json"%TAG,out); print("brains in",NMIN,"min:",b1-b0,"= %.4f/s"%((b1-b0)/NMIN/60))
