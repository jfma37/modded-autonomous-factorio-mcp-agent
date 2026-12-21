import sys,importlib; sys.path.insert(0,'.')
from rc import rc
import model
from patch import remove,place,apply,validate
import shutil
r=rc(); E=model.load(); shutil.copy("comp.txt","comp_pre_"+"_".join(sys.argv[1:])+".txt")
for mn in sys.argv[1:]:
    a,b=importlib.import_module(mn).build(E)
    assert not validate(apply(E,a,b),b)
    print(mn,'removed',remove(r,a),'of',len(a),place(r,b))
