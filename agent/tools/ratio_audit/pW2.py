import sys,math; sys.path.insert(0,'.')
from patch import *
def build(E):
    rm=[e['un'] for e in E if e['type']=='transport-belt' and (math.floor(e['x']),math.floor(e['y'])) in ((322,126),(324,125))]
    new=[ug(322,126,'N','input'),ug(322,124,'N','output'),belt(322,123,'E'),belt(323,123,'S'),belt(323,124,'E'),splitter(324,124,'E')]
    return rm,new
