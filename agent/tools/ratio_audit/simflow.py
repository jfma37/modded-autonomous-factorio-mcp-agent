import sys,collections; sys.path.insert(0,'.')
import flow, model
from belts import Net
from patch import apply
def setup(E,extra_items):
    it=model.samples(E=E)
    for u,s in extra_items.items(): it[u]=set(s)
    flow.E=E; flow.items=it; flow.net=Net(E)
    flow.machines,flow.ii,flow.io=model.build(E,it)
    flow.byun={m['un']:m for m in flow.machines}
up=lambda e,role:{'fast-inserter':'bob-express-inserter','long-fast-inserter':'long-bob-express-inserter'}.get(e['name'],e['name'])
if __name__=='__main__':
    import pC
    E0=model.load(); rm,new=pC.build(E0); E=apply(E0,rm,new)
    ex={}
    for e in new:
        if e['type']=='inserter':
            py=float(e['pu'].split(',')[1])
            if py>32: ex[e['un']]={'copper-cable'}
            elif py>31: ex[e['un']]={'bob-tin-plate'}
    for tag,EE,xx in (('now',E0,{}),('rowC',E,ex)):
        setup(EE,xx)
        print('#####',tag)
        for it in sys.argv[1:] or ['copper-cable','bob-tinned-copper-cable']:
            for mode in ('now','express'):
                f,tp,td,got,want,cut=flow.item_flow(it,verbose=False,upgrade=up if mode=='express' else None)
                print('%-26s %-8s prodcap %6.1f need %6.1f deliver %6.1f'%(it,mode,tp,td,f),{k:(round(got[k],1),round(want[k],1)) for k in want if got[k]<want[k]-0.05})
