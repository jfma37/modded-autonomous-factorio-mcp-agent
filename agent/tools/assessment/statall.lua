local s=game.surfaces.nauvis local m2={} for k,v in pairs(defines.entity_status) do m2[v]=k end
local A={}
for _,e in pairs(s.find_entities_filtered{type={"assembling-machine","furnace","mining-drill","offshore-pump"}}) do
  local rn=e.name
  if e.type=="assembling-machine" or e.type=="furnace" then
    local r=e.get_recipe() if not r and e.type=="furnace" then r=e.previous_recipe end
    if r then local n=r.name if type(n)~="string" and n then n=n.name end rn=n end
    rn=e.name.."|"..rn
  else
    local m=e.type=="mining-drill" and e.mining_target or nil rn=e.name.."|"..(m and m.name or "-")
  end
  local st=m2[e.status] or tostring(e.status)
  A[rn]=A[rn] or {} A[rn][st]=(A[rn][st] or 0)+1
end
rcon.print(helpers.table_to_json(A))
