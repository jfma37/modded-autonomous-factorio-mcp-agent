import json,statistics as S,collections
OUT=__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..")
a=json.load(open(OUT+"/analysis.json")); bpm=a["brains_per_min"]
print("brains/min by row:",bpm)
def slope(y,x0=11):
    xs=list(range(len(y)))[x0:] ; ys=y[x0:]; n=len(xs); mx=S.mean(xs); my=S.mean(ys)
    return sum((x-mx)*(v-my) for x,v in zip(xs,ys))/sum((x-mx)**2 for x in xs)
print("brain slope per row (rows12-60): %.4f /min -> over 49 rows %.2f brains/min"%(slope(bpm),slope(bpm)*48))
# feed flow trends
print("\nFEED flow trend (rows 12-60): first 15 vs last 15 mean, slope*48/need")
L=[]
for f in a["feeds"]:
    if f["kind"]!="belt": continue
    s=f["flow_series"][11:]; d=S.mean(s[-15:])-S.mean(s[:15])
    L.append((d/f["need10"],f["id"],f["item"],S.mean(s[:15]),S.mean(s[-15:]),f["need10"]))
for x in sorted(L)[:8]+sorted(L)[-5:]: print("id %d %s first %.2f last %.2f need %.2f  change %.1f%% of need"%(x[1],x[2],x[3],x[4],x[5],100*x[0]))
print("\nFEED density (port) trend: biggest changes")
D=[]
for f in a["feeds"]:
    if f["kind"]!="belt" or f["dens_port"] is None: continue
    s=[x for x in f["dens_series"][11:] if x is not None]
    D.append((S.mean(s[-15:])-S.mean(s[:15]),f["id"],f["item"],S.mean(s[:15]),S.mean(s[-15:])))
for x in sorted(D)[:5]+sorted(D)[-5:]: print("id %d %s dens first %.2f last %.2f (%+.2f)"%(x[1],x[2],x[3],x[4],x[0]))
print("\nFLUID feeds: port fill (steady mean), min, source fill, trend first15->last15")
for f in a["feeds"]:
    if f["kind"]!="fluid": continue
    p=f["fill_port_series"][11:]; s=f["fill_src_series"][11:]
    print("id %d %-26s need10 %.1f  port %.3f (min %.3f) src %s  port trend %.3f->%.3f"%(f["id"],f["fluid"],f["need10"],f["fill_port"],f["fill_port_min"],"%.3f(min %.3f)"%(f["fill_src"],f["fill_src_min"]) if f["fill_src"] is not None else "-",S.mean(p[:15]),S.mean(p[-15:])))
print("\nSEGMENTS (200): biggest fill drifts first15->last15 of rows12-60; also lowest fill")
rs=[]
for sg in a["segs"]:
    y=sg["fill"][11:]; rs.append((S.mean(y[-15:])-S.mean(y[:15]),sg["i"],sg["fluid"],sg["cap"],S.mean(y[:15]),S.mean(y[-15:]),min(y)))
for x in sorted(rs)[:8]+sorted(rs)[-8:]: print("seg %d %-24s cap %6d  %.3f -> %.3f (%+.3f) min %.3f"%(x[1],x[2],x[3],x[4],x[5],x[0],x[6]))
print("lowest mean fill:")
for x in sorted(rs,key=lambda x:x[5])[:10]: print("seg %d %-24s cap %6d  %.3f -> %.3f min %.3f"%(x[1],x[2],x[3],x[4],x[5],x[6]))
