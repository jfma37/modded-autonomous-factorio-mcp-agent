"""WHAT-IF on the throwaway copy (never saved): inject +10 iron-plate/s into an iron distributor input belt, measure robot brains per minute for 10 min."""
exec(open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "h.py")).read())
RATE=int(sys.argv[1]) if len(sys.argv)>1 else 6       # inject one plate every RATE ticks (6 = 10 /s)
NMIN=int(sys.argv[2]) if len(sys.argv)>2 else 10
lua(r,"game.tick_paused=true game.speed=1000")
SETUP="""local s=game.surfaces.nauvis local W={on=false,inj=0,tried=0,brains=0,rate=%d,mins={}}
W.belt=s.find_entities_filtered{position={361.5,101.5},type='transport-belt',limit=1}[1] assert(W.belt,'no belt')
storage.dr5w=W
script.on_nth_tick(1,function() local W=storage.dr5w local t=game.tick
  if t%%600==0 then local b=0 for _,c in pairs(game.surfaces.nauvis.find_entities_filtered{name='void-chest'}) do local inv=c.get_inventory(defines.inventory.chest) b=b+inv.get_item_count('bob-robot-brain-4') inv.clear() end W.brains=W.brains+b
    for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{name='crude-oil'}) do if e.amount<300000 then e.amount=300000 end end end
  if W.on and t%%W.rate==0 then W.tried=W.tried+1 for l=2,1,-1 do if W.belt.get_transport_line(l).insert_at_back({name='iron-plate',count=1}) then W.inj=W.inj+1 break end end end
end) rcon.print('ok')"""%RATE
print(lua(r,SETUP))
lua(r,"storage.dr5w.on=true")
res=[]
for m in range(NMIN):
    b0=int(lua(r,"rcon.print(storage.dr5w.brains)")); i0=int(lua(r,"rcon.print(storage.dr5w.inj)"))
    step_ticks(r,3600)
    b1=int(lua(r,"rcon.print(storage.dr5w.brains)")); i1=int(lua(r,"rcon.print(storage.dr5w.inj)"))
    res.append({"minute":m+1,"brains":b1-b0,"injected":i1-i0}); print(res[-1],flush=True)
lua(r,"storage.dr5w.on=false")
dump("whatif_iron.json",{"inject_every_ticks":RATE,"minutes":res})
