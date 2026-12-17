import json,statistics as S
OUT=__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..")
a=json.load(open(OUT+"/analysis.json"))
bpm=a["brains_per_min"]; print("brains/min rows 12-60 mean %.2f (%.4f/s); first 10 rows %.1f"%(S.mean(bpm[11:]),S.mean(bpm[11:])/60,S.mean(bpm[:10])))
print("rows12-30 %.2f rows31-60 %.2f"%(S.mean(bpm[11:30]),S.mean(bpm[30:])))
B=[f for f in a["feeds"] if f["kind"]=="belt"]
print("\nBELT feeds sorted by ratio (steady rows 12-60). need10=design/1.05; dens = items per tile both lanes, full~8")
print("id item need10 flow ratio ratio_w3 lane1 lane2 dens_port dens_all nb")
for f in sorted(B,key=lambda f:f["ratio"]):
    print(f["id"],f["item"],"%.2f %.2f %.3f %.3f  %.2f %.2f  %s %s %d"%(f["need10"],f["flow_steady"],f["ratio"],f["ratio_w3"],f["lane1"],f["lane2"],"%.1f"%f["dens_port"] if f["dens_port"] is not None else "-","%.1f"%f["dens_all"] if f["dens_all"] is not None else "-",f["n_belt_tiles"]))
