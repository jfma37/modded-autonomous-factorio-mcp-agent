"""Write analysis/factory-completion-assessment.md from facts.json, the status samples and a measurement (anal.py output)."""
import json,math,re,sys,collections,pathlib
H=pathlib.Path(__file__).parent; ROOT=H.parents[2]
import assess  # refreshes facts.json
f=json.load(open(H/'facts.json')); UB=json.load(open(H/'upstream_books.json')); CB=json.load(open(H/'component_book.json'))
W=json.load(open(H/'world_entities.json'))
meas={}
mfile=sys.argv[1] if len(sys.argv)>1 else str(H/'measure.txt')
for l in open(mfile,encoding='utf-8',errors='replace'):
    m=re.match(r'^(\S+)\s+n=\s*(\d+) made\s+([\d.]+) need\s+([\d.]+) max\s+([\d.]+) \| (.*)$',l.strip())
    if m: meas[m.group(1)]=dict(n=int(m.group(2)),made=float(m.group(3)),need=float(m.group(4)),max=float(m.group(5)),st=m.group(6))
    m=re.match(r'^window game s ([\d.]+)',l.strip())
    if m: meas['_window']=float(m.group(1))
rows=f['rows']; up=[r for r in rows if r['area']=='upstream']; co=[r for r in rows if r['area']=='components']
def act(a):
    if not a: return ''
    busy=a.get('working',0)+a.get('full_output',0)
    wait=100-busy
    return '%d%% / %d%%'%(busy,wait)
ext=f['ext']
# ---- totals
pm_design=sum(r['design'] for r in rows); pm_built=sum(r['built'] for r in rows)
pm_need1=sum(r['need_1'] for r in rows); pm_built1=sum(min(r['built'],r['need_1']) for r in rows)
drills=792; drills1=72*sum(e['arrays_1'] for e in ext)
pj=64; pj_need1=math.ceil(5*f['need']['crude-oil']/50)  # bob-pumpjack-3 mining speed 5 on a 100% field: 50/s each
pj_arr1=math.ceil(pj_need1/64)
water1=5*f['need']['water']
ext_m=drills+192+pj
ext_m1=drills1+192+pj_arr1*64
blocks=40+26+13; blocks1=f['upstream_blocks_1']+5*26+sum(e['arrays_1'] for e in ext)+1+pj_arr1
inp=f['up_in']+f['comp_in']; inp1=f['up_in_1']+5*f['comp_in']
ent_world=W['_total']-W.get('item-request-proxy',0)
ent_bp=f['ent_bp']
cop={r['block']:r['copies'] for r in up}
e_up1=sum(math.ceil(5*cop[b]-1e-9)*UB[b]['entities'] for b in cop); e_up=sum(UB[b]['entities'] for b in cop)
e_co=sum(v['entities'] for v in CB.values())
rb=meas.get('bob-robot-brain-4',{})
ONEPS=("**What is missing for 1.0/s.** %d more upstream blueprint copies (%d machines), 104 more component blueprint copies (%d machines), %d more ore arrays (copper 2, tin 1) and %d more crude oil array, and the connections for all of them: about %d more input connections. Two upstream blocks need a full five copies: the copper plates from oxide block runs at its full rate (1.00 copy per module, no headroom), and sodium cobaltate needs 0.84 copy per module, so 4.2 copies at 1.0/s, rounded up to 5. Every other block needs four copies or fewer. The water line would have to carry about %d/s instead of %d/s; one pipe line with Pump 4 every 200 tiles carries today\'s flow, its limit at 5x has to be measured before the copies are placed."
 %(f['upstream_blocks_1']-40,sum(r['need_1']-r['built'] for r in up),5*sum(r['built'] for r in co)-sum(r['built'] for r in co),sum(e['arrays_1'] for e in ext)-11,pj_arr1-1,inp1-inp,round(water1),round(f['need']['water'])))
AUT=open(H/'autonomy.md',encoding='utf-8').read() if (H/'autonomy.md').exists() else ''
LIM=open(H/'limits.md',encoding='utf-8').read() if (H/'limits.md').exists() else ''
AUT=AUT.replace('{ENT_WORLD}',str(ent_world)).replace('{ENT_BP}',str(ent_bp)).replace('{BP_PCT}',str(round(100*ent_bp/ent_world))).replace('{MY_PCT}',str(100-round(100*ent_bp/ent_world))).replace('{BLOCKS_PCT}',str(round(100*blocks/blocks1)))
L=[]
P=L.append
P('# Could I build the whole factory by myself? Completion at 0.2/s and at 1.0/s robot brain 4')
P('')
P('Information only: nothing was built for this assessment. Figures come from a census of every entity in factorio-testworld on 2026-12-11, the status of every machine sampled 8 times, the measurement of the component area over %d game seconds, Joseph\'s three blueprint books and resource blueprints, the Factory Planner plan in `data/factory planner tesi 1persec.txt` and the copies table in `analysis/upstream-analysis.md`. The scripts are in `agent/tools/assessment/` (`census.lua`, `statall.lua`, `assess.py`, `report.py`).'%round(meas.get('_window',0)))
P('')
P('## Summary')
P('')
P('| | 0.2/s (one module, built) | 1.0/s (five modules) |')
P('|---|---|---|')
P('| Blocks (blueprint copies and extraction arrays) | %d of %d = **100%%** | %d of %d = **%d%%** |'%(blocks,blocks,blocks,blocks1,round(100*blocks/blocks1)))
P('| Production machines (furnaces, plants, assemblers, refineries, electrolysers) | %d built for %d in the design = **100%%** (%d more than the book: 3 tinned cable, 1 robot brain 4) | %d of %d = **%d%%** |'%(pm_built,pm_design,pm_built-pm_design,pm_built1,pm_need1,round(100*pm_built1/pm_need1)))
P('| Extraction machines (drills, offshore pumps, pumpjacks) | %d of %d = **100%%** | %d of %d = **%d%%** |'%(ext_m,ext_m,ext_m,ext_m1,round(100*ext_m/ext_m1)))
P('| Input connections (one per input of each blueprint copy) | %d of %d = **100%%**, no infinity source left | %d of %d = **%d%%** |'%(inp,inp,inp,inp1,round(100*inp/inp1)))
P('| Robot brain 4 measured | %.2f/s = **%d%%** of 0.2 (window of %d game s) | %.2f/s = %d%% of 1.0 |'%(rb.get('made',0),round(100*rb.get('made',0)/0.2),round(meas.get('_window',0)),rb.get('made',0),round(100*rb.get('made',0))))
P('| Entities | {:,} in the world | about {:,} (blueprints alone: {:,} upstream + {:,} components, plus extraction and connections) |'.format(ent_world,round((ent_world*(e_up1+5*e_co)/(e_up+e_co))/10000)*10000,e_up1,5*e_co))
P('| Could I build it by myself? | **Yes, from Joseph\'s blueprints: about 95% of the work needs nobody** (see part c) | **About 90% of the remaining work** (see part c) |')
P('')
P('Machine counts are for the blueprint copies as designed. At 0.2/s each upstream blueprint is needed 0.02 to 1.00 times (column "copies"), so one copy of each is enough; the exact need is %d machines of the %d upstream machines built. At 1.0/s each upstream blueprint is needed ceil(5 x copies) times: %d copies instead of 40, a real multiplier of %.2f for the upstream and 5 for the components.'%(round(sum(r['exact'] for r in up)),sum(r['built'] for r in up),f['upstream_blocks_1'],f['upstream_blocks_1']/40))
P('')
P('## (a) The factory at 0.2/s')
P('')
P('Every block of the plan is built and connected: 40 upstream blueprints (12 smelting, 28 chemicals), the 26 component blueprints, 11 ore arrays, the water array and the crude oil array. Ores come from Editor Extensions infinite patches with 72 drills per array; every intermediate travels on real belts and pipes; the 8 infinity pipes, 3 infinity chests and 2 void chests still in the world are all drains for surplus by-products (oxygen, carbon dioxide, petroleum gas, hydrogen sulfide, nitrogen, sodium hydroxide, ammonium chloride, sodium cobaltate); none of them is a source. Power comes from Editor Extensions substations and one infinity accumulator, as Joseph set it.')
P('')
P('All 68 recipes of the Factory Planner plan run in the world, plus two that are only in Joseph\'s books: basic oil processing (12 refineries) and liquid air (2 air pumps in the nitrogen blueprint).')
P('')
P('### Recipe by recipe')
P('')
P('"Busy" = working or stopped because the output is full (the block makes more than is used); "waiting" = waiting for an input. Upstream blocks are one copy each, sized for 0.02 to 1.00 modules, so most of them are busy part of the time with the output full. For the components, "made" and "need" are the measured rate and the need at 0.2/s.')
P('')
P('| Area | Blueprint | Recipe | Machine | Design | Exact need | Built | Busy / waiting | Made /s | Need /s |')
P('|---|---|---|---|---|---|---|---|---|---|')
for r in up:
    P('| upstream | %s | %s | %s | %d | %.1f | %d | %s | | |'%(r['block'][5:],r['recipe'],r['machine'].replace('bob-',''),r['design'],r['exact'],r['built'],act(r['act'])))
for r in co:
    m=meas.get(r['recipe'],{})
    ex=r['built']*m['need']/m['max'] if m else 0
    P('| components | %s | %s | %s | %d | %.1f | %d | %s | %s | %s |'%(r['block'].replace('tesi bobs ',''),r['recipe'],r['machine'].replace('bob-',''),r['design'],ex,r['built'],act(r['act']),('%.2f'%m['made']) if m else '',('%.2f'%m['need']) if m else ''))
P('')
P('### What still limits it')
P('')
P(LIM)
P('')
P('## (b) The factory at 1.0/s')
P('')
P('Joseph\'s plan is to copy the 0.2/s module five times. The components are sized for one module, so they need 5 copies each (130 blueprint copies). The upstream blocks are shared: each is needed ceil(5 x copies) times, and the ore arrays are needed for 5 times the ore, at up to 300 ore/s per array (four output belts of 75/s).')
P('')
P('### Upstream copies')
P('')
P('| Blueprint | Copies per module | Copies at 1.0/s | Built | Machines at 1.0/s | Built |')
P('|---|---|---|---|---|---|')
seen=set()
for r in up:
    if r['block'] in seen: continue
    seen.add(r['block']); rs=[x for x in up if x['block']==r['block']]
    P('| %s | %.2f | %d | 1 | %d | %d |'%(r['block'][5:],r['copies'],math.ceil(5*r['copies']-1e-9),sum(x['need_1'] for x in rs),sum(x['built'] for x in rs)))
P('| **Total** | | **%d** | **40** | **%d** | **%d** |'%(f['upstream_blocks_1'],sum(r['need_1'] for r in up),sum(r['built'] for r in up)))
P('')
P('### Components')
P('')
P('%d machines in one module (282 in the book + 4 I added), %d at 1.0/s; %d blueprint copies built of 130.'%(sum(r['built'] for r in co),5*sum(r['built'] for r in co),26))
P('')
P('### Extraction')
P('')
P('| Ore | Need at 0.2/s | Need at 1.0/s | Arrays at 1.0/s | Built |')
P('|---|---|---|---|---|')
for e in ext: P('| %s | %.1f | %.1f | %d | 1 |'%(e['ore'],e['need_02'],e['need_1'],e['arrays_1']))
P('| water | %d | %d | 1 array; the pipe line must be checked at 5x | 1 |'%(round(f['need']['water']),round(water1)))
P('| crude oil | %d | %d | %d (64 pumpjacks give about 3,200/s) | 1 |'%(round(f['need']['crude-oil']),round(5*f['need']['crude-oil']),pj_arr1))
P('')
P(ONEPS)
P('')
P('## (c) Could I build it by myself?')
P('')
P(AUT)
open(ROOT/'analysis'/'factory-completion-assessment.md','w',encoding='utf-8').write('\n'.join(L)+'\n')
print('written; blocks %d/%d, prod %d/%d, ext %d/%d, inputs %d/%d, ent %d bp %d'%(blocks,blocks1,pm_built1,pm_need1,ext_m,ext_m1,inp,inp1,ent_world,ent_bp))
