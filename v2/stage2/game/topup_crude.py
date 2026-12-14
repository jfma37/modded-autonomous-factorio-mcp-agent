"""Top-up for the crude oil spots: sampler.py / run.py call topup(r) every 10 game seconds so the five spots stay at the planned 100% yield (300,000).
Without it the spots fall to the infinite floor (60,000, 20% yield) in about 2.5 game hours (round 3 result). Standalone: topup_crude.py [amount]."""
from common import *


def topup(r, amount=300000):
    return int(lua(r, """local n=0 for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{name='crude-oil'}) do if e.amount<%d then e.amount=%d n=n+1 end end rcon.print(n)""" % (amount, amount)))


if __name__ == "__main__":
    print(topup(connect(), int(sys.argv[1]) if len(sys.argv) > 1 else 300000))
