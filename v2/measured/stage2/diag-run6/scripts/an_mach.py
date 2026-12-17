import json,collections,sys
ST=json.load(open('status_names.json')); M=json.load(open(sys.argv[1] if len(sys.argv)>1 and sys.argv[1].endswith('.json') else 'machines_chain.json'))
def fx(d): return {str(i+1):v for i,v in enumerate(d)} if isinstance(d,list) else d
by=collections.defaultdict(list)
for k,x,y,n,st,sh in M: by[k].append((x,y,n,fx(st),sh if isinstance(sh,dict) else {}))
SHORT={'item_ingredient_shortage','fluid_ingredient_shortage'}
def line(x,y,n,st,sh):
    s={ST[a]:b/n for a,b in st.items()}
    return '  (%.1f,%.1f) work %.3f short %.3f full %.3f  %s'%(x,y,s.get('working',0),sum(v for a,v in s.items() if a in SHORT),s.get('full_output',0),{a:round(b/n,3) for a,b in sh.items()})
if __name__=='__main__':
    for k in [a for a in sys.argv[1:] if not a.endswith('.json')]:
        print('==',k)
        for t in sorted(by[k],key=lambda t:(t[0],t[1])): print(line(*t))
