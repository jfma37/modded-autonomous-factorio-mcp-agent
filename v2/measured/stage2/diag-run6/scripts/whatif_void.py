"""WHAT-IF (copy only): void one fluid by clearing every pipe-network segment that holds it, every 30 ticks. Args: fluid name, minutes, tag."""
exec(open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "h.py")).read())
FL=sys.argv[1]; NMIN=int(sys.argv[2]); TAG=sys.argv[3]
lua(r,"game.tick_paused=true game.speed=1000")
SETUP="""local D=storage.dr5 D.on=false
local W={on=false,brains=0,voided=0,segs={}}
for _,sg in ipairs(D.segs) do if sg.e.valid then local f=sg.e.get_fluid_segment_fluid(1) if f and f.name=='%s' then W.segs[#W.segs+1]=sg.e end end end
W.keys={'bob-robot-brain-4@F','bob-petroleum-gas-sweetening@S','light-oil-cracking@S','plastic-bar@F','advanced-oil-processing@S','bob-carbon-dioxide-oil-processing@S','bob-sulfur-3@S'}
W.m={} for _,k in ipairs(W.keys) do W.m[k]={} end
for _,m in ipairs(D.mach) do if W.m[m.k] then local a=W.m[m.k] a[#a+1]=m.e end end
W.st={} storage.dr6v=W
script.on_nth_tick(1,function() local t=game.tick local W=storage.dr6v
  if t%%600==0 then local b=0 for _,c in pairs(game.surfaces.nauvis.find_entities_filtered{name='void-chest'}) do local inv=c.get_inventory(defines.inventory.chest) b=b+inv.get_item_count('bob-robot-brain-4') inv.clear() end W.brains=W.brains+b
    for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{name='crude-oil'}) do if e.amount<300000 then e.amount=300000 end end end
  if not W.on then return end
  if t%%30==0 then for _,e in ipairs(W.segs) do if e.valid then local f=e.get_fluid_segment_fluid(1) if f and f.name=='%s' then W.voided=W.voided+f.amount e.clear_fluid_inside() end end end end
  if t%%6==0 then for k,L in pairs(W.m) do local s=W.st[k] if not s then s={} W.st[k]=s end for _,e in ipairs(L) do local st=e.status or 0 s[st]=(s[st] or 0)+1 end end end
end)
rcon.print(#W.segs..' segments of %s')"""%(FL,FL,FL)
print(lua(r,SETUP))
ST=json.load(open(OUT+"/status_names.json"))
lua(r,"storage.dr6v.on=true")
res=[]
for m in range(NMIN):
    b0=int(lua(r,"rcon.print(storage.dr6v.brains)")); v0=float(lua(r,"rcon.print(storage.dr6v.voided)")); lua(r,"storage.dr6v.st={}")
    step_ticks(r,3600)
    b1=int(lua(r,"rcon.print(storage.dr6v.brains)")); v1=float(lua(r,"rcon.print(storage.dr6v.voided)"))
    st=luaj(r,"rcon.print(helpers.table_to_json(storage.dr6v.st))")
    row={"minute":m+1,"brains":b1-b0,"voided_per_s":(v1-v0)/60}
    for k,s in st.items():
        s=s if isinstance(s,dict) else {str(i+1):v for i,v in enumerate(s)}; n=sum(s.values()) or 1
        row[k.split('@')[0]]={"work":round(sum(v for a,v in s.items() if ST.get(a)=='working')/n,3),"blocked":round(sum(v for a,v in s.items() if ST.get(a)=='full_output')/n,3),"short":round(sum(v for a,v in s.items() if 'shortage' in ST.get(a,''))/n,3)}
    res.append(row); print(json.dumps(row)[:700],flush=True)
lua(r,"storage.dr6v.on=false")
dump("whatif_%s.json"%TAG,{"void":FL,"minutes":res})
