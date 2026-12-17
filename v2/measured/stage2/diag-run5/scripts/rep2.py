import json,statistics as S,collections
OUT=__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..")
a=json.load(open(OUT+"/analysis.json"))
B=[f for f in a["feeds"] if f["kind"]=="belt"]
t=collections.defaultdict(lambda:[0,0,0,0,0])
for f in B:
    x=t[f["item"]]; x[0]+=f["need10"]; x[1]+=f["flow_steady"]; x[2]+=1; x[3]+=min(f["flow_steady"],f["need10"]); x[4]+=max(0,f["need10"]-f["flow_steady"])
print("item   total_need10 total_flow ratio feeds  sum(shortfall of short feeds)")
for k,v in sorted(t.items(),key=lambda kv:kv[1][1]/kv[1][0]): print("%-22s %8.1f %8.1f %.3f %2d  %.1f"%(k,v[0],v[1],v[1]/v[0],v[2],v[4]))
print()
G=a["groups"]
print("FACTORY groups (@F): n, crafts/s steady, working%, status shares >2%, shortage ingredients (samples share of all samples)")
for k,g in sorted(G.items(),key=lambda kv:-kv[1]["status"].get("working",0) if False else kv[0]):
    if not k.endswith("@F"): continue
    st=g["status"]; tot=sum(g["shortage_samples"].values())
    sh=", ".join("%s %.1f%%"%(i,100*c/ (sum(1 for _ in [0])*1) ) for i,c in []) 
    print("%-40s n=%3d c/s=%7.2f work=%5.1f%% %s | short: %s"%(k,g["n"],g["crafts_s"],100*st.get("working",0)," ".join("%s=%.0f%%"%(n,100*v) for n,v in st.items() if n!="working" and v>.02),", ".join("%s:%d"%(i,c) for i,c in sorted(g["shortage_samples"].items(),key=lambda x:-x[1])[:4])))
