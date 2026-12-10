import sys,collections,json; sys.path.insert(0,'.')
from model import *
E=load(); items=samples(E=E)
machines,ii,io=build(E,items)
need={}
exec(open('need.py').read()) if False else None
import importlib.util
up=None
mode=sys.argv[1] if len(sys.argv)>1 else 'now'
hand=int(sys.argv[2]) if len(sys.argv)>2 else 8
def up_express(e,role):
    return {'fast-inserter':'bob-express-inserter','long-fast-inserter':'long-bob-express-inserter'}.get(e['name'],e['name'])
U=up_express if mode=='express' else None
agg=collections.defaultdict(lambda:collections.Counter()); per=collections.defaultdict(list)
for m in machines:
    if not m['rec']: continue
    c=machine_cap(m,ii[m['un']],io[m['un']],items,hand,U)
    k=m['rec']
    agg[k]['n']+=1; agg[k]['cmax']+=c['cmax']*c['pa']; agg[k]['cap']+=c['c']*c['pa']
    agg[k]['cin']+=min(c['cmax'],c['cin'])*c['pa']; agg[k]['cout']+=min(c['cmax'],c['cout'])*c['pa']
    agg[k][c['bound']]+=1
    if c['missing']: agg[k]['missing']+=1; per[k].append((m['x'],m['y'],c['missing']))
json.dump({k:dict(v) for k,v in agg.items()},open('audit_%s_h%d.json'%(mode,hand),'w'),indent=1)
for k,v in sorted(agg.items()):
    print('%-32s n=%2d machine %7.1f  in-ins %7.1f  out-ins %7.1f  cap %7.1f  bound m/i/o %d/%d/%d miss %d'%(k,v['n'],v['cmax'],v['cin'],v['cout'],v['cap'],v['machine'],v['input-inserter'],v['output-inserter'],v['missing']))
for k,v in per.items(): print('MISSING',k,v[:4])
