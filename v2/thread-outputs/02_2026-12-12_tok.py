#!/usr/bin/env python3
"""Token-saving helpers. Estimates use chars/token: prose 4.0, json 2.8, base64 blueprint 1.4.
  tok.py scan DIR [--min N]     table of files by estimated tokens (find what NOT to read)
  tok.py sec FILE.md [HEADING]  list headings with token cost, or print one section only
  tok.py bp FILE_OR_STRING      decode a 0e... blueprint/book into a compact summary (entity counts, bbox)
  tok.py tail CMD...            run a command, print only head/tail + line count (cap ~60 lines)
"""
import sys, os, re, json, zlib, base64, subprocess, collections
def est(path_or_text, text=None):
    t = text if text is not None else open(path_or_text, errors='ignore').read()
    if re.fullmatch(r'\s*0e[A-Za-z0-9+/=\s]+', t[:200000] if len(t)<200000 else t[:200000]): r = 1.4
    elif str(path_or_text).endswith('.json'): r = 2.8
    else: r = 4.0
    return int(len(t)/r)
def scan(d, mn=500):
    rows=[]
    for root,ds,fs in os.walk(d):
        ds[:] = [x for x in ds if x not in ('.git','__pycache__','.venv','saves')]
        for f in fs:
            p=os.path.join(root,f)
            if f.endswith(('.png','.zip','.pyc','.dat')): continue
            try: rows.append((est(p),os.path.getsize(p),p))
            except Exception: pass
    rows.sort(reverse=True); tot=sum(r[0] for r in rows)
    print(f'{"tokens":>9} {"bytes":>9}  file   (total {tot:,} tokens, {len(rows)} files)')
    for t,b,p in rows:
        if t>=mn: print(f'{t:>9,} {b:>9,}  {p}')
def sec(p, h=None):
    L=open(p).read().split('\n'); idx=[(i,l) for i,l in enumerate(L) if re.match(r'#{1,4} ',l)]
    if h is None:
        for n,(i,l) in enumerate(idx):
            j=idx[n+1][0] if n+1<len(idx) else len(L)
            print(f'{est(p,chr(10).join(L[i:j])):>6} tok  line {i+1:>4}  {l}')
        return
    for n,(i,l) in enumerate(idx):
        if h.lower() in l.lower():
            j=idx[n+1][0] if n+1<len(idx) else len(L); print('\n'.join(L[i:j])); return
    print('heading not found')
def dec(s):
    s=re.sub(r'\s','',s); return json.loads(zlib.decompress(base64.b64decode(s[1:])))
def bp_sum(x, name='?'):
    es=x.get('entities',[]); c=collections.Counter(e['name'] for e in es)
    xs=[e['position']['x'] for e in es]; ys=[e['position']['y'] for e in es]
    print(f"{x.get('label',name)}: {len(es)} entities, bbox x {min(xs,default=0):.0f}..{max(xs,default=0):.0f} y {min(ys,default=0):.0f}..{max(ys,default=0):.0f}")
    for k,v in c.most_common(12): print(f'   {v:>5} {k}')
def bp(a):
    s=open(a).read() if os.path.exists(a) else a
    j=dec(s)
    if 'blueprint_book' in j:
        for b in j['blueprint_book'].get('blueprints',[]):
            if 'blueprint' in b: bp_sum(b['blueprint'])
    else: bp_sum(j['blueprint'])
def tail(cmd):
    o=subprocess.run(cmd,capture_output=True,text=True).stdout.split('\n')
    if len(o)<=60: print('\n'.join(o)); return
    print('\n'.join(o[:30])); print(f'... [{len(o)-50} lines cut] ...'); print('\n'.join(o[-20:]))
if __name__=='__main__':
    a=sys.argv[1:]
    if not a: print(__doc__)
    elif a[0]=='scan': scan(a[1], int(a[a.index('--min')+1]) if '--min' in a else 500)
    elif a[0]=='sec': sec(a[1], a[2] if len(a)>2 else None)
    elif a[0]=='bp': bp(a[1])
    elif a[0]=='tail': tail(a[1:])
