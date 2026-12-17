local D=storage.dr5
local s=game.surfaces.nauvis
local function newacc()
  D.acc={ns=0,nm=0,nb={},nn={},fid={},dens={},fl={},fls={},grp={},sh={},bl={},ln={},fb={},bs={}}
  for i,f in ipairs(D.feeds) do
    D.acc.nb[i]={0,0} D.acc.nn[i]={0,0} D.acc.ln[i]={0,0,0,0}
    D.acc.dens[i]={} if f.chain then for k=1,#f.chain do D.acc.dens[i][k]=0 end end
    D.acc.fl[i]={0,1e9,-1} D.acc.fls[i]={0,1e9,-1}
    f.prev={} if f.cfg.kind=='belt' then for ln=1,f.e.get_max_transport_line_index() do for _,it in ipairs(f.e.get_transport_line(ln).get_detailed_contents()) do f.prev[it.unique_id]=true end end end
  end
  for key,_ in pairs(D.grpn) do D.acc.grp[key]={} D.acc.sh[key]={} end
end
D.newacc=newacc
newacc()
local function chests_and_crude()
  local b=0
  for _,c in pairs(s.find_entities_filtered{name='void-chest'}) do local inv=c.get_inventory(defines.inventory.chest) b=b+inv.get_item_count('bob-robot-brain-4') inv.clear() end
  D.brains=D.brains+b
  for _,e in pairs(s.find_entities_filtered{name='crude-oil'}) do if e.amount<300000 then e.amount=300000 D.crude_resets=D.crude_resets+1 end end
end
local function fluidfill(e,acc)
  local f=e.get_fluid_segment_fluid(1) local cap=e.get_fluid_segment_capacity(1)
  local r=0 if f and cap and cap>0 then r=f.amount/cap end
  acc[1]=acc[1]+r if r<acc[2] then acc[2]=r end if r>acc[3] then acc[3]=r end
  return f and f.name
end
local function snapshot()
  local A=D.acc
  local row={tick=game.tick,brains=D.brains,ns=A.ns,nm=A.nm}
  row.feeds={} row.fluidname={}
  for i,f in ipairs(D.feeds) do
    if f.cfg.kind=='belt' then row.feeds[i]={nb=A.nb[i],nn=A.nn[i],dens=A.dens[i]}
    else row.feeds[i]={fl=A.fl[i],fls=A.fls[i]} end
  end
  row.fname=A.fid row.ln=A.ln row.fb=A.fb row.bs=A.bs
  row.grp={} for key,t in pairs(A.grp) do row.grp[key]={st=t,sh=A.sh[key]} end
  row.crafts={}
  for _,m in ipairs(D.mach) do local e=m.e if e.valid then row.crafts[m.k]=(row.crafts[m.k] or 0)+e.products_finished+e.crafting_progress end end
  row.seg={} for i,sg in ipairs(D.segs) do local e=sg.e if e.valid then local f=e.get_fluid_segment_fluid(1) local cap=e.get_fluid_segment_capacity(1) row.seg[i]={f and f.name or '',cap or 0,f and f.amount or 0} end end
  D.rows[#D.rows+1]=row
  newacc()
end
script.on_nth_tick(1,function(ev)
  local D=storage.dr5
  local t=game.tick
  if t%600==0 then chests_and_crude() end
  if not D.on then return end
  D.ticks=D.ticks+1
  local A=D.acc
  -- feed flows (items past the port tile): new unique ids
  for i,f in ipairs(D.feeds) do
    if f.cfg.kind=='belt' then
      local e=f.e local cur={}
      for ln=1,e.get_max_transport_line_index() do
        for _,it in ipairs(e.get_transport_line(ln).get_detailed_contents()) do
          local id=it.unique_id cur[id]=true
          if not f.prev[id] then local p=(ln-1)%2+1 if it.stack.name==f.cfg.items[1] then A.nb[i][p]=A.nb[i][p]+1 else A.nn[i][p]=A.nn[i][p]+1 end end
        end
      end
      f.prev=cur
    end
  end
  if D.ticks%6==0 then
    A.nm=A.nm+1
    for _,m in ipairs(D.mach) do local e=m.e
      local st=e.status or 0
      local g=A.grp[m.k] g[st]=(g[st] or 0)+1
      if st==D.SIS or st==D.SFS then
        local rc=e.get_recipe()
        if rc then
          local h=A.sh[m.k] local any=false
          local inv=e.get_inventory(defines.inventory.crafter_input)
          for _,ing in ipairs(rc.ingredients) do
            local have if ing.type=='item' then have=inv.get_item_count(ing.name) else have=e.get_fluid_count(ing.name) end
            if have<ing.amount then h[ing.name]=(h[ing.name] or 0)+1 any=true end
          end
          if not any then h['?none']=(h['?none'] or 0)+1 end
        end
      end
    end
  end
  if D.ticks%60==0 then
    A.ns=A.ns+1
    for i,f in ipairs(D.feeds) do
      if f.cfg.kind=='belt' then
        local L=A.ln[i]
        for k=1,2 do local e=f.chain[k] if e and e.valid and e.type=='transport-belt' then L[2*k-1]=L[2*k-1]+e.get_transport_line(1).get_item_count() L[2*k]=L[2*k]+e.get_transport_line(2).get_item_count() end end
      end
    end
    -- brain assemblers: per second status + ingredient counts
    local bsrow={}
    for bi,m in ipairs(D.brainm) do local e=m.e
      local inv=e.get_inventory(defines.inventory.crafter_input)
      bsrow[bi]={e.status or 0,inv.get_item_count('bob-solder'),inv.get_item_count('processing-unit'),inv.get_item_count('bob-advanced-processing-unit'),inv.get_item_count('bob-module-case'),math.floor(e.crafting_progress*100)}
    end
    A.bs[#A.bs+1]=bsrow
    -- fluid contents per recipe group: ingredients (amount vs need) and products (amount)
    for _,m in ipairs(D.fluidm) do local e=m.e
      local rc=e.valid and e.get_recipe()
      if rc then local fc=e.get_fluid_contents() local g=A.fb[m.k] if not g then g={} A.fb[m.k]=g end
        for _,ing in ipairs(rc.ingredients) do if ing.type=='fluid' then
          local k='in:'..ing.name local r=g[k] if not r then r={0,0,0,0,0} g[k]=r end
          local a=fc[ing.name] or 0 r[1]=r[1]+a r[2]=r[2]+1 if a<ing.amount then r[3]=r[3]+1 end if a<=0.001 then r[4]=r[4]+1 end if a>r[5] then r[5]=a end
        end end
        for _,pr in ipairs(rc.products) do if pr.type=='fluid' then
          local k='out:'..pr.name local r=g[k] if not r then r={0,0,0,0,0} g[k]=r end
          local a=fc[pr.name] or 0 r[1]=r[1]+a r[2]=r[2]+1 if a>r[5] then r[5]=a end
        end end
      end
    end
    for i,f in ipairs(D.feeds) do
      if f.cfg.kind=='belt' then
        local d=A.dens[i]
        for k,e in ipairs(f.chain) do if e.valid and e.type=='transport-belt' then d[k]=d[k]+e.get_transport_line(1).get_item_count()+e.get_transport_line(2).get_item_count() end end
      else
        local nm=fluidfill(f.e,A.fl[i]) if nm then A.fid[i]=nm end
        if f.src and f.src.valid then fluidfill(f.src,A.fls[i]) end
      end
    end
  end
  if D.ticks%3600==0 then snapshot() end
end)
