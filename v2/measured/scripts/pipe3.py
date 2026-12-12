import os; HERE=os.path.dirname(os.path.abspath(__file__))
import sys,time,json
sys.path.insert(0,HERE)
from rc import conn,lua
r=conn()
X0,Y0=-200.5,300.5
cases=[]
for pt in ["pipe","bob-titanium-pipe","bob-copper-tungsten-pipe"]:
    for L in [3,17,50,100,200,300]: cases.append((pt,L,None))
cases.append(("bob-copper-tungsten-pipe-to-ground",290,27))   # chain of ptg pairs
cases.append(("pipe-to-ground",290,11))
lua(r,"game.speed=1")
YM=Y0+8*len(cases)+10
lua(r,f'local s=game.surfaces.nauvis for _,e in pairs(s.find_entities{{{{{X0-10},{Y0-8}}},{{{X0+420},{YM}}}}}) do e.destroy() end rcon.print("clear")')
lay=[]
for i,(pt,L,span) in enumerate(cases):
    y=Y0+i*8
    if span is None:
        code=f'''local s=game.surfaces.nauvis local f=game.forces.player
local a=s.create_entity{{name="bob-storage-tank-4",position={{{X0-2},{y-1}}},direction=defines.direction.north,force=f}}
for k=0,{L-1} do s.create_entity{{name="{pt}",position={{{X0}+k,{y}}},force=f}} end
local b=s.create_entity{{name="bob-storage-tank-4",position={{{X0+L-1+2},{y+1}}},direction=defines.direction.north,force=f}}
a.insert_fluid{{name="crude-oil",amount=100000}} rcon.print(tostring(a and b and a.get_fluid_segment_id(1)).." "..tostring(b.get_fluid_segment_id(1)))'''
        last=X0+L-1
    else:
        # chain: ptg pair every span+2 tiles: ptg at x, partner at x+span+1 ; next pair starts right after
        code=f'''local s=game.surfaces.nauvis local f=game.forces.player
local a=s.create_entity{{name="bob-storage-tank-4",position={{{X0-2},{y-1}}},direction=defines.direction.north,force=f}}
local x={X0} local n=0
while x+{span}+1 <= {X0}+{L} do
 s.create_entity{{name="{pt}",position={{x,{y}}},direction=defines.direction.east,force=f}}
 s.create_entity{{name="{pt}",position={{x+{span}+1,{y}}},direction=defines.direction.west,force=f}}
 x=x+{span}+2 n=n+1 end
local last=x-1
local b=s.create_entity{{name="bob-storage-tank-4",position={{last+2,{y+1}}},direction=defines.direction.north,force=f}}
a.insert_fluid{{name="crude-oil",amount=100000}} rcon.print(n.." pairs, last="..last.." seg "..a.get_fluid_segment_id(1).." "..b.get_fluid_segment_id(1))'''
    out=lua(r,code).strip(); lay.append((pt,L,span,out)); print(pt,L,span,out)
json.dump(cases,open(os.path.join(HERE,"pipe3_cases.json"),"w"))
