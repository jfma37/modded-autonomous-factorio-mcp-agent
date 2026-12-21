"""Fixed copy of Joseph's 810 MW steam turbine blueprint: room and parts for coal.

Joseph's blueprint has 90 bob-boiler-5 and 90 bob-steam-turbine-3 and no way to fuel the boilers.
The two boiler columns of each pair face each other across a 1-tile gap (2 in the middle pair),
so there is no room for a belt and inserters. This script:
  1. widens each gap to 3 tiles (inserter, belt, inserter) by moving everything east of a gap;
  2. fills the pipe rows where they cross a widened gap and splits the steam underground pipes
     that would get too long (max underground distance 11) into two pairs inside the gap row;
  3. moves the two middle substations that stood in the middle gap into the two corridors,
     and the top and bottom middle substations off the belt column;
  4. adds one coal belt per pair (coming in from the bottom under the pipe rows), one fast
     inserter per boiler (90), and a water inlet pipe on the top left and top right.
usage: python fixpower.py   (writes blueprints/power/810MW steam turbines (fixed).txt and power_fixed.json)"""
import sys,json,math,copy,pathlib,collections
ROOT=pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT/'agent'))
from tesi.blueprint import decode,encode
SRC=ROOT/'blueprints'/'power'/'810MW steam turbines.txt'
OUT=ROOT/'blueprints'/'power'/'810MW steam turbines (fixed).txt'
SIZE={'bob-boiler-5':(3,2),'bob-steam-turbine-3':(3,5),'bob-substation-4':(2,2)}
D={0:(0,-1),4:(1,0),8:(0,1),12:(-1,0)}
def shift(x):
    # the three gaps: x -11 (left), 9..10 (middle), 30 (right) in Joseph's coordinates
    return 0 if x<-10.5 else 2 if x<10.5 else 3 if x<30.5 else 5
def tiles(e):
    w,h=SIZE.get(e['name'],(1,1)); d=e.get('direction',0)
    if d in (4,12): w,h=h,w
    x,y=e['position']['x'],e['position']['y']
    return [(math.floor(x-w/2+0.01)+i,math.floor(y-h/2+0.01)+j) for i in range(w) for j in range(h)]
def main():
    d=decode(open(SRC,encoding='utf-8').read().strip()); bp=d['blueprint']
    E=bp['entities']; old={(math.floor(e['position']['x']),math.floor(e['position']['y'])):e for e in E if e['name'] in('pipe','pipe-to-ground')}
    log=[]
    # 1. shift
    for e in E:
        s=shift(e['position']['x']); e['position']['x']+=s
    # 3. substations: the two inside the middle gap go to the corridors, top/bottom middle ones off the belt column
    for e in E:
        if e['name']!='bob-substation-4': continue
        x,y=e['position']['x'],e['position']['y']
        if x==12 and y in (589,602):
            nx=1.0 if y==589 else 23.0; ny=591.0 if y==589 else 600.0
            log.append('substation (%s,%s) moved to (%s,%s), out of the middle gap'%(x-2,y,nx,ny)); e['position']={'x':nx,'y':ny}
        elif x==12 and y in (570,621):
            log.append('substation (%s,%s) moved to (15,%s), off the middle coal belt column'%(x-2,y,y)); e['position']['x']=15.0
    n=max(e['entity_number'] for e in E)
    def add(name,x,y,dr=0,**kw):
        nonlocal n; n+=1; e=dict(entity_number=n,name=name,position=dict(x=x,y=y)); 
        if dr: e['direction']=dr
        e.update(kw); E.append(e); return e
    # 2a. pipe rows crossing a gap: an old pipe pair (a,y),(a+1,y) on both sides of a cut
    for (x,y),e in old.items():
        if e['name']!='pipe': continue
        r=old.get((x+1,y))
        if r is None or r['name']!='pipe': continue
        s0=shift(x+0.5); s1=shift(x+1.5)
        for k in range(1,s1-s0+1): add('pipe',x+s0+k+0.5,y+0.5)
        if s1>s0: log.append('pipe row y %d: %d pipe(s) added where it crosses a widened gap'%(y,s1-s0))
    # 2b. underground pipe pairs that get longer than 11
    ug=sorted([e for e in E if e['name']=='pipe-to-ground'],key=lambda e:(e['position']['y'],e['position']['x']))
    rows=collections.defaultdict(list)
    for e in ug: rows[e['position']['y']].append(e)
    for y,lst in rows.items():
        lst.sort(key=lambda e:e['position']['x'])
        for a,b in zip(lst,lst[1:]):
            if a.get('direction')==12 and b.get('direction')==4 and b['position']['x']-a['position']['x']>11:
                # gap tiles of the widened gap between them: split with an exit and an entrance pair in the gap row
                gx=[g for g in (-9.5,12.5,34.5) if a['position']['x']<g<b['position']['x']][0]
                add('pipe-to-ground',gx-1,y,4); add('pipe-to-ground',gx,y,12)
                log.append('underground pipe (%s..%s, y %s) split in two in the gap row: %s..%s and %s..%s'%(a['position']['x'],b['position']['x'],y,a['position']['x'],gx-1,gx,b['position']['x']))
    # 4. coal belts and inserters
    for gx in (-9.5,12.5,34.5):
        add('bob-ultimate-transport-belt',gx,622.5,0)
        add('bob-ultimate-underground-belt',gx,621.5,0,type='input')
        add('bob-ultimate-underground-belt',gx,617.5,0,type='output')
        for y in range(573,617): add('bob-ultimate-transport-belt',gx,y+0.5,0)
    nins=0
    for e in [e for e in E if e['name']=='bob-boiler-5']:
        x,y=e['position']['x'],e['position']['y']
        if e['direction']==12:   # boiler west of the gap: inserter east of it picks from the belt to its east
            add('fast-inserter',x+1.5,y,4); nins+=1
        else:                     # boiler east of the gap
            add('fast-inserter',x-1.5,y,12); nins+=1
    log.append('%d fast inserters added, one per boiler'%nins)
    # water inlets on the top pipe row (row 571 runs across all three pairs)
    add('pipe',-11.5,569.5); add('pipe',-11.5,570.5)
    add('pipe',36.5,569.5); add('pipe',36.5,570.5)
    log.append('water inlets: pipes at (-12,569..570) and (36,569..570) on the top water row')
    bp['label']='steam turbines power 810MW (fixed: coal belts and inserters)'
    bp['description']='Fixed copy of Joseph\'s blueprint: 3 coal inputs at the bottom (one belt per boiler pair, 67.5 coal/s each at 810 MW), 90 fast inserters, water inlets at the top left and top right (2,700/s each at full load). See CHANGELOG-fixed-power.md.'
    # check: no two entities on one tile, every inserter between belt and boiler
    occ={}; bad=[]
    for e in E:
        for t in tiles(e):
            if t in occ: bad.append((t,occ[t]['name'],e['name']))
            occ[t]=e
    for e in E:
        if e['name']!='fast-inserter': continue
        dx,dy=D[e['direction']]; x,y=e['position']['x'],e['position']['y']
        pu=occ.get((math.floor(x+dx),math.floor(y+dy))); dr=occ.get((math.floor(x-dx*1.2),math.floor(y-dy*1.2)))
        if not pu or 'belt' not in pu['name'] or not dr or dr['name']!='bob-boiler-5': bad.append(('inserter',x,y,pu and pu['name'],dr and dr['name']))
    # every inserter inside a substation's supply area (supply distance 18)
    subs=[(e['position']['x'],e['position']['y']) for e in E if e['name']=='bob-substation-4']
    for e in E:
        if e['name']=='fast-inserter':
            x,y=e['position']['x'],e['position']['y']
            if not any(abs(x-sx)<=18 and abs(y-sy)<=18 for sx,sy in subs): bad.append(('unpowered inserter',x,y))
    # wires: keep only those within reach 36
    pos={e['entity_number']:e['position'] for e in E}
    wires=[w for w in bp.get('wires',[]) if math.dist((pos[w[0]]['x'],pos[w[0]]['y']),(pos[w[2]]['x'],pos[w[2]]['y']))<=36]
    kept=len(wires)
    # reconnect: every substation to every other one within reach that is not yet in its network
    subs=[e for e in E if e['name']=='bob-substation-4']
    par={e['entity_number']:e['entity_number'] for e in subs}
    def f(a):
        while par[a]!=a: a=par[a]
        return a
    for w in wires: par[f(w[0])]=f(w[2])
    pairs=sorted(((math.dist((a['position']['x'],a['position']['y']),(b['position']['x'],b['position']['y'])),a['entity_number'],b['entity_number']) for i,a in enumerate(subs) for b in subs[i+1:]))
    for dist,a,b in pairs:
        if dist<=36 and f(a)!=f(b): wires.append([a,5,b,5]); par[f(a)]=f(b)
    log.append('copper wires: %d of Joseph\'s %d kept, %d added for the moved substations; all 12 substations in one network: %s'%(kept,len(bp.get('wires',[])),len(wires)-kept,len({f(e['entity_number']) for e in subs})==1))
    bp['wires']=wires
    print('\n'.join(log)); print('collisions/bad:',bad[:10],len(bad))
    c=collections.Counter(e['name'] for e in E); print(dict(c))
    xs=[t[0] for e in E for t in tiles(e)]; ys=[t[1] for e in E for t in tiles(e)]; print('box',min(xs),max(xs),min(ys),max(ys))
    if bad: sys.exit(1)
    open(OUT,'w',encoding='utf-8').write(encode(d))
    json.dump(d,open(pathlib.Path(__file__).parent/'power_fixed.json','w'),indent=1)
    json.dump(log,open(pathlib.Path(__file__).parent/'power_fixed_log.json','w'),indent=1)
if __name__=='__main__': main()
