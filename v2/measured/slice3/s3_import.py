"""Slice 3 game test, step 2/3: import plant block and harness with raise_built, report counts."""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from rc import conn, lua
GEN = os.path.join(HERE, "..", "..", "gen")
r = conn()
which, x, y = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
bp = open(os.path.join(GEN, which)).read().strip()
code = '''
local s=game.surfaces.nauvis
s.request_to_generate_chunks({%f,%f},8) s.force_generate_chunk_requests()
local inv=game.create_inventory(1) local st=inv[1] st.set_stack{name="blueprint"}
local rc=st.import_stack("%s")
if rc~=0 then rcon.print("import code "..rc) return end
local gh=st.build_blueprint{surface=s,force=game.forces.player,position={%f,%f},build_mode=defines.build_mode.forced,raise_built=true}
local n,rev=#gh,0
for _,g in pairs(gh) do if g.valid and g.type=="entity-ghost" then local _,e=g.revive{raise_revive=true} if e then rev=rev+1 end end end
inv.destroy()
rcon.print("ghosts "..n.." revived "..rev)
''' % (x, y, bp, x, y)
print(lua(r, code))
