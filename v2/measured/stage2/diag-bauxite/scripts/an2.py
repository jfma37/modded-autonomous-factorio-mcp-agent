import json,collections
OUT=__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..")
W=[json.load(open(OUT+"/window_%d.json"%i)) for i in (1,2,3)]
def nd(d): return {str(i+1):v for i,v in enumerate(d) if v is not None} if isinstance(d,list) else d
names=W[0]["names"]
print("== alumina machines per position (mean of 3 windows)")
rows=[]
for i,a in enumerate(W[0]["alu"]):
    T=W[0]["ticks"]
    sh=sum(nd(w["mst"][i]).get(str([k for k,v in names.items() if v=='item_ingredient_shortage'][0]),0) for w in W)/(3*T)
    bx=sum(w["mbx"][i]/w["snaps"] for w in W)/3
    na=sum(w["mna"][i]/w["snaps"] for w in W)/3
    z=sum(w["mbx0"][i]/w["snaps"] for w in W)/3
    cr=sum(w["alu"][i]["crafts"]/60 for w in W)/3
    rows.append((a["x"],a["y"],cr,sh,bx,na,z))
for r in sorted(rows): print("x%.1f y%.1f crafts/s %.2f shortage %.3f bauxite_in_input %.2f NaOH_in_input %.2f snaps_with_0_bauxite %.2f"%r)
print("total crafts/s", sum(r[2] for r in rows))
for col in (225.5,232.5):
    rr=[r for r in rows if r[0]==col]; print(col,len(rr),"crafts/s %.2f"%sum(r[2] for r in rr))
print("\n== HCl")
for w in W:
    s=w["ticks"]/60
    print(" window",w["window"],"segments fill (mean,min,max):",[(round(h["sum"]/h["n"],3),round(h["min"],3),round(h["max"],3)) for h in w["hseg"]])
    for k,g in w["grp"].items():
        st={names[a]:round(b/(g["n"]*w["ticks"]),4) for a,b in nd(g["st"]).items()}
        print("   ",k,"machines",g["n"],"crafts/s %.2f"%(g["crafts"]/s),st)
    print("    HCl fluid stats made/used per s: %.1f / %.1f (cumulative counters)"%(w["hclflow"]["made"],w["hclflow"]["used"]))
