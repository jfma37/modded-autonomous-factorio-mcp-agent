import json,statistics as S
OUT=__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..")
a=json.load(open(OUT+"/analysis.json"))
L=["# Feed points of the factory, run 5 copy, steady rows 12-60 (49 one-minute windows, brains 0.970 /s)","",
"need = design rate of the net / 1.05 (the factory was built for 1.05 /s, so this is the need at 1.0 /s). Fluid need is the LP wall total split evenly over the feeds of that fluid. Belt `delivered` = items per second passing the port tile (unique-id counter, every tick). `dens` = items per belt tile (both lanes) on the 3 belt tiles before the port, full = 8; a belt that is backed up shows 7-8, a freely flowing one 3-6, a thin one < 3.","",
"## Belt feeds (67), sorted by delivered / need","","| net | item | port tile | need /s | delivered /s | ratio | lane 1 / lane 2 | dens | state |","|---|---|---|---|---|---|---|---|---|"]
for f in sorted([f for f in a["feeds"] if f["kind"]=="belt"],key=lambda f:f["ratio"]):
    d=f["dens_port"]; st="backed up" if d is not None and d>=7 else ("flowing" if d is not None and d>=3 else "thin")
    if d is None: st="underground port"
    L.append("| %d | %s | %.1f, %.1f | %.2f | %.2f | %.3f | %.1f / %.1f | %s | %s |"%(f["id"],f["item"],f["world"][0],f["world"][1],f["need10"],f["flow_steady"],f["ratio"],f["lane1"],f["lane2"],"%.1f"%d if d is not None else "-",st))
L+=["","## Fluid feeds (31): fill of the pipe segment at the port and at the source end (first piece of the route)","","| net | fluid | port tile | need /s (even split) | fill at port (mean / min) | fill at source end (mean / min) |","|---|---|---|---|---|---|"]
for f in sorted([f for f in a["feeds"] if f["kind"]=="fluid"],key=lambda f:f["fill_port"]):
    L.append("| %d | %s | %.1f, %.1f | %.1f | %.3f / %.3f | %s |"%(f["id"],f["fluid"],f["world"][0],f["world"][1],f["need10"],f["fill_port"],f["fill_port_min"],"%.3f / %.3f"%(f["fill_src"],f["fill_src_min"]) if f["fill_src"] is not None else "-"))
open(OUT+"/feeds_table.md","w").write("\n".join(L)+"\n")
# groups table
ST=json.load(open(OUT+"/status_names.json"))
G=a["groups"]; L=["# Machine groups (steady rows 12-60). Shares of machine-samples taken every 6 ticks; shortage = share of samples in which the ingredient was below one craft's amount","","| group | n | crafts/s | working | other status | missing ingredient (share of samples) |","|---|---|---|---|---|---|"]
for k,g in sorted(G.items()):
    st=g["status"]; ns=g["n"]*600*49
    L.append("| %s | %d | %.2f | %.1f%% | %s | %s |"%(k,g["n"],g["crafts_s"],100*st.get("working",0)," ".join("%s %.1f%%"%(n,100*v) for n,v in st.items() if n!="working" and v>.005),", ".join("%s %.1f%%"%(i,100*c/ns) for i,c in sorted(g["shortage_samples"].items(),key=lambda x:-x[1])[:4] if c/ns>0.002)))
open(OUT+"/groups_table.md","w").write("\n".join(L)+"\n")
print("ok")
