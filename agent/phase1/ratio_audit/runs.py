import sys,math; sys.path.insert(0,'.')
import model
from patch import tiles
E=model.load(sys.argv[5] if len(sys.argv)>5 else 'comp.txt')
x0,y0,x1,y1=map(int,sys.argv[1:5])
occ={}
AR={0:'^',4:'>',8:'v',12:'<'}
for e in E:
    t=e['type']
    if t=='lamp': continue
    if t=='transport-belt': c=AR[e['dir']]
    elif t=='underground-belt': c=('U' if e['x2']=='input' else 'u')+AR[e['dir']]
    elif t=='splitter': c='S'+AR[e['dir']]
    elif t=='inserter': c='i'
    elif t=='assembling-machine': c='['+(e['rec'] or '?').replace('bob-','')[:6]+']'
    elif 'pipe' in t: c='='
    else: c=t[:3]
    for q in tiles(e): occ[q]=c
for y in range(y0,y1):
    out=[];x=x0
    while x<x1:
        c=occ.get((x,y))
        if c is None: x+=1; continue
        s=x
        while x+1<x1 and occ.get((x+1,y))==c: x+=1
        out.append(('%d'%s if s==x else '%d-%d'%(s,x))+c)
        x+=1
    print(y,' '.join(out))
