import ast,sys,json,collections; sys.path.insert(0,'.')
import model,simflow,flow
ITEMS=ast.literal_eval([l.split("=",1)[1] for l in open("flowall.py").read().split("\n") if l.startswith("ITEMS=")][0])
res={}
for tag,path in (('before','comp_pre_BC.txt'),('after','comp.txt')):
    E=model.load(path); simflow.setup(E,{})
    it=flow.items; M=flow.machines; ii=flow.ii; io=flow.io
    agg=collections.defaultdict(lambda:collections.Counter())
    for m in M:
        if not m['rec']: continue
        c=model.machine_cap(m,ii[m['un']],io[m['un']],it)
        k=model.recipe(m['rec'])[3][0]; a=agg[k]
        a['n']+=1; a['mach']+=c['cmax']*c['pa']; a['cin']+=min(c['cmax'],c['cin'])*c['pa']; a['cout']+=min(c['cmax'],c['cout'])*c['pa']
    for k in ITEMS:
        f,tp,td,got,want,cut=flow.item_flow(k,verbose=False)
        a=agg[k]; res.setdefault(k,{})[tag]=dict(n=a['n'],mach=round(a['mach'],1),cin=round(a['cin'],1),cout=round(a['cout'],1),need=round(td,1),deliver=round(f,1))
json.dump(res,open('lbt.json','w'),indent=1)
for k,v in res.items(): print(k,v['before'],'\n   ',v['after'])
