-- run 5 feed diagnostic: setup. Config JSON arrives in storage.cfgs (feeds with world tile positions)
local s=game.surfaces.nauvis
local C=helpers.json_to_table(table.concat(storage.cfgs))
local D={on=false,ticks=0,rows={},brains=0,crude_resets=0,chest_clears=0}
D.stat={} for k,v in pairs(defines.entity_status) do D.stat[tostring(v)]=k end
D.SIS=defines.entity_status.item_ingredient_shortage D.SFS=defines.entity_status.fluid_ingredient_shortage
for _,c in pairs(s.find_entities_filtered{name='void-chest'}) do c.remove_unfiltered_items=false end
-- feeds
D.feeds={}
for i,f in ipairs(C.feeds) do
  local o={cfg=f}
  if f.kind=='belt' then
    local e=s.find_entities_filtered{position={f.wx,f.wy},type={'transport-belt','underground-belt'},limit=1}[1] assert(e,'missing belt feed '..f.id)
    o.e=e local ch={e} local cur=e
    for k=1,24 do
      local prev
      if cur.type=='underground-belt' and cur.belt_to_ground_type=='output' then
        local dv={[0]={0,-1},[4]={1,0},[8]={0,1},[12]={-1,0}}
        local v=dv[cur.direction]
        for j=1,64 do
          local p=s.find_entities_filtered{position={cur.position.x-v[1]*j,cur.position.y-v[2]*j},type='underground-belt',limit=1}[1]
          if p and p.belt_to_ground_type=='input' and p.direction==cur.direction then prev=p break end
        end
      else prev=cur.belt_neighbours.inputs[1] end
      if not prev or not prev.valid or prev.type=='splitter' then break end
      ch[#ch+1]=prev cur=prev
    end
    o.chain=ch
  else
    local e=s.find_entities_filtered{position={f.wx,f.wy},type={'pipe','pipe-to-ground'},limit=1}[1] assert(e,'missing fluid feed '..f.id)
    o.e=e
    if f.sx then o.src=s.find_entities_filtered{position={f.sx,f.sy},type={'pipe','pipe-to-ground','pump'},limit=1}[1] end
  end
  D.feeds[i]=o
end
-- machines: every assembling machine / furnace with a recipe; factory = inside the factory box
D.mach={} D.grpn={}
local FX0,FY0,FX1,FY1=117,459,456,904
for _,e in pairs(s.find_entities_filtered{type={'assembling-machine','furnace'}}) do
  local rc=e.get_recipe()
  if rc then
    local fac=(e.position.x>=FX0 and e.position.x<FX1 and e.position.y>=FY0 and e.position.y<FY1)
    local key=rc.name..(fac and '@F' or '@S')
    D.mach[#D.mach+1]={e=e,k=key}
    D.grpn[key]=(D.grpn[key] or 0)+1
  end
end
D.brainm={} D.fluidm={}
for _,m in ipairs(D.mach) do
  if m.k=='bob-robot-brain-4@F' then D.brainm[#D.brainm+1]=m end
  local rc=m.e.get_recipe() local hasf=false
  for _,ing in ipairs(rc.ingredients) do if ing.type=='fluid' then hasf=true end end
  for _,pr in ipairs(rc.products) do if pr.type=='fluid' then hasf=true end end
  if hasf then D.fluidm[#D.fluidm+1]=m end
end
-- fluid segments: one representative per segment
D.segs={} local seen={}
for _,e in pairs(s.find_entities_filtered{type={'pipe','pipe-to-ground','storage-tank'}}) do
  local id=e.get_fluid_segment_id(1)
  if id and not seen[id] then seen[id]=true
    D.segs[#D.segs+1]={e=e,id=id,x=e.position.x,y=e.position.y}
  end
end
storage.dr5=D
rcon.print(#D.feeds..' feeds, '..#D.mach..' machines, '..#D.segs..' fluid segments, '..#D.brainm..' brain, '..#D.fluidm..' fluidm')
