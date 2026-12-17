exec(open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "h.py")).read())
import time
NR=int(sys.argv[1])
os.makedirs(OUT+"/rows",exist_ok=True)
lua(r,"game.tick_paused=true game.speed=1000 local D=storage.dr5 D.on=true D.newacc() D.ticks=0 rcon.print('on')")
t0=time.time()
for k in range(NR):
    step_ticks(r,3600)
    n=int(lua(r,"rcon.print(#storage.dr5.rows)"))
    row={"tick":int(lua(r,"rcon.print(storage.dr5.rows[%d].tick)"%n)),"brains":int(lua(r,"rcon.print(storage.dr5.rows[%d].brains)"%n))}
    for part in ("feeds","grp","crafts","seg","fname"):
        row[part]=luaj(r,"rcon.print(helpers.table_to_json(storage.dr5.rows[%d].%s))"%(n,part))
    row["ns"]=int(lua(r,"rcon.print(storage.dr5.rows[%d].ns)"%n)); row["nm"]=int(lua(r,"rcon.print(storage.dr5.rows[%d].nm)"%n))
    dump("rows/row_%02d.json"%n,row)
    print("row",n,"tick",row["tick"],"brains(cum)",row["brains"],"elapsed %.0fs"%(time.time()-t0),flush=True)
lua(r,"storage.dr5.on=false")
print("done",flush=True)
