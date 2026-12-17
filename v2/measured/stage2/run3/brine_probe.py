"""Read-only: what blocks brine electrolysis at the end state, and where sodium hydroxide is."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "stage2", "game"))
from common import *
r = connect()
o = luaj(r, """local o={n=0,full=0,naoh_in_output=0,naoh_hist={},fluid={},pos={},alu={}} local S=defines.entity_status
for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{type={"assembling-machine","furnace"}}) do local rc=e.get_recipe()
 if rc and rc.name=='bob-brine-electrolysis' then o.n=o.n+1
  if e.status==S.full_output then o.full=o.full+1 local c=e.get_inventory(defines.inventory.crafter_output).get_item_count('bob-sodium-hydroxide')
   o.naoh_hist[tostring(c)]=(o.naoh_hist[tostring(c)] or 0)+1
   for i=1,e.fluids_count do local f=e.get_fluid(i) if f then local k=f.name..' box'..i local a=o.fluid[k] or {n=0,sum=0,cap=e.get_fluid_capacity(i),segfill=0} a.n=a.n+1 a.sum=a.sum+f.amount
     if e.has_fluid_segment(i) then local g=e.get_fluid_segment_fluid(i) a.segfill=a.segfill+(g and g.amount/e.get_fluid_segment_capacity(i) or 0) end o.fluid[k]=a end end
   if #o.pos<40 then o.pos[#o.pos+1]={e.position.x,e.position.y,c} end
  end
 end
 if rc and rc.name=='bob-alumina' then o.alu[#o.alu+1]={e.position.x,e.position.y,e.status==S.item_ingredient_shortage and 1 or 0} end
end
local bl={} for _,b in pairs(game.surfaces.nauvis.find_entities_filtered{type={'transport-belt','underground-belt','splitter'}}) do
 for l=1,b.get_max_transport_line_index() do local tl=b.get_transport_line(l) local c=tl.get_item_count('bob-sodium-hydroxide') if c>0 then local k=math.floor(b.position.x/50)*50 .. ',' .. math.floor(b.position.y/50)*50
  local a=bl[k] or {items=0,lines={}} a.items=a.items+c bl[k]=a end end end
o.belts=bl rcon.print(helpers.table_to_json(o))""")
dump("brine_probe.json", o)
print("electrolysers", o["n"], "full", o["full"], "NaOH in their output", o["naoh_hist"])
print("fluids", o["fluid"])
print("blocked at", o["pos"][:12])
ys = sorted(o["alu"])
print("alumina (x,y,short)", ys)
print("naoh on belts by 50x50 block", {k: v["items"] for k, v in o["belts"].items()})
