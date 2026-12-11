"""Max deliverable per item (demand scaled x K) before/after a patch, as a ratio of the need at 0.2 robot brain 4/s."""
import sys; sys.path.insert(0,'.')
import model,flow,simflow,importlib
from patch import apply
K=float(sys.argv[2]) if len(sys.argv)>2 else 2.0
mods=[m for m in sys.argv[1].split(',') if m] if len(sys.argv)>1 else []
E0=model.load(); E1=E0
for mn in mods:
    rm,new=importlib.import_module(mn).build(E1); E1=apply(E1,rm,new)
ITEMS=['copper-cable','bob-tinned-copper-cable','bob-gilded-copper-cable','bob-silicon-wafer','bob-solder','bob-basic-electronic-components','bob-electronic-components','bob-integrated-electronics',
 'bob-processing-electronics','bob-wooden-board','bob-phenolic-board','bob-fibreglass-board','bob-basic-circuit-board','bob-circuit-board','bob-superior-circuit-board','bob-multi-layer-circuit-board',
 'cp-electronic-circuit-board','cp-advanced-circuit-board','cp-processing-board','cp-advanced-processing-board','electronic-circuit','advanced-circuit','processing-unit','bob-advanced-processing-unit','bob-module-case']
need0=dict(flow.need)
for k in flow.need: flow.need[k]=need0[k]*K
res={}
for tag,E in (('before',E0),('after',E1)) if mods else (('now',E0),):
    simflow.setup(E,{})
    for it in ITEMS:
        f,tp,td,got,want,cut=flow.item_flow(it,verbose=False)
        n=td/K
        res.setdefault(it,{})[tag]=(f/n if n else 0, tp/n if n else 0, n, {k:round(got[k]/want[k],2) for k in want if want[k] and got[k]<want[k]-0.05})
for it in ITEMS:
    r=res[it]; line='%-32s need %6.1f'%(it,list(r.values())[0][2])
    for tag,v in r.items(): line+=' | %s: produce %4.0f%%, deliver %4.0f%%'%(tag,100*v[1],100*v[0])
    short=list(r.values())[-1][3]
    print(line, ('short '+str(short)) if short else '')
