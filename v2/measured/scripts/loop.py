import os; HERE=os.path.dirname(os.path.abspath(__file__))
import sys,time
sys.path.insert(0,HERE)
from rc import conn,lua
r=conn()
secs=float(sys.argv[1]); t=time.time()
fuel=open(os.path.join(HERE,"fuel.lua")).read()
while time.time()-t<secs:
    r.run("/sc "+fuel); time.sleep(0.5)
print(lua(r,open(os.path.join(HERE,"probe.lua")).read()))
