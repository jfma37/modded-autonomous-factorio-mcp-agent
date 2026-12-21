import sys; sys.path.insert(0,'.')
from patch import *
EX,LEX='bob-express-inserter','long-bob-express-inserter'
DOUBLER=[175146,175147,175148,175149,175150,175151,175152,175153,175154,175155,175156,175157,175158,175159,175160]
def build(E):
    new=[]; rm=list(DOUBLER)
    # straight row-B tinned column through the old doubler
    new+=run(306,26,'S',6)
    # row C: 3 tinned machines
    for i,cx in enumerate((292,295,298)):
        new.append(mach('bob-electronics-machine-3',cx,29,'bob-tinned-copper-cable'))
        new.append(ins(EX,cx+0.5,27.5,(cx+0.5,28.5),(cx+0.5,26.30078125 if i%2==0 else 26.6953125)))      # output
        new.append(ins(LEX,cx-0.5,30.5,(cx-0.5,32.5),(cx-0.5,28.30078125)))                       # far belt (cable)
        new.append(ins(EX,cx+0.5,30.5,(cx+0.5,31.5),(cx+0.5,29.30078125)))                         # near belt (tin)
    # output belt row 26 -> under x304..308 -> east
    new+=run(291,26,'E',12)            # x 291..302
    new.append(ug(303,26,'E','input')); new.append(ug(309,26,'E','output'))
    new+=run(310,26,'E',13)            # 310..322
    new+=run(323,26,'S',13)            # 323, 26..38
    new.append(ug(323,39,'S','input')); new.append(ug(323,41,'S','output'))
    new+=run(323,42,'S',5)             # 42..46
    new+=[belt(323,47,'E'),belt(324,47,'E'),ug(325,47,'E','input'),ug(329,47,'E','output'),belt(330,47,'E'),belt(331,47,'E'),belt(332,47,'E'),belt(333,47,'S')]
    new.append(splitter(333,48,'S'))
    # tin: extend row-B far belt end (303,23) down x 304 to row 31, then west
    new+=run(304,23,'S',8)             # 23..30
    new.append(belt(304,31,'W')); new+=run(303,31,'W',14)   # 303..290
    # cable: splitter on row 38, branch up x 304 to row 32, then west
    new.append(splitter(305,37,'W'))
    new+=[belt(304,37,'N'),belt(304,36,'N'),belt(304,35,'N'),belt(304,34,'N'),belt(304,33,'N'),belt(304,32,'W')]
    new+=run(303,32,'W',14)
    # removals: belts replaced by splitters
    for e in E:
        if e['type']=='transport-belt' and (e['x'],e['y']) in ((334.5,48.5),(305.5,38.5)): rm.append(e['un'])
    return rm,new
