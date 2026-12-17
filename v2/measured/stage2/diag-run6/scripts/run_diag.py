exec(open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "h.py")).read())
import time
SCRD=os.path.dirname(os.path.abspath(r"__SELF__")) if False else r"C:\projects\modded-bobs-automation-test\.claude\worktrees\stage2\v2\measured\stage2\diag-run6\scripts"
NWARM=int(sys.argv[1]) if len(sys.argv)>1 else 5
NROWS=int(sys.argv[2]) if len(sys.argv)>2 else 20
F=json.load(open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "feeds2.json")))
os.makedirs(OUT+"/rows",exist_ok=True)
def send(name,var):
    src=open(SCRD+"\\"+name).read()
    lua(r,"storage.%s={}"%var)
    for i in range(0,len(src),2500): lua(r,"storage.%s[#storage.%s+1]=[==[%s]==]"%(var,var,src[i:i+2500]))
    return lua(r,"local f,err=load(table.concat(storage.%s)) if not f then rcon.print(err) else local ok,e2=pcall(f) rcon.print(ok and 'loaded' or tostring(e2)) end"%var)
js=json.dumps({"feeds":[{k:f[k] for k in ("id","kind","wx","wy","sx","sy","items") if k in f} for f in F]},separators=(",",":"))
lua(r,"storage.cfgs={}")
for i in range(0,len(js),2500): lua(r,"storage.cfgs[#storage.cfgs+1]=[==[%s]==]"%js[i:i+2500])
lua(r,"game.tick_paused=true game.speed=1000")
print("tick",lua(r,"rcon.print(game.tick)"),flush=True)
print(send("setup.lua","srcs"),flush=True)
print(lua(r,"local D=storage.dr5 rcon.print(#D.feeds..' feeds '..#D.mach..' mach '..#D.segs..' segs')"))
print(send("handler.lua","srch"),flush=True)
chain=luaj(r,"local o={} for i,f in ipairs(storage.dr5.feeds) do local c={} if f.chain then for k,e in ipairs(f.chain) do c[k]=e.type=='transport-belt' and 'b' or (e.type=='underground-belt' and 'u' or '?') end end o[i]=table.concat(c) end rcon.print(helpers.table_to_json(o))")
dump("chain_types.json",chain)
dump("seg_index.json",luaj(r,"local o={} for i,sg in ipairs(storage.dr5.segs) do o[i]={sg.x,sg.y} end rcon.print(helpers.table_to_json(o))"))
dump("group_sizes.json",luaj(r,"rcon.print(helpers.table_to_json(storage.dr5.grpn))"))
dump("status_names.json",luaj(r,"rcon.print(helpers.table_to_json(storage.dr5.stat))"))
t0=time.time()
for m in range(NWARM):
    step_ticks(r,3600)
    print("warm-up minute",m+1,"tick",lua(r,"rcon.print(game.tick)"),"brains",lua(r,"rcon.print(storage.dr5.brains)"),"elapsed %.0fs"%(time.time()-t0),flush=True)
lua(r,"local D=storage.dr5 D.on=true D.ticks=0 D.newacc() D.brains0=D.brains rcon.print('on')")
for n in range(1,NROWS+1):
    step_ticks(r,3600)
    i=int(lua(r,"rcon.print(#storage.dr5.rows)"))
    assert i==n,(i,n)
    row={"tick":int(lua(r,"rcon.print(storage.dr5.rows[%d].tick)"%n)),"brains":int(lua(r,"rcon.print(storage.dr5.rows[%d].brains)"%n))}
    for part in ("feeds","grp","crafts","seg","fname","ln","fb","bs"):
        row[part]=luaj(r,"rcon.print(helpers.table_to_json(storage.dr5.rows[%d].%s))"%(n,part))
    row["ns"]=int(lua(r,"rcon.print(storage.dr5.rows[%d].ns)"%n)); row["nm"]=int(lua(r,"rcon.print(storage.dr5.rows[%d].nm)"%n))
    dump("rows/row_%02d.json"%n,row)
    print("row",n,"tick",row["tick"],"brains(cum)",row["brains"],"elapsed %.0fs"%(time.time()-t0),flush=True)
lua(r,"storage.dr5.on=false")
print("done",flush=True)
