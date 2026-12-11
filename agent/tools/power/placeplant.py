"""Place the fixed 810 MW plant in factorio-testworld, with its water block, header and coal belts.

Site: north of the coal array. The plant's bottom row is y -344 and its east coal input is x -581,
right above the three coal collector belts that used to end at x -585 (rows y -304, -305, -306).
  python placeplant.py check   -> list what would be placed, check the site is empty
  python placeplant.py place   -> place it
Water: one painted 10x10 pump block (Joseph's water-pump block: 7x7 water, 12 offshore pumps,
14,400 water/s) north of the plant, a header pipe along y -398 to the two inlets.
"""
import sys,json,math,pathlib
HERE=pathlib.Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'ratio_audit'))
from rc import rc
DX,DY=-615,-966          # world = blueprint + (DX,DY)
OX,OY=-608,-412          # top-left tile of the pump block ring (11x11)
BELT='bob-ultimate-transport-belt'
def plant():
    d=json.load(open(HERE/'power_fixed.json'))['blueprint']
    out=[]
    for e in d['entities']:
        out.append([e['name'],e['position']['x']+DX,e['position']['y']+DY,e.get('direction',0),e.get('type','')])
    num={e['entity_number']:(e['position']['x']+DX,e['position']['y']+DY) for e in d['entities']}
    wires=[(num[w[0]],num[w[2]]) for w in d.get('wires',[])]
    return out,wires
def water():
    tiles=[(OX+i,OY+j) for i in range(2,9) for j in range(2,9)]
    ents=[]
    for i in range(11):
        for j in range(11):
            if i in (0,10) or j in (0,10): ents.append(['pipe',OX+i+0.5,OY+j+0.5,0,''])
    for k in (3,5,7):
        ents.append(['offshore-pump',OX+k+0.5,OY+1.5,8,''])   # top row, faces the water to the south
        ents.append(['offshore-pump',OX+k+0.5,OY+9.5,0,''])   # bottom row
        ents.append(['offshore-pump',OX+1.5,OY+k+0.5,4,''])   # left column
        ents.append(['offshore-pump',OX+9.5,OY+k+0.5,12,''])  # right column
    for y in (-401,-400,-399): ents.append(['pipe',-602.5,y+0.5,0,''])          # block -> header
    for x in range(-627,-578): ents.append(['pipe',x+0.5,-397.5,0,''])          # header y -398
    return tiles,ents
def coal():
    b=[]
    def run(pts,d):
        for x,y in pts: b.append([BELT,x+0.5,y+0.5,d,''])
    # row -306 (from collector x -589): east 1, north on x -583 to -339, west on -340 to -624, north on x -625 to -343
    run([(-584,-306)],4); run([(-583,y) for y in range(-306,-339-1,-1)],0)
    run([(x,-340) for x in range(-583,-624-1,-1)],12); run([(-625,y) for y in range(-340,-343-1,-1)],0)
    # row -305 (from collector x -596): east 2, north on x -582 to -340, west on -341 to -602, north on x -603 to -343
    run([(-584,-305),(-583,-305)],4); run([(-582,y) for y in range(-305,-340-1,-1)],0)
    run([(x,-341) for x in range(-582,-602-1,-1)],12); run([(-603,y) for y in range(-341,-343-1,-1)],0)
    # row -304 (from collector x -603): east 3, north on x -581 to -343 (the east input)
    run([(-584,-304),(-583,-304),(-582,-304)],4); run([(-581,y) for y in range(-304,-343-1,-1)],0)
    return b
def lua_ents(chunk):
    return ','.join('{"%s",%s,%s,%d,"%s"}'%tuple(c) for c in chunk)
PLACE='''local s=game.surfaces.nauvis local ok,f=0,{} for _,v in pairs({%s}) do local a={name=v[1],position={v[2],v[3]},direction=v[4],force="player"} if v[5]~="" then a.type=v[5] end local e=s.create_entity(a) if e then ok=ok+1 else f[#f+1]=v[1].."@"..v[2]..","..v[3] end end rcon.print(ok.." "..table.concat(f,";"))'''
def main(mode):
    r=rc()
    P,W=plant(); T,WE=water(); C=coal()
    allE=P+WE+C
    xs=[e[1] for e in allE]; ys=[e[2] for e in allE]
    box=(math.floor(min(xs))-1,math.floor(min(ys))-1,math.ceil(max(xs))+1,math.ceil(max(ys))+1)
    print('plant',len(P),'water',len(WE),'coal belts',len(C),'tiles',len(T),'box',box)
    if mode=='check':
        # every new tile must be free in the world (the coal belts start next to existing belts)
        occ=[]
        for i in range(0,len(allE),150):
            ch=allE[i:i+150]
            q='local s=game.surfaces.nauvis local o={} for _,v in pairs({%s}) do local n=0 for _,x in pairs(s.find_entities_filtered{position={v[2],v[3]},radius=0.3}) do if x.type~="resource" then n=n+1 end end if n>0 then o[#o+1]=v[1].."@"..v[2]..","..v[3] end end rcon.print(table.concat(o,";"))'%','.join('{"%s",%s,%s}'%(c[0],c[1],c[2]) for c in ch)
            o=r.run('/sc '+q).strip()
            if o: occ.append(o)
        print('occupied:',occ or 'none')
        return
    # 1. water tiles
    t=','.join('{name="water",position={%d,%d}}'%p for p in T)
    print('tiles',r.run('/sc game.surfaces.nauvis.set_tiles({%s}) rcon.print("ok")'%t))
    # 2. entities in chunks
    for name,L in (('plant',P),('water',WE),('coal',C)):
        n=0; fails=[]
        for i in range(0,len(L),80):
            o=r.run('/sc '+PLACE%lua_ents(L[i:i+80])).strip()
            k,_,f=o.partition(' '); n+=int(k)
            if f: fails.append(f)
        print(name,'placed',n,'of',len(L),'failed',fails)
    # 3. copper wires as in the blueprint
    q='local s=game.surfaces.nauvis local n=0 for _,w in pairs({%s}) do local a=s.find_entity("bob-substation-4",{w[1],w[2]}) local b=s.find_entity("bob-substation-4",{w[3],w[4]}) if a and b then local ca=a.get_wire_connector(defines.wire_connector_id.pole_copper,true) local cb=b.get_wire_connector(defines.wire_connector_id.pole_copper,true) if ca.connect_to(cb,false) then n=n+1 end end end rcon.print("wires "..n)'%','.join('{%s,%s,%s,%s}'%(a[0],a[1],b[0],b[1]) for a,b in W)
    print(r.run('/sc '+q))
if __name__=='__main__': main(sys.argv[1] if len(sys.argv)>1 else 'check')
