local D=storage.dg
local BX='bob-bauxite-ore'
local NA='bob-sodium-hydroxide'
local function resetacc()
  D.ticks=0 D.ns=0
  D.ist={} D.ip={} D.im={} D.isw={} D.ihist={}
  for i=1,#D.ins do D.ist[i]={} D.ip[i]=0 D.im[i]=0 D.isw[i]=0 D.ihist[i]={} end
  for _,pt in ipairs(D.pts) do pt.nb={0,0} pt.nn={0,0} pt.prev={{},{}}
    if pt.e.valid then for l=1,2 do for _,it in ipairs(pt.e.get_transport_line(l).get_detailed_contents()) do pt.prev[l][it.unique_id]=true end end end end
  D.dst={} for i=1,#D.drills do D.dst[i]={} end
  D.mst={} D.mbx={} D.mna={} D.mbx0={} for i=1,#D.mach do D.mst[i]={} D.mbx[i]=0 D.mna[i]=0 D.mbx0[i]=0 end
  D.grp={} for k,l in pairs(D.groups) do D.grp[k]={st={},n=#l,fin0={}} for i,e in ipairs(l) do D.grp[k].fin0[i]=e.products_finished+e.crafting_progress end end
  D.dens={} for k,l in pairs(D.paths) do D.dens[k]={} for j=1,#l do D.dens[k][j]={} end end
  D.hseg={} for i=1,#D.segs do D.hseg[i]={n=0,sum=0,min=2,max=-1} end
  D.mined0=game.forces.player.get_item_production_statistics(game.surfaces.nauvis).get_input_count(BX)
  D.fin0={} for i,e in ipairs(D.mach) do D.fin0[i]=e.products_finished+e.crafting_progress end
end
resetacc()
script.on_nth_tick(1,function(ev)
  local D=storage.dg
  if D.cmd=='reset' then D.cmd=nil resetacc() end
  if D.cmd=='stop' then return end
  D.ticks=D.ticks+1
  for i,e in ipairs(D.ins) do
    local st=e.status local t=D.ist[i] t[st]=(t[st] or 0)+1
    local hs=e.held_stack local c=0 if hs.valid_for_read then c=hs.count end
    local p=D.ip[i]
    if p>0 and c==0 then D.im[i]=D.im[i]+p D.isw[i]=D.isw[i]+1 local h=D.ihist[i] h[p]=(h[p] or 0)+1 end
    D.ip[i]=c
  end
  for _,pt in ipairs(D.pts) do
    local e=pt.e
    for l=1,2 do
      local cur={} local prev=pt.prev[l] local nb,nn=0,0
      for _,it in ipairs(e.get_transport_line(l).get_detailed_contents()) do
        local id=it.unique_id cur[id]=true
        if not prev[id] then if it.stack.name==BX then nb=nb+1 else nn=nn+1 end end
      end
      pt.prev[l]=cur pt.nb[l]=pt.nb[l]+nb pt.nn[l]=pt.nn[l]+nn
    end
  end
  for i,e in ipairs(D.drills) do local st=e.status local t=D.dst[i] t[st]=(t[st] or 0)+1 end
  for i,e in ipairs(D.mach) do local st=e.status local t=D.mst[i] t[st]=(t[st] or 0)+1 end
  for k,l in pairs(D.groups) do local t=D.grp[k].st for _,e in ipairs(l) do local st=e.status t[st]=(t[st] or 0)+1 end end
  if D.ticks%60==0 then
    D.ns=D.ns+1
    for k,l in pairs(D.paths) do local dk=D.dens[k]
      for j,e in ipairs(l) do local d=dk[j]
        for ln=1,e.get_max_transport_line_index() do local line=e.get_transport_line(ln)
          local a=d[ln] if not a then a={bx=0,na=0,all=0} d[ln]=a end
          a.bx=a.bx+line.get_item_count(BX) a.na=a.na+line.get_item_count(NA) a.all=a.all+line.get_item_count()
        end end end
    for i,e in ipairs(D.mach) do local inv=e.get_inventory(defines.inventory.crafter_input)
      local b=inv.get_item_count(BX) D.mbx[i]=D.mbx[i]+b if b==0 then D.mbx0[i]=D.mbx0[i]+1 end D.mna[i]=D.mna[i]+inv.get_item_count(NA) end
    for i,sg in ipairs(D.segs) do local e=sg.e local f=e.get_fluid_segment_fluid(sg.i) local cap=e.get_fluid_segment_capacity(sg.i)
      local r=f and f.amount/cap or 0 local h=D.hseg[i] h.n=h.n+1 h.sum=h.sum+r h.min=math.min(h.min,r) h.max=math.max(h.max,r) end
  end
end)
