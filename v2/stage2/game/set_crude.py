"""Set the amount of every crude oil spot in the running world (default 30,000,000 = 10,000% yield at the start; depletes toward the infinite minimum, 20%).
Usage: set_crude.py [amount]. Use on a world that was painted with 300,000 (round 2)."""
from common import *

r = connect()
amt = int(sys.argv[1]) if len(sys.argv) > 1 else 30000000
print(luaj(r, """local o={} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{name='crude-oil'}) do o[#o+1]={x=e.position.x,y=e.position.y,before=e.amount} e.amount=%d end
rcon.print(helpers.table_to_json(o))""" % amt))
