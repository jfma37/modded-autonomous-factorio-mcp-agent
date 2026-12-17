import json,glob,os,collections,statistics as S
OUT=__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..")
F=json.load(open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "feeds2.json")))
rows=[json.load(open(f)) for f in sorted(glob.glob(OUT+"/rows/row_*.json"))]
CT=json.load(open(OUT+"/chain_types.json")); GS=json.load(open(OUT+"/group_sizes.json")); ST=json.load(open(OUT+"/status_names.json"))
RC=json.load(open(OUT+"/recipes_run5.json")) if os.path.exists(OUT+"/recipes_run5.json") else {}
N=len(rows)
def fixd(d): return {str(i+1):v for i,v in enumerate(d)} if isinstance(d,list) else d
bpm=[rows[i]["brains"]-(rows[i-1]["brains"] if i else 289) for i in range(N)]
STEADY=[i for i in range(N) if i>=2]            # rows 12.. (buffers drained, see brains per minute)
W3=[i for i in STEADY][:3]                        # the three 60 s windows
res={"brains_per_min":bpm}
def feedrow(i,j): return rows[i]["feeds"][j]
# ---- A. feeds
fe=[]
for j,f in enumerate(F):
    item=f["items"][0]; need=f["need10"][item]; design=f["rate"][item]
    o={"id":f["id"],"kind":f["kind"],"item":item,"need10":need,"design105":design,"world":(f["wx"],f["wy"]),"dst":f["dst"]}
    if f["kind"]=="belt":
        flows=[(sum(feedrow(i,j)["nb"]))/60.0 for i in range(N)]
        lane=[[feedrow(i,j)["nb"][0]/60.0,feedrow(i,j)["nb"][1]/60.0] for i in range(N)]
        foreign=sum(sum(feedrow(i,j)["nn"]) for i in range(N))
        o["flow_steady"]=S.mean(flows[i] for i in STEADY); o["flow_first10"]=S.mean(flows[:10]); o["flow_w3"]=S.mean(flows[i] for i in W3)
        o["flow_series"]=flows
        o["lane1"]=S.mean(l[0] for l in (lane[i] for i in STEADY)); o["lane2"]=S.mean(l[1] for l in (lane[i] for i in STEADY))
        o["foreign_items"]=foreign
        ct=CT[j]; bidx=[k for k,c in enumerate(ct) if c=="b"]
        def dens(i,ks): 
            r=rows[i]; d=r["feeds"][j]["dens"]; ns=r["ns"]
            return [d[k]/ns for k in ks] if ks else []
        port=bidx[:3]; allb=bidx
        o["n_belt_tiles"]=len(allb)
        o["dens_port"]=S.mean(x for i in STEADY for x in dens(i,port)) if port else None   # items per tile (both lanes), full about 8
        o["dens_all"]=S.mean(x for i in STEADY for x in dens(i,allb)) if allb else None
        o["dens_series"]=[S.mean(dens(i,port)) if port else None for i in range(N)]
        o["ratio"]=o["flow_steady"]/need; o["ratio_w3"]=o["flow_w3"]/need
    else:
        o["fluid"]=rows[0]["fname"].get(str(j+1)) or item
        fp=[feedrow(i,j)["fl"] for i in range(N)]; fs=[feedrow(i,j)["fls"] for i in range(N)]
        ns=[rows[i]["ns"] for i in range(N)]
        o["fill_port"]=S.mean(fp[i][0]/ns[i] for i in STEADY); o["fill_port_min"]=min(fp[i][1] for i in STEADY)
        o["fill_src"]=S.mean(fs[i][0]/ns[i] for i in STEADY) if f.get("sx") else None; o["fill_src_min"]=min(fs[i][1] for i in STEADY) if f.get("sx") else None
        o["fill_port_series"]=[fp[i][0]/ns[i] for i in range(N)]; o["fill_src_series"]=[fs[i][0]/ns[i] for i in range(N)]
    fe.append(o)
res["feeds"]=fe
# ---- B. groups
G={}
for key in GS:
    st=collections.Counter(); sh=collections.Counter()
    for i in STEADY:
        g=rows[i]["grp"].get(key)
        if not g: continue
        for k,v in fixd(g["st"]).items(): st[ST.get(k,k)]+=v
        for k,v in (g["sh"] if isinstance(g["sh"],dict) else {}).items(): sh[k]+=v
    tot=sum(st.values()) or 1
    c0=rows[STEADY[0]-1]["crafts"].get(key,0); c1=rows[-1]["crafts"].get(key,0)
    secs=60.0*(N-STEADY[0])
    cs=[(rows[i]["crafts"].get(key,0)-rows[i-1]["crafts"].get(key,0))/60.0 for i in range(1,N)]
    G[key]={"n":GS[key],"status":{k:v/tot for k,v in st.items()},"shortage_samples":dict(sh),"crafts_s":(c1-c0)/secs,"crafts_series":cs}
res["groups"]=G
# ---- C. segments
sg=[]
seg0=rows[0]["seg"]
for k in range(len(seg0)):
    fl=[r["seg"][k] for r in rows]
    cap=fl[0][1]
    fill=[(x[2]/cap if cap else 0) for x in fl]
    sg.append({"i":k+1,"fluid":fl[0][0],"cap":cap,"fill":fill})
res["segs"]=sg
json.dump(res,open(OUT+"/analysis.json","w"))
print("rows",N,"steady rows",len(STEADY),"brains/min last",bpm[-8:])
