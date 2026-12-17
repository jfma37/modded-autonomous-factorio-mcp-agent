import json,collections
OUT=__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..")
W=[json.load(open(OUT+"/window_%d.json"%i)) for i in (1,2,3)]
names=W[0]["names"]
def nd(d):
    return {str(i+1):v for i,v in enumerate(d) if v is not None} if isinstance(d,list) else d
def sn(k): return names.get(str(k),str(k))
INS=[(x,y) for y in (234.5,235.5) for x in (227.5,229.5,232.5,234.5)]
INSN={227.5:"NaOH->228.5 (E lane)",229.5:"BAUXITE 230.5->228.5 (W lane)",232.5:"NaOH 231.5->233.5 (E lane)",234.5:"BAUXITE 235.5->233.5 (W lane)"}
for w in W:
    T=w["ticks"]; s=T/60
    print("\n=== window",w["window"],"ticks",T,"mined bauxite %.2f/s"%(w["mined"]/s))
    print("drills:",[{sn(k):round(v/T,3) for k,v in d.items()} for d in map(nd,w["dst"])])
    print("alumina crafts/s total %.2f ; per machine min %.2f max %.2f"%(sum(a["crafts"] for a in w["alu"])/s,min(a["crafts"] for a in w["alu"])/s,max(a["crafts"] for a in w["alu"])/s))
    for i,(x,y) in enumerate(INS):
        st={sn(k):round(v/T,3) for k,v in nd(w["ist"][i]).items()}
        print(" ins %s y%s: %.2f items/s, %.2f swings/s, avg %.2f/swing, status %s hist %s"%(x,y,w["im"][i]/s,w["isw"][i]/s,w["im"][i]/max(1,w["isw"][i]),st,dict(sorted((int(k),v) for k,v in nd(w["ihist"][i]).items()))))
    for p in w["pts"]:
        nb=[round(v/s,2) for v in p["nb"]]; nn=[round(v/s,2) for v in p["nn"]]
        print(" flow %-28s bauxite l1 %5.2f l2 %5.2f = %5.2f /s | other(NaOH) l1 %5.2f l2 %5.2f"%(p["name"],nb[0],nb[1],sum(nb),nn[0],nn[1]))
