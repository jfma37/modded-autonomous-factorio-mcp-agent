"""Top-up for the crude oil spots: sampler.py / run.py call topup(r) every 10 game seconds so the five spots stay at the planned 100% yield (300,000).
Without it the spots fall to the infinite floor (60,000, 20% yield) in about 2.5 game hours (round 3 result). Only spots inside common.AREA are touched. Standalone: topup_crude.py [amount] [--whole-surface]."""
from common import *


def topup(r, amount=300000, area=AREA):
    """area=None edits every crude-oil patch on Nauvis (explicit opt-in only)."""
    where = "" if area is None else ",area={{%d,%d},{%d,%d}}" % (area[0] + area[1])
    return int(lua(r, """local n=0 for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{name='crude-oil'%s}) do if e.amount<%d then e.amount=%d n=n+1 end end rcon.print(n)""" % (where, amount, amount)))


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser(description="Refill crude-oil spots")
    ap.add_argument("amount", nargs="?", type=int, default=300000)
    ap.add_argument("--whole-surface", action="store_true", help="also refill crude oil outside the stage 2 area")
    a = ap.parse_args()
    print(topup(connect(), a.amount, None if a.whole_surface else AREA))
