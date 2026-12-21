ROOT=__import__('pathlib').Path(__file__).resolve().parents[3]
import sys; sys.path.insert(0,str(ROOT/'agent'))
from mcp_server.rcon import Rcon
from pathlib import Path
def rc(): return Rcon(password=(ROOT/'.rcon-password').read_text().strip())
def lua(r,code): return r.run('/sc '+code)
if __name__=='__main__':
    r=rc(); print(lua(r,'rcon.print(game.tick.." "..game.speed.." "..script.level.level_name.." players="..#game.connected_players)'))
    print(lua(r,'local t={} for n,tc in pairs(game.forces.player.technologies) do if string.find(n,"inserter") then t[#t+1]=n.."="..tostring(tc.researched) end end table.sort(t) rcon.print(table.concat(t," ")) rcon.print("bulk="..game.forces.player.bulk_inserter_capacity_bonus.." ins="..game.forces.player.inserter_stack_size_bonus.." belt="..game.forces.player.belt_stack_size_bonus)'))
