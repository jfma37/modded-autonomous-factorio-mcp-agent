import sys,math,collections,os; sys.path.insert(0,'.')
import model,simflow,flow
from patch import apply
def run(item,E,label=''):
    simflow.setup(E,{})
    orig=flow.maxflow_nodes; store={}
    def mf(cap,edges,S,T):
        r=orig(cap,edges,S,T); store['G']=r[1]; store['S']=S; store['T']=T; return r
    flow.maxflow_nodes=mf
    flow.item_flow(item,verbose=False); flow.maxflow_nodes=orig
    G=store['G']; byrow=collections.defaultdict(lambda:[0,0])
    for name,c in store['T']:
        m=flow.byun[int(name[1:])]; k=(m['rec'],m['y'])
        byrow[k][0]+=c; byrow[k][1]+=G['SNK'].get(('out',name),0)
    print('---',label,item)
    for k in sorted(byrow): print('   C %-34s y=%6.1f want %6.2f got %6.2f'%(k[0],k[1],*byrow[k]))
    pr=collections.defaultdict(lambda:[0,0])
    for name,c in store['S']:
        m=flow.byun[int(name[1:])]; pr[m['y']][0]+=c; pr[m['y']][1]+=G[('in',name)].get('SRC',0)
    for y in sorted(pr): print('   P y=%6.1f cap %6.2f used %6.2f'%(y,*pr[y]))
if __name__=='__main__':
    import importlib
    item=sys.argv[1]; mods=sys.argv[2:]
    E=model.load(); rm=[];new=[]
    for mname in mods:
        r_,n_=importlib.import_module(mname).build(E); rm+=r_; new+=n_
    run(item,apply(E,rm,new),'+'.join(mods) or 'now')
