import sys,time,os,json; sys.path.insert(0,'.')
from rc import rc
from runlua import runfile
import live
from pathlib import Path
p=str(Path(__file__).resolve().parents[3]/'factorio-test'/'script-output'/'mstat.txt')
if os.path.exists(p): os.remove(p)
r=rc()
n=int(sys.argv[1]); speed=int(sys.argv[2]) if len(sys.argv)>2 else 8; tag=sys.argv[3] if len(sys.argv)>3 else 'base'
runfile(r,'mstat.lua'); 
r.call('set_speed',speed)
for i in range(n):
    time.sleep(1.0); runfile(r,'mstat.lua')
r.call('set_speed',1)
pr=live.prod('one_minute'); pr10=live.prod('ten_minutes')
json.dump({'one_minute':pr,'ten_minutes':pr10},open('prod_%s.json'%tag,'w'),indent=1)
import shutil; shutil.copy(p,'mstat_%s.txt'%tag)
print('done')
