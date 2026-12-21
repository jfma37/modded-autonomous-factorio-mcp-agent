import sys,math; sys.path.insert(0,'.')
from patch import *
def build(E):
    new=[]
    new+=run(636,235,'E',5)                 # row 235 -> x 640
    new+=run(637,236,'E',5)                 # row 236 -> x 641
    new+=[ug(637,241,'E','input'),ug(639,241,'E','output'),belt(640,241,'E'),belt(641,241,'E')]
    new+=[belt(636,242,'E'),ug(637,242,'E','input'),ug(639,242,'E','output'),belt(640,242,'E')]
    new.append(mach('bob-electronics-machine-3',641,239,'bob-robot-brain-4'))
    new+=[ins('long-fast-inserter',640.5,237.5,(640.5,235.5),(640.5,239.69921875),0),
          ins('fast-inserter',641.5,237.5,(641.5,236.5),(641.5,238.69921875),0),
          ins('long-fast-inserter',640.5,240.5,(640.5,242.5),(640.5,238.30078125),8),
          ins('fast-inserter',641.5,240.5,(641.5,241.5),(641.5,239.30078125),8),
          ins('fast-inserter',639.5,239.5,(640.5,239.5),(638.30078125,239.5),4)]
    return [],new
