import json,collections
OUT=__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..")
W=[json.load(open(OUT+"/window_%d.json"%i)) for i in (1,2,3)]
def nd(d): return {str(i+1):v for i,v in enumerate(d) if v is not None} if isinstance(d,list) else d
# average over windows of per-snapshot counts
for k in W[0]["dens"]:
    pos=W[0]["pathpos"][k]
    print("\n##",k)
    for j,p in enumerate(pos):
        row=[]
        for ln in range(1,5):
            v=[]
            for w in W:
                d=nd(w["dens"][k][j]) if not isinstance(w["dens"][k],dict) else w["dens"][k][str(j+1)]
                d=nd(d) if isinstance(d,list) else d
                a=d.get(str(ln)) if isinstance(d,dict) else None
                if a: v.append((a["bx"]/w["snaps"],a["na"]/w["snaps"],a["all"]/w["snaps"]))
            if v: row.append("L%d bx%.2f na%.2f"%(ln,sum(x[0] for x in v)/len(v),sum(x[1] for x in v)/len(v)))
        print(" ",p," | ".join(row))
