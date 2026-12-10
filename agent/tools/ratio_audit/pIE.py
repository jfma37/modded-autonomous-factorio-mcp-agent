import sys; sys.path.insert(0,'.')
from patch import *
def build(E):
    rm=[];new=[]
    for e in E:
        if e['type']=='transport-belt' and (e['x'],e['y']) in ((374.5,115.5),(374.5,119.5)): rm.append(e['un'])
    for row in (115,119):
        new+=[ug(374,row,'E','input'),ug(376,row,'E','output'),belt(377,row,'S'),belt(377,row+1,'W'),belt(376,row+1,'W')]
    return rm,new
