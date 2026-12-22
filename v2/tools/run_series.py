#!/usr/bin/env python3
"""One complete game run from a fresh import, always with the same steps: v2/tools/run_series.py factory|stage2 OUT [options]

1. The base save is copied over the served v2 world, so every run starts from the same file. The live world must have a copy with the same SHA-256
   (--live-copy) before anything is overwritten; the script stops if a server already runs.
2. testworld.py serve, then the game scripts of v2/assembly/game or v2/stage2/game in order, each with its output in OUT/<script>_console.txt.
   The first script that fails ends the run.
3. testworld.py stop. OUT/series.json records the steps, their exit codes and times, the base save's SHA-256 and the start delay.
--restore-live puts the live world back (and nothing else) and compares the SHA-256.
Environment: TESI_ROOT = the checkout with factorio-test/ when this one is a git worktree."""
import argparse, hashlib, json, os, shutil, subprocess, sys, time
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
ROOT = Path(os.environ.get('TESI_ROOT') or REPO)
SAVES = Path(os.environ.get('TESI_SAVES') or ROOT / 'factorio-test' / 'saves')
WORLD = 'factorio-testworld-v2'
KINDS = {
    'factory': dict(folder='v2/assembly/game', out='FACTORY_OUT', design='FACTORY_DESIGN',
                    steps=[['ends.py'], ['world.py', '--wipe-surface', '--replace-water'], ['import_bp.py'], ['fidelity.py'], ['delay.py'], ['smoke.py'], ['run.py']]),
    'stage2': dict(folder='v2/stage2/game', out='S2_OUT', design='S2_DESIGN',
                   steps=[['world.py', '--wipe-surface'], ['import_bp.py'], ['fidelity.py'], ['delay.py'], ['bootstrap.py'], ['smoke.py'], ['run.py']]),
}


def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''): h.update(chunk)
    return h.hexdigest()


def steps(kind, delay=0, windows=None):
    """The scripts and arguments of one run; without a delay the delay step is left out."""
    out = []
    for name, *args in KINDS[kind]['steps']:
        if name == 'delay.py':
            if not delay: continue
            args = [str(delay)]
        if name == 'run.py' and windows: args = [str(windows)]
        out.append([name, *args])
    return out


def copy_checked(src, dst):
    shutil.copyfile(src, dst); a, b = sha256(src), sha256(dst)
    if a != b: sys.exit(f'{dst.name}: the copy differs from {src.name}')
    return a


def tool(*args):
    return [sys.executable, str(REPO / 'agent' / 'tools' / 'testworld.py'), *args]


def running(world_env):
    return subprocess.run([sys.executable, '-c', 'import sys; sys.path.insert(0, sys.argv[1])\nfrom mcp_server.rcon import Rcon\nRcon("127.0.0.1", 27016, open(sys.argv[2]).read().strip())',
                           str(REPO / 'agent'), str(ROOT / '.rcon-password')], env=world_env, capture_output=True).returncode == 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('kind', choices=KINDS); ap.add_argument('out', help='result folder of this run'); ap.add_argument('--design', help='files to import, e.g. candidate/final')
    ap.add_argument('--base', help='save the run starts from (name in the saves folder); default: the live copy'); ap.add_argument('--live-copy', required=True, help='copy of the live world, made before the first run')
    ap.add_argument('--delay', type=int, default=0, help='extra game seconds between import and start'); ap.add_argument('--windows', type=int, help='fewer than 120: a diagnosis, never accepted')
    ap.add_argument('--keep', metavar='NAME', help='save the world after the run as NAME'); ap.add_argument('--restore-live', action='store_true')
    a = ap.parse_args(); k = KINDS[a.kind]; world, live = SAVES / f'{WORLD}.zip', SAVES / f'{a.live_copy}.zip'
    env = dict(os.environ, TESI_WORLD=WORLD, TESI_ROOT=str(ROOT), PYTHONIOENCODING='utf-8', PYTHONUNBUFFERED='1')
    if running(env): sys.exit('a v2 server is running: stop it first (testworld.py stop)')
    if not live.exists(): sys.exit(f'{live.name} is missing: copy the live world there first, nothing was changed')
    if a.restore_live:
        print('live world restored, SHA-256', copy_checked(live, world)); return
    out = Path(a.out).resolve(); out.mkdir(parents=True, exist_ok=True)
    if (out / 'run.json').exists(): sys.exit(f'{out} already holds a run: give every run its own folder')
    env[k['out']] = str(out)
    if a.design: env[k['design']] = a.design
    base = SAVES / f'{a.base or a.live_copy}.zip'
    rec = dict(kind=a.kind, design=a.design or 'published', start_delay_s=a.delay, windows=a.windows or 120, base_save=base.name, base_sha256=copy_checked(base, world), started=time.strftime('%Y-%m-%d %H:%M:%S'), steps=[])
    note = lambda: (out / 'series.json').write_text(json.dumps(rec, indent=1) + '\n', encoding='utf-8')
    failed = None
    with open(out / 'server_console.txt', 'w', encoding='utf-8') as log:
        server = subprocess.Popen(tool('serve'), env=env, stdout=log, stderr=subprocess.STDOUT)
        try:
            ident = SAVES / f'.identity-{WORLD}'; end = time.time() + 300
            while not (ident.exists() and running(env)):
                if server.poll() is not None or time.time() > end: sys.exit('the server did not start, see server_console.txt')
                time.sleep(2)
            time.sleep(3)
            for name, *args in steps(a.kind, a.delay, a.windows):
                t = time.time(); print(time.strftime('%H:%M:%S'), name, *args, flush=True)
                with open(out / f'{Path(name).stem}_console.txt', 'w', encoding='utf-8') as c:
                    code = subprocess.run([sys.executable, name, *args], cwd=REPO / k['folder'], env=env, stdout=c, stderr=subprocess.STDOUT).returncode
                rec['steps'].append(dict(script=' '.join([name, *args]), exit=code, seconds=round(time.time() - t))); note()
                if code: failed = f'{name} ended with exit code {code}, see {Path(name).stem}_console.txt'; break
            if a.keep: subprocess.run(tool('save-as', a.keep), env=env)
        finally:
            if server.poll() is None:
                subprocess.run(tool('stop'), env=env)
                try: server.wait(timeout=300)
                except subprocess.TimeoutExpired: print('WARNING: the server still runs, stop it by hand')
    rec['failed'] = failed; note()
    if failed: sys.exit(failed)
    run = json.loads((out / 'run.json').read_text(encoding='utf-8')); b = run.get('robot_brain_per_s') or dict(mean=run['mean_brains_s'], min_10_window_block=run['lowest_block'])
    print('finished:', 'mean', round(b['mean'], 4), 'lowest 10-window block', round(b['min_10_window_block'], 4), 'passed', run['passed'], 'gates failed', [g for g, v in (run.get('gates') or run['gate']).items() if not v])


if __name__ == '__main__':
    main()
