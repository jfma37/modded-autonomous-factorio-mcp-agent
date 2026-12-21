import sys,math; sys.path.insert(0,'.')
import model
from patch import ins
UP={'fast-inserter':'bob-express-inserter','long-fast-inserter':'long-bob-express-inserter'}
def build(E):
    it=model.samples(E=E); machines,ii,io=model.build(E,it)
    rm=[];new=[];why={}
    for m in machines:
        r=m['rec']
        sel=[]
        if r in ('bob-tinned-copper-cable','bob-gilded-copper-cable'): sel=ii[m['un']]+io[m['un']]
        elif r=='copper-cable' and m['y']<-17: sel=io[m['un']]      # cable rows y -32,-26,-20 (tinned, gilded, row C feed)
        for e in sel:
            if e['name'] not in UP or e['un'] in why: continue
            why[e['un']]=r
            rm.append(e['un'])
            px,py=e['pu'].split(','); dx,dy=e['dr'].split(',')
            new.append(ins(UP[e['name']],e['x'],e['y'],(px,py),(dx,dy),e['dir']))
    return rm,new,why
if __name__=='__main__':
    import collections
    E=model.load(); rm,new,why=build(E)
    print(len(rm),collections.Counter(why.values()),collections.Counter(e['name'] for e in new))
    cm=sorted(set((m['x'],m['y']) for m in [e for e in E if e['type']=='assembling-machine' and e['rec']=='copper-cable']))
    print('cable machines',cm)
