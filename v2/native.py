"""Build the two native helpers, the A* belt router and the splitter simulator, on Windows, Linux, WSL or macOS.

    python v2/native.py        # build both now (otherwise each is built on first use)

Needs GCC or Clang; CC and CXX choose the compiler. Without one, `pip install ziglang` gives Python a compiler that works on every system
and is found by itself. On Windows use that or MinGW-w64 (MSVC is not supported).
A library's file name carries the platform and a hash of its source and flags, so a file left by another system
(for example a Windows folder opened from WSL) or built from an older source is never loaded."""
import ctypes, hashlib, importlib.util, os, platform, shlex, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
LIBS = {'router': (os.path.join('assembly', 'router.cpp'), 'CXX', ('g++', 'clang++')),
        'splitsim': (os.path.join('handover', 'splitsim.c'), 'CC', ('gcc', 'clang'))}
# -static on Windows: ctypes does not search PATH for the compiler's runtime DLLs; before -shared, or zig builds an archive instead of a DLL
FLAGS = ['-O2', '-static', '-shared'] if sys.platform == 'win32' else ['-O2', '-shared', '-fPIC']


def path(name):
    src = os.path.join(HERE, LIBS[name][0])
    with open(src, 'rb') as f:
        tag = hashlib.sha256(f.read() + ' '.join(FLAGS).encode()).hexdigest()[:10]
    ext = '.dll' if sys.platform == 'win32' else '.so'
    return os.path.join(os.path.dirname(src), f'lib{name}-{sys.platform}-{platform.machine().lower()}-{tag}{ext}')


def compiler(env, names):
    if os.environ.get(env):
        return shlex.split(os.environ[env], posix=os.name != 'nt')
    for n in names:
        if shutil.which(n):
            return [n]
    if importlib.util.find_spec('ziglang'):
        return [sys.executable, '-m', 'ziglang', 'c++' if env == 'CXX' else 'cc']
    raise SystemExit(f'no compiler found: install {" or ".join(names)} (Windows: MinGW-w64), run `pip install ziglang`, or set {env}')


def build(name):
    """Path of the built library, compiling it first if it is not there."""
    out = path(name)
    if not os.path.exists(out):
        src, env, names = LIBS[name]
        with tempfile.TemporaryDirectory(dir=os.path.dirname(out)) as tmp:  # never leave a half-written library
            part = os.path.join(tmp, os.path.basename(out))
            subprocess.check_call([*compiler(env, names), *FLAGS, '-o', part, os.path.join(HERE, src)])
            os.replace(part, out)
    return out


def load(name):
    lib = build(name)
    try:
        return ctypes.CDLL(lib)
    except OSError as why:
        if getattr(why, 'winerror', None) != 4551:  # an application control policy (Smart App Control) refused the file
            raise
        raise SystemExit(f'Windows blocked the library that was just built, because it is not signed: {lib}\n'
                         'Run the command again. If it stays blocked, allow the file in Windows Security, or use WSL.')


if __name__ == '__main__':
    for n in LIBS:
        load(n)
        print(path(n))
