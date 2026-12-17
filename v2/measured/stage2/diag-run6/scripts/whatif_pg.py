"""WHAT-IF on the throwaway copy (never saved): inject petroleum gas into the stage 2 PG trunk (segment of the pipes at x=120.5-126.5,y=405.5, above the four boundary pumps). Args: rate_per_s, minutes."""
exec(open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "h.py")).read())
RATE=float(sys.argv[1]) if len(sys.argv)>1 else 50
NMIN=int(sys.argv[2]) if len(sys.argv)>2 else 10
TAG=sys.argv[3] if len(sys.argv)>3 else "pg%d"%RATE
PX,PY=(float(v) for v in (sys.argv[4].split(",") if len(sys.argv)>4 else ("123.5","405.5")))
lua(r,"game.tick_paused=true game.speed=1000")
SETUP="""local s=game.surfaces.nauvis local W={on=false,inj=0,brains=0,per=%f/60}
W.pipe=s.find_entities_filtered{position={%f,%f},type='pipe',limit=1}[1] assert(W.pipe,'no pipe')
W.pl={} for _,m in ipairs(storage.dr5.mach) do if m.k=='plastic-bar@F' then W.pl[#W.pl+1]=m.e end end
W.br={} for _,m in ipairs(storage.dr5.brainm) do W.br[#W.br+1]=m.e end W.bst={} for i=1,#W.br do W.bst[i]={0,0} end
W.st={} storage.dr6w=W
script.on_nth_tick(1,function() local W=storage.dr6w local t=game.tick
  if t%%600==0 then local b=0 for _,c in pairs(game.surfaces.nauvis.find_entities_filtered{name='void-chest'}) do local inv=c.get_inventory(defines.inventory.chest) b=b+inv.get_item_count('bob-robot-brain-4') inv.clear() end W.brains=W.brains+b
    for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{name='crude-oil'}) do if e.amount<300000 then e.amount=300000 end end end
  if W.on then
    if W.per>0 then W.inj=W.inj+W.pipe.insert_fluid({name='petroleum-gas',amount=W.per}) end
    if t%%60==0 then for i,e in ipairs(W.br) do local w=W.bst[i] w[2]=w[2]+1 if e.status==defines.entity_status.working then w[1]=w[1]+1 end end end
    if t%%6==0 then for _,e in ipairs(W.pl) do local st=e.status or 0 W.st[st]=(W.st[st] or 0)+1 end end
  end
end) rcon.print('ok')"""%(RATE,PX,PY)
print(lua(r,SETUP))
BR=lambda: int(lua(r,"rcon.print(storage.dr6w.brains)"))
lua(r,"storage.dr6w.on=true")
# 2 minute settle (not counted), then NMIN counted
ST=json.load(open(OUT+"/status_names.json"))
res=[]
for m in range(NMIN):
    b0=BR(); i0=float(lua(r,"rcon.print(storage.dr6w.inj)")); lua(r,"storage.dr6w.st={}")
    step_ticks(r,3600)
    b1=BR(); i1=float(lua(r,"rcon.print(storage.dr6w.inj)"))
    seg=luaj(r,"""local W=storage.dr6w local o={} for _,id in ipairs{1} do local e=W.pipe local f=e.get_fluid_segment_fluid(1) o.trunk={f and f.amount or 0,e.get_fluid_segment_capacity(1)} end
    local D=storage.dr5 for _,i in ipairs{%d,%d,%d} do local f=D.feeds[i].e.get_fluid_segment_fluid(1) o['f'..i]=f and f.amount or 0 end
    local st=W.st o.pl=st o.br={} for i,w in ipairs(W.bst) do o.br[i]=w[1]/math.max(1,w[2]) w[1]=0 w[2]=0 end rcon.print(helpers.table_to_json(o))"""%tuple(next(i+1 for i,f in enumerate(json.load(open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "feeds2.json")))) if f['id']==fid) for fid in (547,549,551)))
    brw=seg.pop('br'); pl=seg.pop('pl'); pl=pl if isinstance(pl,dict) else {str(i+1):v for i,v in enumerate(pl)}
    n=sum(pl.values()) or 1
    res.append({"minute":m+1,"brain_working_share":[round(x,2) for x in brw],"brains":b1-b0,"injected_per_s":(i1-i0)/60,"trunk_fill":seg["trunk"][0]/seg["trunk"][1],"seg547":seg[[k for k in seg if k.startswith('f')][0]],"plastic_working":pl.get(next((k for k,v in ST.items() if v=='working'),'?'),0)/n,"plastic_pg_short":sum(v for k,v in pl.items() if ST.get(k)=='fluid_ingredient_shortage')/n})
    print(res[-1],flush=True)
lua(r,"storage.dr6w.on=false")
dump("whatif_%s.json"%TAG,{"inject_per_s":RATE,"minutes":res})
