"""For a world that was imported before import_bp.py enabled recipes: unlock every recipe the design uses (sulfur, sulfuric-acid)."""
from common import *

r = connect()
E = blueprint()["entities"]
names = sorted({e["recipe"] for e in E if "recipe" in e})
print(luaj(r, """local f=game.forces.player local o={} for _,n in pairs({%s}) do local rc=f.recipes[n] if rc and not rc.enabled then rc.enabled=true o[#o+1]=n end end
rcon.print(helpers.table_to_json(o))""" % ",".join("'%s'" % n for n in names)))
