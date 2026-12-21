local s=game.surfaces.nauvis
local rec={}
for _,n in pairs({$RECS}) do
  local r=prototypes.recipe[n]
  if r then
    local ing={} for _,i in pairs(r.ingredients) do ing[#ing+1]={i.name,i.amount,i.type} end
    local pr={} for _,p in pairs(r.products) do pr[#pr+1]={p.name,p.amount or ((p.amount_min+p.amount_max)/2)*(p.probability or 1),p.type} end
    rec[n]={e=r.energy,ing=ing,pr=pr}
  end
end
local mach={}
for _,n in pairs({"bob-electronics-machine-3","bob-assembling-machine-6","bob-electric-chemical-mixing-furnace-2","bob-electrolyser-5","bob-chemical-plant-4","bob-oil-refinery-4","bob-air-pump-4","bob-mining-drill-4","bob-pumpjack-3","offshore-pump","bob-water-pump-4"}) do
  local p=prototypes.entity[n] if p then local ok,v=pcall(function() return p.get_crafting_speed() end) mach[n]={speed=ok and v or 0} end
end
local cnt={}
for _,e in pairs(s.find_entities_filtered{type={"assembling-machine","furnace"}}) do
  local r=e.get_recipe and e.get_recipe() or nil
  if not r and e.type=="furnace" then r=e.previous_recipe end
  local rn="none"
  if r then local n=r.name if type(n)=="string" then rn=n elseif n then rn=n.name end end
  local k=e.name.."|"..rn
  local st=e.status
  local w=(st==defines.entity_status.working) and 1 or 0
  cnt[k]=cnt[k] or {0,0,e.position.x,e.position.y} cnt[k][1]=cnt[k][1]+1 cnt[k][2]=cnt[k][2]+w
end
local other={}
for _,n in pairs({"bob-mining-drill-4","bob-pumpjack-3","offshore-pump","ee-super-substation","bob-ultimate-transport-belt","bob-ultimate-underground-belt","bob-ultimate-splitter","pipe","pipe-to-ground","bob-pump-4","infinity-chest","infinity-pipe","ee-infinity-chest","ee-infinity-pipe","ee-infinity-accumulator-tertiary-buffer","ee-infinity-accumulator-primary-output","void-chest","mdrn-ultimate-loader","flare-stack"}) do
  local c=s.count_entities_filtered{name=n} if c>0 then other[n]=c end
end
local inf={}
for _,e in pairs(s.find_entities_filtered{type={"infinity-container","infinity-pipe","linked-container"}}) do inf[#inf+1]=e.name.."@"..math.floor(e.position.x)..","..math.floor(e.position.y) end
helpers.write_file("census.json",helpers.table_to_json({rec=rec,mach=mach,cnt=cnt,other=other,inf=inf}),false)
rcon.print("ok "..#inf)
