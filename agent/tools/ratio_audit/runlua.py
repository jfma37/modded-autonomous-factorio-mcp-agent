import re, sys; sys.path.insert(0,'.')
from rc import rc
def runfile(r,path,**kw):
    code=open(path).read()
    for k,v in kw.items():
        # the placeholders stand for numbers or tables of numbers; anything else would run as Lua code
        if not re.fullmatch(r'[0-9eE.,{}+\- ]*',str(v)): raise ValueError(f'{k}={v!r}: only numbers and number tables are allowed')
        code=code.replace('$'+k,str(v))
    return r.run('/sc '+code.replace('\n',' '))
if __name__=='__main__':
    r=rc(); kw=dict(a.split('=',1) for a in sys.argv[2:]); print(runfile(r,sys.argv[1],**kw))
