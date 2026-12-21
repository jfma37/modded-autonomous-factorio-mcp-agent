"""Record a manual milestone: milestones/NN-<name>/ with kpi.json, kpi.md, routes.json, and a TIMELINE line.
usage: python mkmilestone.py NN "name" facts.json [patch modules...]
facts.json: {"kind":..., "facts": {...}, "measured": {...}} ; the patch modules' new entities (built on comp_pre.txt) become routes.json"""
import json,sys,collections,pathlib,datetime,importlib
sys.path.insert(0,'.')
ROOT=pathlib.Path(__file__).resolve().parents[3]
num,name,factsf=sys.argv[1],sys.argv[2],sys.argv[3]; mods=sys.argv[4:]
F=json.load(open(factsf,encoding='utf-8'))
routes=[];removed=0
if mods:
    import model
    from patch import apply
    E=model.load(F.get('pre_dump','comp_pre.txt'))
    for mn in mods:
        rm,new=importlib.import_module(mn).build(E)[:2]; removed+=len(rm); E=apply(E,rm,new)
        for e in new:
            r=dict(name=e['name'],x=e['x'],y=e['y'],direction=e['dir'])
            if e['type']=='underground-belt': r['type']=e['x2']
            if e['type']=='inserter': r.update(pickup=e['pu'],drop=e['dr'])
            if e['type']=='assembling-machine': r['recipe']=e['rec']
            routes.append(r)
routes+=F.get('extra_routes',[])
ents=collections.Counter(e['name'] for e in routes if 'note' not in e)
slug=num+'-'+name.replace(' ','-')
d=ROOT/'milestones'/slug; d.mkdir(exist_ok=True)
kpi={"milestone":num,"name":name,"kind":F.get('kind','routing (checked in game)'),"save":"factorio-testworld-"+name+".zip",
     "entities":dict(ents),"removed_entities":removed+F.get('removed_extra',0),"facts":F.get('facts',{}),"kpi":F.get('kpi',{}),"measured":F.get('measured',{})}
json.dump(kpi,open(d/'kpi.json','w'),indent=2)
json.dump(routes,open(d/'routes.json','w'))
rows=[('Kind',kpi['kind']),('Entities placed',', '.join('%d x %s'%(v,k) for k,v in ents.most_common()) or 'none'),('Entities removed',str(kpi['removed_entities']))]
rows+=[(k,v) for k,v in kpi['facts'].items()]+[(k,v) for k,v in kpi['kpi'].items()]+[('Save','`factorio-testworld-'+name+'`')]
open(d/'kpi.md','w',encoding='utf-8').write('# Milestone %s: %s\n\n| KPI | Value |\n|---|---|\n'%(num,name)+'\n'.join('| %s | %s |'%(a,str(b).replace('|','/')) for a,b in rows)+'\n')
tl=ROOT/'milestones'/'TIMELINE.md'; t=open(tl,encoding='utf-8').read()
line='- %s | %s | %s | %d entities | `factorio-testworld-%s`'%(num,F.get('time',datetime.datetime.now().strftime('%Y-%m-%d %H:%M')),F.get('timeline_text',name),sum(ents.values()),name)
if '\n- %s |'%num not in t:
    marker='\n## Superseded placements'
    # append after the last numbered component/routing entry (before "## Other commits")
    k=t.find('\n## Other commits')
    t=(t[:k].rstrip()+'\n'+line+'\n'+t[k:]) if k>=0 else t.rstrip()+'\n'+line+'\n'
    open(tl,'w',encoding='utf-8').write(t)
print(d)
