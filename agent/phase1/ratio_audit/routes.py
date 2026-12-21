import sys,json,collections,importlib; sys.path.insert(0,'.')
import model
E0=model.load('comp_pre_BC.txt')
allnew=[];removed=0;groups={}
for mn in ('pB','pC','pIE','pS','pW','pW2','pBEC','pE','pT'):
    r=importlib.import_module(mn).build(E0)
    rm,new=r[0],r[1]; removed+=len(rm); allnew+=new
    groups[mn]=(len(rm),dict(collections.Counter(e['name'] for e in new)))
out=[]
for e in allnew:
    d=dict(name=e['name'],x=e['x'],y=e['y'],direction=e['dir'])
    if e['type']=='underground-belt': d['type']=e['x2']
    if e['type']=='inserter': d['pickup']=[float(v) for v in e['pu'].split(',')]; d['drop']=[float(v) for v in e['dr'].split(',')]
    if e['rec']: d['recipe']=e['rec']
    out.append(d)
# APB re-aims (fix A): drop position changes only
out.append(dict(name='long-fast-inserter',x=466.5,y=386.5,direction=8,drop=[467.69921875,382.69921875],note='re-aimed, not new'))
out.append(dict(name='long-fast-inserter',x=466.5,y=397.5,direction=8,drop=[467.69921875,393.69921875],note='re-aimed, not new'))
json.dump(out,open('routes89.json','w'))
print(len(out),'removed',removed); print(json.dumps(groups,indent=0)); print(collections.Counter(e['name'] for e in allnew))
