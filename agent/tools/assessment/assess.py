"""Completion figures for the factory at 0.2/s and 1.0/s robot brain 4 (information only: nothing is built).
Inputs: census.json and status_samples.json (world census), component_book.json, upstream_books.json,
analysis/upstream-analysis.md (copies of each upstream blueprint per 0.2/s module), fp_lines.json (Factory Planner plan).
Writes facts.json, used by the report."""
import json,re,math,collections,pathlib
ROOT=pathlib.Path(__file__).resolve().parents[3]
H=pathlib.Path(__file__).parent
C=json.load(open(H/'census.json')); S=json.load(open(H/'status_samples.json'))
CB=json.load(open(H/'component_book.json')); UB=json.load(open(H/'upstream_books.json')); FP=json.load(open(H/'fp_lines.json'))
R=C['rec']
# upstream table
UP={}
for l in open(ROOT/'analysis'/'upstream-analysis.md',encoding='utf-8'):
    if re.match(r'^\| (smelting|chemicals) \|',l):
        c=[x.strip() for x in l.strip().strip('|').split('|')]
        ins=[(m.group(1),float(m.group(2))) for m in re.finditer(r'([a-z\-]+) ([\d.]+)',c[10])]
        UP['bobs '+c[1]]={'book':c[0],'machines':c[2],'copies':float(c[11]),'inputs':ins,'area':int(c[4])}
REC={'bobs copper plates-ores':['copper-plate'],'bobs iron plates':['iron-plate'],'bobs tin plates':['bob-tin-plate'],'bobs lead plates':['bob-lead-plate'],
 'bobs aluminum plates':['bob-aluminium-plate'],'bobs titanium plates':['bob-titanium-plate'],'bobs silicon plates':['bob-silicon-plate'],'bobs copper plates-oxide':['bob-cobalt-oxide-from-copper'],
 'bobs alumina':['bob-alumina'],'bobs powedered silicon':['bob-silicon-powder'],'bobs solder plates':['bob-solder-alloy-lead'],'bobs silver and glass smelting':['bob-silver-plate','bob-glass'],
 'bobs basic oil processing':['basic-oil-processing'],'bobs carbon dioxide mediated oil processing':['bob-carbon-dioxide-oil-processing'],'bobs petroluem gas sweetening':['bob-petroleum-gas-sweetening'],
 'bobs sulfuric acid':['bob-sulfuric-acid-3'],'bobs plastic bars':['plastic-bar'],'bobs resin':['bob-resin-oil'],'bobs synthetic wood':['bob-synthetic-wood'],'bobs pure water':['bob-pure-water'],
 'bobs salt water electrolysis':['bob-salt-water-electrolysis'],'bobs water eletrolysis':['bob-water-electrolysis'],'bobs hydrogen chloride':['bob-hydrogen-chloride'],
 'bobs calcium chloride and hydrogen':['bob-calcium-chloride'],'bobs ferric chloride solution':['bob-ferric-chloride-solution'],'bobs gold plates':['bob-gold-plate'],
 'bobs nitrogen':['bob-nitrogen','bob-liquid-air'],'bobs ammonia':['ammonia'],'bobs nitric oxide and nitrodegn dioxide and nitric acid':['bob-nitric-oxide','bob-nitrogen-dioxide','bob-nitric-acid'],
 'bobs hydrogen peroxide':['bob-hydrogen-peroxide'],'bobs silicon nitride':['bob-silicon-nitride'],'bobs carbon dioxide and limestone':['bob-limestone'],'bobs salt':['bob-salt'],
 'bobs brine':['bob-brine'],'bobs ammoniated brine':['bob-ammoniated-brine'],'bobs sodium bicarbonate and ammonium chloride':['bob-sodium-bicarbonate'],
 'bobs sodium carbonate and carbon dioxide and pure water':['bob-sodium-carbonate'],'bobs sodium cobaltate and carbon dioxide and oxygen':['bob-sodium-cobaltate'],'bobs carbon':['carbon'],'bobs steel plates':['steel-plate']}
assert set(REC)==set(UP)==set(k for k,v in UB.items() if v['book']=='intermediates'),(set(REC)^set(UP))
built=collections.Counter(); 
for k,v in C['cnt'].items(): built[k.split('|')[1]]+=v[0]
def activity(rec):
    for k,v in S.items():
        if k.split('|')[1]==rec:
            n=sum(v.values()); return {a:round(100*b/n) for a,b in v.items()}
    return {}
compbp={lab:list(v['recipes'].items())[0] for lab,v in CB.items()}
rows=[]
# upstream recipes
for bp,recs in REC.items():
    u=UP[bp]
    for r in recs:
        des=built[r]  # one copy of the blueprint = the design
        mtype=[k.split('|')[0] for k in C['cnt'] if k.split('|')[1]==r][0]
        rows.append(dict(area='upstream',block=bp,recipe=r,machine=mtype,design=des,exact=round(u['copies']*des,1),built=built[r],copies=u['copies'],
                         need_1=math.ceil(5*u['copies']-1e-9)*des,act=activity(r)))
for lab,(r,n) in compbp.items():
    mtype=[k.split('|')[0] for k in C['cnt'] if k.split('|')[1]==r][0]
    rows.append(dict(area='components',block=lab,recipe=r,machine=mtype,design=n,built=built[r],need_1=5*built[r],act=activity(r)))
fprec=set(FP['recs']); inworld=set(r['recipe'] for r in rows)
ores={'copper-ore':'copper','iron-ore':'iron','tin-ore':'tin','lead-ore':'lead','gold-ore':'gold','quartz':'quartz','silver-ore':'silver','bauxite-ore':'bauxite','rutile-ore':'rutile','coal':'coal','stone':'stone'}
need=collections.Counter()
for bp,u in UP.items():
    for it,q in u['inputs']:
        if it in ores or it in ('water',) : need[it]+=u['copies']*q
crude=0.55*840+0.65*700
need['crude-oil']=UP['bobs basic oil processing']['copies']*840+UP['bobs carbon dioxide mediated oil processing']['copies']*700
ARR=300.0  # one ore array: 4 output belts of 75/s
ext=[]
for o,name in ores.items():
    ext.append(dict(ore=o,array=name,need_02=round(need[o],1),need_1=round(5*need[o],1),arrays_1=math.ceil(5*need[o]/ARR),built=1))
# input connections (one per input port of a blueprint copy)
up_in=sum(len(u['inputs']) for u in UP.values())
up_in_1=sum(len(u['inputs'])*math.ceil(5*u['copies']-1e-9) for u in UP.values())
comp_in=0
for lab,(r,n) in compbp.items(): comp_in+=len(R[r]['ing'])
facts=dict(rows=rows,ext=ext,need=dict(need),up_in=up_in,up_in_1=up_in_1,comp_in=comp_in,
  fp_missing=sorted(fprec-inworld),extra=sorted(inworld-fprec),
  upstream_blocks_1=sum(math.ceil(5*u['copies']-1e-9) for u in UP.values()),
  ent_bp=sum(v['entities'] for k,v in UB.items() if v['book']=='intermediates')+sum(v['entities'] for v in CB.values())+11*UB['ee-electric mining drill 5 ores']['entities']+UB['water pumps + 4-8k pump']['entities']+UB['crude oil pumpjacks + 4-8k pump']['entities'])
json.dump(facts,open(H/'facts.json','w'),indent=1)
if __name__=='__main__':
    up=[r for r in rows if r['area']=='upstream']; co=[r for r in rows if r['area']=='components']
    print('fp missing',facts['fp_missing'],'extra',facts['extra'])
    print('upstream machines design',sum(r['design'] for r in up),'exact',round(sum(r['exact'] for r in up),1),'built',sum(r['built'] for r in up),'need1',sum(r['need_1'] for r in up))
    print('component machines design',sum(r['design'] for r in co),'built',sum(r['built'] for r in co),'need1',sum(r['need_1'] for r in co))
    print('upstream blocks at 1/s',facts['upstream_blocks_1'])
    for e in ext: print(e)
    print('water need',round(need['water']),'crude',round(need['crude-oil']))
    print('inputs: upstream',up_in,'->',up_in_1,'components',comp_in,'->',5*comp_in)
    print('blueprint entities',facts['ent_bp'])
