import sys,math; sys.path.insert(0,'.')
from patch import *
def build(E):
    rm=[e['un'] for e in E if e['type']=='transport-belt' and (math.floor(e['x']),math.floor(e['y']))==(317,128)]
    new=[ug(317,128,'E','input'),ug(319,128,'E','output'),belt(320,128,'S'),belt(320,129,'W'),belt(319,129,'W')]
    return rm,new
