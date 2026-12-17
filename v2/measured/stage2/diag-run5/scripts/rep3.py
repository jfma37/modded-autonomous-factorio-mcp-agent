import json,statistics as S,collections
OUT=__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..")
a=json.load(open(OUT+"/analysis.json")); G=a["groups"]
print("STAGE 2 groups: n, crafts/s, working, other status >3%, top shortage")
for k,g in sorted(G.items()):
    if not k.endswith("@S"): continue
    st=g["status"]; ns=g["n"]*600*49
    print("%-40s n=%3d c/s=%8.2f work=%5.1f%% %s | short: %s"%(k,g["n"],g["crafts_s"],100*st.get("working",0)," ".join("%s=%.0f%%"%(n,100*v) for n,v in st.items() if n!="working" and v>.03),", ".join("%s:%.1f%%"%(i,100*c/ns) for i,c in sorted(g["shortage_samples"].items(),key=lambda x:-x[1])[:3])))
