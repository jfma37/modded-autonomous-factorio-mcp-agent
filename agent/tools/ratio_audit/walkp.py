import sys; sys.path.insert(0,'.')
from rc import rc; from runlua import runfile
r=rc()
x,y,n=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]) if len(sys.argv)>3 else 300
out=runfile(r,'walk.lua',X=x,Y=y,N=n).strip().split(' ')
# compress straight runs
prev=None; seg=[]
for tok in out:
    k=tok[0]; xy,c=tok[1:].split('=')
    px,py=map(int,xy.split(','))
    seg.append((k,px,py,c))
line=[]
i=0
while i<len(seg):
    j=i
    while j+1<len(seg) and seg[j+1][0]=='t' and seg[i][0]=='t' and (seg[j+1][1]==seg[i][1] or seg[j+1][2]==seg[i][2]) and abs(seg[j+1][1]-seg[j][1])+abs(seg[j+1][2]-seg[j][2])==1: j+=1
    a=seg[i]; b=seg[j]
    line.append('%s(%d,%d)%s'%(a[0],a[1],a[2],('->(%d,%d)'%(b[1],b[2])) if j>i else '')+'['+b[3]+']')
    i=j+1
print(' '.join(line))
