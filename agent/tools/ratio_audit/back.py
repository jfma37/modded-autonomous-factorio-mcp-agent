import sys,math,collections; sys.path.insert(0,'.')
import flow,model
net=flow.net; item=sys.argv[1]; rec=sys.argv[2]
rev=collections.defaultdict(list)
for u,vs in net.out.items():
    for v in vs: rev[v].append(u)
# consumer pickup tiles
starts=[]
for m in flow.machines:
    if m['rec']!=rec: continue
    for e in flow.ii[m['un']]:
        if item in flow.items.get(e['un'],set()):
            px,py=map(float,e['pu'].split(',')); starts.append((math.floor(px),math.floor(py)))
print('pickups',sorted(set(starts)))
# BFS backwards over tiles (ignore lanes), record parent to print chain of tiles with direction changes
seen={}; q=collections.deque()
for t in set(starts):
    for ln in (0,1): seen[(t,ln)]=None; q.append((t,ln))
while q:
    u=q.popleft()
    for p in rev.get(u,[]):
        if p not in seen: seen[p]=u; q.append(p)
# producers reached
prod=[]
for m in flow.machines:
    if m['rec'] and model.recipe(m['rec'])[3][0]==item:
        for e in flow.io[m['un']]:
            dx,dy=map(float,e['dr'].split(',')); t=(math.floor(dx),math.floor(dy)); ln=net.lane_of_drop(t,dx,dy)
            if (t,ln) in seen: prod.append((m['y'],m['x'],ln))
print('producers reaching:',collections.Counter((y,ln) for y,x,ln in prod))
# print the path from one producer of each row
for row in sorted(set(p[0] for p in prod)):
    y,x,ln=[p for p in prod if p[0]==row][0]
    m=[mm for mm in flow.machines if mm['x']==x and mm['y']==y][0]
    e=flow.io[m['un']][0]; dx,dy=map(float,e['dr'].split(',')); u=((math.floor(dx),math.floor(dy)),ln)
    path=[]
    while u is not None:
        path.append(u); u=seen[u]
    tiles=[p[0] for p in path]
    keys=[]
    for i,t in enumerate(tiles):
        if i==0 or i==len(tiles)-1 or not isinstance(t[0],int): keys.append(str(t)+'L%d'%path[i][1]); continue
        a=tiles[i-1]; b=tiles[i+1]
        if isinstance(a[0],int) and isinstance(b[0],int) and (a[0]-t[0],a[1]-t[1])!=(t[0]-b[0],t[1]-b[1]): keys.append(str(t)+'L%d'%path[i][1])
    print('row',row,'->',' '.join(keys))
