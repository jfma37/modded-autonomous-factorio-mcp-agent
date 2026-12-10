import json,sys,shutil,collections,pathlib
ROOT=pathlib.Path(__file__).resolve().parents[3]
NAME='component ratio audit fixes and second robot brain 4 machine'
SLUG='89-'+NAME.replace(' ','-')
d=ROOT/'milestones'/SLUG; d.mkdir(exist_ok=True)
meas=json.loads(sys.argv[1])          # {"rb4":..,"window":..,"made":..,...}
routes=json.load(open('routes89.json'))
ents=collections.Counter(e['name'] for e in routes if 'note' not in e)
facts={
 "audit":"per block: machine speed vs input inserters vs output inserters vs belt lanes (script model, inserter speeds measured on an in-world bench) and live machine status over 1000+ game seconds; no component was short of machines, every shortfall was inserters or belt lanes",
 "research":"inserter-capacity-bonus-8 one level: inserter stack bonus 6 -> 7 (hand 7 -> 8), bulk bonus 17 -> 20",
 "A":"advanced processing board: 2 output inserters at (466.5,386.5) and (466.5,397.5) dropped boards on the solder belts; re-aimed to the output rows 382/393",
 "B":"48 inserters -> bob-express-inserter / long-bob-express-inserter at the same positions and vectors: tinned cable 30, gilded cable 3, copper cable outputs (rows y -32, -26, -20) 15",
 "C":"third tinned cable row: 3 bob-electronics-machine-3 at (292..298,29); tin from the row B tin belt via x 304, cable from a splitter on the gilded cable belt at (305,37); output row 26 -> x 323 -> splitter merge into the x 334 trunk at (334,48); the old lane doubler at x 304..306 rows 26-31 removed",
 "D":"integrated electronics: merges of the x 373/x 372 columns cross under x 375 and side-load from the east (rows 115/119); solder: splitter linking both solder lines at (305..306,80); wafer: row 4 joins row 1 through a splitter at (324,124..125), row 3 crosses under x 318 (rows 128/129); basic electronic components: 8 splitters balance the five producer columns at x 365..369, rows -5..-2",
 "E":"second robot brain 4 machine at (641,239), input belts extended (two undergrounds under the output column)",
 "F":"tinned rows A and B outputs balanced by a splitter at (306..307,21)",
 "G":"electronic components splitter at (374,59.5): output priority to x 373, the processing board line",
 "measured":meas['text'],
 "next limit":meas['next'],
}
kpi={"milestone":"89","name":NAME,"kind":"ratio audit and capacity fixes (checked in game)","save":"factorio-testworld-"+NAME+".zip",
     "entities":dict(ents),"removed_entities":90,"facts":facts,"kpi":json.load(open('kpi_after.json')),"measured":meas}
json.dump(kpi,open(d/'kpi.json','w'),indent=2)
json.dump(routes,open(d/'routes.json','w'))
rows=[('Kind','ratio audit and capacity fixes, checked in game'),('Entities placed',', '.join('%d x %s'%(v,k) for k,v in ents.most_common())),('Entities removed','90 (48 replaced inserters, 42 belts/splitters/undergrounds)')]
rows+=[(k,v) for k,v in facts.items()]+[('Save','`factorio-testworld-'+NAME+'`')]
md='# Milestone 89: '+NAME+'\n\n| KPI | Value |\n|---|---|\n'+'\n'.join('| %s | %s |'%r for r in rows)+'\n'
open(d/'kpi.md','w',encoding='utf-8').write(md)
tl=ROOT/'milestones'/'TIMELINE.md'
line='- 89 | 2026-12-10 23:04 | %s | %d entities | `factorio-testworld-%s`\n'%(NAME,sum(ents.values()),NAME)
t=open(tl,encoding='utf-8').read()
if '- 89 |' not in t:
    if not t.endswith('\n'): t+='\n'
    open(tl,'w',encoding='utf-8').write(t+line)
print(d)
