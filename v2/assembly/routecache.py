"""On-disk cache of the fluid (pipe) routing, shared by both assemblers. FLUID_CACHE names the directory.

One .npz per key, loaded with allow_pickle=False: the grid arrays plus the routes as a JSON string, so a file in a shared directory
can never run code. The key covers the format version, the source of the routing functions and everything they read, so a changed
router or changed surroundings give a new key instead of stale routes. Files are written to a temporary name and renamed."""
import hashlib, inspect, json, os, tempfile, zipfile
import numpy as np

VERSION = 'fluid-cache-2'


def cache_dir(env='FLUID_CACHE'):
    """Call at startup: creates the directory and proves it is writable before minutes of routing. None if no cache is wanted."""
    d = os.environ.get(env)
    if not d: return None
    try:
        os.makedirs(d, exist_ok=True)
        with tempfile.TemporaryFile(dir=d): pass
    except OSError as why:
        raise SystemExit(f'{env}={d} is not a writable directory: {why}')
    return d


def key(G, nets, blocks, params, funcs):
    """G before routing; params = the router's constants; funcs = the functions whose code decides the routes."""
    h = hashlib.sha256()
    def add(x): b = x if isinstance(x, bytes) else repr(x).encode(); h.update(b'%d:' % len(b)); h.update(b)
    add(VERSION); add(params)
    for f in funcs: add(inspect.getsource(f))
    add((G.W, G.H)); add(G.blk.tobytes()); add(G.owner.tobytes())
    for tiles in (G.fa, G.pax['H'], G.pax['V'], G.ptg_line['H'], G.ptg_line['V']): add(sorted(tiles))   # static fluid adjacency
    for n in nets:
        add((n['id'], n['kind'], n['src'], n['dst'], n.get('items')))
        for end in (n['src'], n['dst']):
            if end[0] == 'block':                                          # where the net's port is, not only its name
                b = blocks[end[1]]; p = b.port(end[2]); add((b.ox, b.oy, p['x'], p['y'], b.access(p)))
    return h.hexdigest()[:24]


def save(path, G, routes, failed=()):
    """routes = {net id: [(piece kind, (x, y), direction)]}. Atomic: readers see the old file, or the whole new one."""
    meta = dict(version=VERSION, routes=list(routes.items()), failed=list(failed),
                pax={k: sorted(v) for k, v in G.pax.items()}, ptg_line={k: sorted(v) for k, v in G.ptg_line.items()})
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(path) or '.', suffix='.tmp')
    try:
        with os.fdopen(fd, 'wb') as f:
            np.savez_compressed(f, owner=G.owner, blk=G.blk, meta=np.array(json.dumps(meta, default=int)))
        os.replace(tmp, path)
    finally:
        if os.path.exists(tmp): os.remove(tmp)


def load(path, G, log):
    """Restore the routed grid into G and return (routes, failed); None (and G untouched) if there is no usable file."""
    if not os.path.exists(path): return None
    try:
        with np.load(path, allow_pickle=False) as z:
            owner, blk, meta = z['owner'], z['blk'], json.loads(str(z['meta']))
        if meta['version'] != VERSION or owner.shape != G.owner.shape or blk.shape != G.blk.shape: raise ValueError('wrong version or grid size')
        routes = {nid: [(kind, tuple(t), d) for kind, t, d in pieces] for nid, pieces in meta['routes']}
        pax, ptg = ({k: {tuple(t) for t in v} for k, v in meta[name].items()} for name in ('pax', 'ptg_line'))
    except (OSError, ValueError, KeyError, TypeError, zipfile.BadZipFile) as why:
        log(f'fluids: ignoring unreadable cache {path}: {why}')
        return None
    G.owner[:], G.blk[:] = owner, blk; G.pax.update(pax); G.ptg_line.update(ptg)
    return routes, meta['failed']
