import os; HERE=os.path.dirname(os.path.abspath(__file__))
import sys
sys.path.insert(0,os.path.join(HERE,"..","..","..","agent"))
from mcp_server.rcon import Rcon
def conn():
    r=Rcon("127.0.0.1",27016,open(os.path.join(HERE,"..","..","..",".rcon-password")).read().strip())
    r.run("/sc local x=1"); return r
def lua(r,code): return r.run("/sc "+code)
if __name__=="__main__":
    r=conn(); print(lua(r,sys.stdin.read()))
