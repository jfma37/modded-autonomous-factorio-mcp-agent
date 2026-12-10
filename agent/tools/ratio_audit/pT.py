import sys,math; sys.path.insert(0,'.')
from patch import *
def build(E):
    rm=[e['un'] for e in E if e['type']=='transport-belt' and (math.floor(e['x']),math.floor(e['y'])) in ((306,21),(307,21))]
    return rm,[splitter(306,21,'S')]
