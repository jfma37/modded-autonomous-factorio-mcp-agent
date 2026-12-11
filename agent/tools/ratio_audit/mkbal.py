"""Line balancing table from anal.py outputs: python mkbal.py meas_d5.txt meas_d7.txt ..."""
import re,sys
def load(f):
    d={}
    for l in open(f,encoding='utf-8',errors='replace'):
        m=re.match(r'^(\S+)\s+n=\s*(\d+) made\s+([\d.]+) need\s+([\d.]+) max\s+([\d.]+) \| (.*)$',l.strip())
        if m: d[m.group(1)]=dict(n=int(m.group(2)),made=float(m.group(3)),need=float(m.group(4)),max=float(m.group(5)),st=m.group(6))
        m=re.match(r'^window game s ([\d.]+)',l.strip())
        if m: d['_w']=float(m.group(1))
    return d
fs=sys.argv[1:]; D=[load(f) for f in fs]
last=D[-1]
print('| Item | Need /s | Machines | Machine cap /s | '+' | '.join('%s /s (%d game s)'%(f.split('_')[1].split('.')[0],round(d.get('_w',0))) for f,d in zip(fs,D))+' | % of need (last) | Main wait (last window) |')
print('|---|---|---|---|'+'---|'*len(D)+'---|---|')
for k,v in last.items():
    if k.startswith('_'): continue
    st=v['st']; waits=[s for s in st.split(', ') if 'shortage' in s]
    w=waits[0].replace('item_ingredient_shortage<','short of ') if waits else '-'
    print('| %s | %.1f | %d | %.1f | %s | %d%% | %s |'%(k.replace('bob-',''),v['need'],v['n'],v['max'],' | '.join(('%.2f'%d[k]['made']) if k in d else '' for d in D),round(100*v['made']/v['need']),w))
