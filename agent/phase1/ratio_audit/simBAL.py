import sys; sys.path.insert(0,'.')
import model,flow,simflow,importlib
from patch import apply
mod=importlib.import_module(sys.argv[1]) if len(sys.argv)>1 else importlib.import_module('pBAL')
E0=model.load(); rm,new=mod.build(E0); E1=apply(E0,rm,new)
ITEMS=['copper-cable','bob-tinned-copper-cable','bob-silicon-wafer','bob-basic-electronic-components','bob-electronic-components','bob-integrated-electronics',
 'bob-processing-electronics','bob-multi-layer-circuit-board','bob-superior-circuit-board','bob-circuit-board','bob-basic-circuit-board','cp-electronic-circuit-board',
 'cp-processing-board','cp-advanced-circuit-board','advanced-circuit','cp-advanced-processing-board','processing-unit','electronic-circuit','bob-solder']
res={}
for tag,E in (('before',E0),('after',E1)):
    simflow.setup(E,{})
    for it in ITEMS:
        f,tp,td,got,want,cut=flow.item_flow(it,verbose=False)
        res.setdefault(it,{})[tag]=(round(f,1),round(td,1))
for it in ITEMS: print('%-34s need %6.1f  before %6.1f  after %6.1f'%(it,res[it]['before'][1],res[it]['before'][0],res[it]['after'][0]))
