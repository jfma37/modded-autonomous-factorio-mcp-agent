import sys,json,collections; sys.path.insert(0,'.')
from model import *
tag=sys.argv[1] if len(sys.argv)>1 else 'base'
E=load(); machines=[e for e in E if e['type']=='assembling-machine']
byun={m['un']:m for m in machines}
snaps=open('mstat_%s.txt'%tag).read().split('#\n')
S=[]
for sn in snaps:
    ls=[l for l in sn.split('\n') if l]
    if not ls: continue
    t=int(ls[0]); d={}
    for l in ls[1:]:
        u,st,miss,pf=l.split(':'); d[int(u)]=(st,miss,int(pf))
    S.append((t,d))
t0,d0=S[0]; t1,d1=S[-1]; dt=(t1-t0)/60
print('window game s',round(dt,1),'samples',len(S))
need={}
for l in open('need.txt'):
    k,v=l.split(); need[k]=float(v)
per=collections.defaultdict(lambda:collections.Counter()); rate=collections.Counter(); cnt=collections.Counter(); cmaxs=collections.Counter()
for u,m in byun.items():
    if u not in d0 or u not in d1: continue
    t,ings,flu,(pn,pa)=recipe(m['rec'])
    rate[m['rec']]+=(d1[u][2]-d0[u][2])*pa/dt; cnt[m['rec']]+=1; cmaxs[m['rec']]+=SPEED[m['name']]/t*pa
    for t_,d in S[1:]:
        st,miss,pf=d[u]
        per[m['rec']][st+('<'+miss.rstrip('+') if miss else '')]+=1
order=sorted(rate,key=lambda k:-need.get(recipe(k)[3][0],0))
for k in order:
    pn=recipe(k)[3][0]; tot=sum(per[k].values())
    top=', '.join('%s %d%%'%(s.replace('bob-',''),100*v/tot) for s,v in per[k].most_common(4))
    print('%-30s n=%2d made %7.2f need %7.2f max %7.1f | %s'%(k,cnt[k],rate[k],need.get(pn,0),cmaxs[k],top))
