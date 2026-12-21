"""Lane-level belt graph of the component area, built from the entity dump."""
import math,collections,sys
sys.path.insert(0,'.')
from model import load
D={0:(0,-1),4:(1,0),8:(0,1),12:(-1,0)}
LANE_CAP=37.5
def left_off(d): return D[(d-4)%16]
def right_off(d): return D[(d+4)%16]
class Net:
    def __init__(self,E):
        self.belt={}   # tile -> dict(kind, dir, name, ugtype, ent)
        for e in E:
            t=e['type']
            if t=='transport-belt':
                self.belt[(math.floor(e['x']),math.floor(e['y']))]=dict(kind='belt',dir=e['dir'],e=e)
            elif t=='underground-belt':
                self.belt[(math.floor(e['x']),math.floor(e['y']))]=dict(kind='ug',dir=e['dir'],ug=e['x2'],e=e)
            elif t=='splitter':
                d=e['dir']; x,y=e['x'],e['y']
                if d in (0,8): ts=[(math.floor(x-0.5),math.floor(y)),(math.floor(x+0.5),math.floor(y))]
                else: ts=[(math.floor(x),math.floor(y-0.5)),(math.floor(x),math.floor(y+0.5))]
                for tt in ts: self.belt[tt]=dict(kind='split',dir=d,e=e,pair=ts)
        self.build()
    def feeds_from_behind(self,b):
        """True if tile b has an entity behind it emitting straight into b."""
        nb=self.belt[b]; d=nb['dir']; bx,by=b; ox,oy=D[d]; a=(bx-ox,by-oy)
        na=self.belt.get(a)
        if not na or na['dir']!=d: return False
        if na['kind']=='ug' and na['ug']=='input': return False
        return True
    def side_feeders(self,b):
        nb=self.belt[b]; d=nb['dir']; out=[]
        for off in (left_off(d),right_off(d)):
            a=(b[0]+off[0],b[1]+off[1]); na=self.belt.get(a)
            if na and na['kind'] in('belt','split','ug') and not (na['kind']=='ug' and na['ug']=='input'):
                da=na['dir']; 
                if (a[0]+D[da][0],a[1]+D[da][1])==b: out.append((a,off))
        return out
    def build(self):
        self.out=collections.defaultdict(list)  # (tile,lane)->[(tile,lane)]
        self.splitnodes={}
        ugout={}
        for t,n in self.belt.items():
            if n['kind']=='ug' and n['ug']=='output': ugout[t]=n
        for t,n in self.belt.items():
            d=n['dir']; dx,dy=D[d]
            if n['kind']=='ug' and n['ug']=='input':
                # find partner
                for k in range(1,25):
                    q=(t[0]+dx*k,t[1]+dy*k); m=ugout.get(q)
                    if m and m['dir']==d and m['e']['name']==n['e']['name']:
                        for ln in (0,1): self.out[(t,ln)].append((q,ln))
                        break
                continue
            if n['kind']=='split':
                # each tile: lanes go to a shared splitter node then to either output tile
                key=n['e']['un']
                for ln in (0,1):
                    self.out[(t,ln)].append((('S',key),ln))
                    self.out[(('S',key),ln)].append((('O',t),ln))
                # output of this tile
                src=('O',t)
            else:
                src=t
            b=(t[0]+dx,t[1]+dy); nb=self.belt.get(b)
            if not nb: continue
            if nb['kind']=='split':
                if nb['dir']==d:
                    for ln in (0,1): self.out[(src,ln)].append((b,ln))
                continue
            if nb['kind']=='ug' and nb['ug']=='output':
                continue
            db=nb['dir']
            if db==d:
                for ln in (0,1): self.out[(src,ln)].append((b,ln))
            elif (db-d)%16 in (4,12):
                # perpendicular: curve or side-load
                if nb['kind']=='belt' and not self.feeds_from_behind(b) and len(self.side_feeders(b))==1:
                    for ln in (0,1): self.out[(src,ln)].append((b,ln))   # curve keeps lanes
                else:
                    off=(t[0]-b[0],t[1]-b[1])
                    lane=0 if off==left_off(db) else 1
                    for ln in (0,1): self.out[(src,ln)].append((b,lane))
    def lane_of_drop(self,t,px,py):
        n=self.belt.get(t)
        if not n: return None
        d=n['dir']; cx,cy=t[0]+0.5,t[1]+0.5
        lx,ly=left_off(d)
        return 0 if (px-cx)*lx+(py-cy)*ly>0 else 1
