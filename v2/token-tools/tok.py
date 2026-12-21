#!/usr/bin/env python3
"""Token-saving helpers. Estimates use chars/token: prose 4.0, json 2.8, base64 blueprint 1.4.
  tok.py scan DIR [--min N]     table of files by estimated tokens (find what NOT to read)
  tok.py sec FILE.md [HEADING]  list headings with token cost, or print one section only
  tok.py bp FILE_OR_STRING      decode a 0e... blueprint/book into a compact summary (entity counts, bbox)
  tok.py tail [--timeout S] CMD...   run a command, print only head/tail + line count (cap ~60 lines, 2,000 chars per line)
                                stderr is merged into stdout; exit code = the command's (124 timeout after 600 s by default, 127 cannot start)
"""
import sys, os, re, json, zlib, base64, subprocess, collections, signal, threading, time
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
MAX_BYTES=128*1024*1024   # decompressed size limit for a blueprint string
def dec(s):
    s=re.sub(r'\s','',s); d=zlib.decompressobj(); out=d.decompress(base64.b64decode(s[1:]),MAX_BYTES+1)
    if len(out)>MAX_BYTES or not d.eof: raise ValueError(f'blueprint is cut off or larger than {MAX_BYTES} bytes decompressed')
    return json.loads(out)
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
def kill_tree(p):
    if os.name=='posix':
        try: os.killpg(p.pid, signal.SIGKILL)
        except ProcessLookupError: pass
    else: subprocess.run(['taskkill','/F','/T','/PID',str(p.pid)],capture_output=True)
def tail(cmd, timeout=600, width=2000):
    """Run cmd, keep only the first 30 and last 30 lines (each cut to `width` bytes) in memory. Returns the exit code."""
    head=[]; last=collections.deque(maxlen=30); total=0; lock=threading.Lock()
    try: p=subprocess.Popen(cmd,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,start_new_session=os.name=='posix')
    except OSError as e: print(f'cannot run {cmd[0]}: {e}'); return 127
    def read():
        nonlocal total
        kept=b''; cut=0
        def emit():
            nonlocal total, kept, cut
            line=kept.rstrip(b'\r').decode(errors='replace')+(f' [+{cut} bytes cut]' if cut else '')
            with lock:
                total+=1
                if len(head)<30: head.append(line)
                else: last.append(line)
            kept=b''; cut=0
        for chunk in iter(lambda: p.stdout.readline(4096), b''):
            body=chunk[:-1] if chunk.endswith(b'\n') else chunk
            room=width-len(kept); kept+=body[:room]; cut+=max(0,len(body)-room)
            if chunk.endswith(b'\n'): emit()
        if kept or cut: emit()
    t=threading.Thread(target=read,daemon=True); t.start()
    end=time.monotonic()+timeout; expired=False
    try: p.wait(timeout)
    except subprocess.TimeoutExpired: expired=True
    else:
        t.join(max(0,end-time.monotonic())); expired=t.is_alive()   # a background child can keep the output open
    if expired: kill_tree(p); p.wait(); t.join(5)
    with lock:
        if total<=60: out=head+list(last)
        else: out=head+[f'... [{total-50} lines cut] ...']+list(last)[-20:]
    if out: print('\n'.join(out))
    code=124 if expired else 128-p.returncode if p.returncode<0 else p.returncode
    if expired: print(f'[timeout after {timeout:g} s, process stopped]')
    if code: print(f'[exit {code}]')
    return code
if __name__=='__main__':
    a=sys.argv[1:]
    if not a: print(__doc__)
    elif a[0]=='scan': scan(a[1], int(a[a.index('--min')+1]) if '--min' in a else 500)
    elif a[0]=='sec': sec(a[1], a[2] if len(a)>2 else None)
    elif a[0]=='bp': bp(a[1])
    elif a[0]=='tail':
        rest=a[1:]; limit=600
        if rest[:1]==['--timeout']: limit=float(rest[1]); rest=rest[2:]
        if not rest: print(__doc__); sys.exit(2)
        sys.exit(tail(rest, limit))
