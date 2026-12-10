import sys,time,json,collections; sys.path.insert(0,'.')
from rc import rc
from runlua import runfile
r=rc()
ITEMS=["bob-robot-brain-4","bob-advanced-processing-unit","processing-unit","cp-processing-board","advanced-circuit","electronic-circuit","bob-electronic-components","bob-basic-electronic-components","bob-integrated-electronics","bob-tinned-copper-cable","copper-cable","bob-silicon-wafer","bob-solder","cp-advanced-processing-board","cp-electronic-circuit-board","cp-advanced-circuit-board","bob-superior-circuit-board","bob-processing-electronics","bob-circuit-board","bob-basic-circuit-board","bob-multi-layer-circuit-board","bob-gilded-copper-cable","bob-wooden-board","bob-phenolic-board","bob-fibreglass-board","bob-module-case"]
def prod(prec='ten_minutes',cat='input'):
    lua='local st=game.forces.player.get_item_production_statistics(game.surfaces.nauvis) local o={} for _,n in pairs({%s}) do local f=st.get_flow_count{name=n,category="%s",precision_index=defines.flow_precision_index.%s,count=false} o[#o+1]=n.."="..string.format("%%.3f",f/60) end rcon.print(table.concat(o,";"))'%(",".join('"%s"'%i for i in ITEMS),cat,prec)
    out=r.run('/sc '+lua).strip()
    return {k:float(v) for k,v in (x.split('=') for x in out.split(';'))}
if __name__=='__main__':
    prec=sys.argv[1] if len(sys.argv)>1 else 'one_minute'
    print(json.dumps(prod(prec)))
