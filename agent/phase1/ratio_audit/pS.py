import sys,math; sys.path.insert(0,'.')
from patch import *
def build(E):
    rm=[e['un'] for e in E if e['type']=='transport-belt' and (math.floor(e['x']),math.floor(e['y'])) in ((305,80),(306,80))]
    return rm,[splitter(305,80,'S')]
