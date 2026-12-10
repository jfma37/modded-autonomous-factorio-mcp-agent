import sys; sys.path.insert(0,'.')
from rc import rc
def runfile(r,path,**kw):
    code=open(path).read()
    for k,v in kw.items(): code=code.replace('$'+k,str(v))
    return r.run('/sc '+code.replace('\n',' '))
if __name__=='__main__':
    r=rc(); kw=dict(a.split('=',1) for a in sys.argv[2:]); print(runfile(r,sys.argv[1],**kw))
