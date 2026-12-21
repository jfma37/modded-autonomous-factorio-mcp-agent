import sys,math; sys.path.insert(0,'.')
from patch import *
STAGES=[(-5,(365,367)),(-4,(366,368)),(-3,(365,367)),(-2,(366,368))]
def build(E,stages=STAGES):
    want=set()
    for row,xs in stages:
        for x in xs: want|={(x,row),(x+1,row)}
    rm=[e['un'] for e in E if e['type']=='transport-belt' and (math.floor(e['x']),math.floor(e['y'])) in want]
    new=[splitter(x,row,'S') for row,xs in stages for x in xs]
    return rm,new
