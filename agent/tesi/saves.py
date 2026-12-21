"""Names for "Save as" snapshots: factorio-testworld-<completed blueprint name>."""
import os, re, secrets, time, zipfile
from contextlib import contextmanager
from pathlib import Path

DEFAULT_WORLD = "factorio-testworld"
# One process serves one world: TESI_WORLD selects it (v2-*.cmd set it). Every name, port, marker and
# milestone folder follows from it, so the two worlds can never write to each other's files or ports.
WORLD = os.environ.get("TESI_WORLD", DEFAULT_WORLD)
if WORLD != DEFAULT_WORLD and not WORLD.startswith(DEFAULT_WORLD + "-"):
    raise SystemExit(f"TESI_WORLD must be {DEFAULT_WORLD} or start with {DEFAULT_WORLD}-, not {WORLD!r}")
SUFFIX = WORLD[len(DEFAULT_WORLD) + 1:]  # "" for the old world, "v2" for factorio-testworld-v2
MILESTONES = "milestones" + (f"-{SUFFIX}" if SUFFIX else "")
MARKER = ".serving" + (f"-{SUFFIX}" if SUFFIX else "")
RCON_PORT = int(os.environ.get("TESI_RCON_PORT", 27015 if not SUFFIX else 27016))
GAME_PORT = int(os.environ.get("TESI_GAME_PORT", 34197 if not SUFFIX else 34198))


def _reservation(saves: Path, name: str) -> Path:
    return saves / f"{name}.reserved"


def snapshot_name(blueprint: str, saves: Path) -> str:
    """Never overwrites: a blueprint completed again gets -2, -3, ..."""
    clean = re.sub(r"[^A-Za-z0-9 _-]+", "-", blueprint).strip(" -")
    if not clean:
        raise ValueError("give the name of the completed blueprint")
    name = f"{WORLD}-{clean}"
    n = 2
    while (saves / f"{name}.zip").exists() or _reservation(saves, name).exists():
        name = f"{WORLD}-{clean}-{n}"
        n += 1
    return name


def log_snapshot(saves: Path, name: str) -> None:
    with (saves / "timeline.log").open("a", encoding="utf-8") as f:
        print(time.strftime("%Y-%m-%d %H:%M:%S"), name, sep="  ", file=f)


def identity_file(saves: Path, world: str = WORLD) -> Path:
    return saves / f".identity-{world}"


def new_identity(world: str = WORLD) -> str:
    """Token a serving session writes both into the game (storage.tesi_identity) and into identity_file()."""
    return f"{world}:{secrets.token_hex(8)}"


def check_identity(reply: str, saves: Path, world: str = WORLD) -> None:
    """reply is what the server printed for storage.tesi_identity. Refuses unless it is the server that serves `world` from this checkout."""
    f = identity_file(saves, world)
    expected = f.read_text(encoding="utf-8").strip() if f.exists() else ""
    if not expected.startswith(world + ":") or reply.strip() != expected:
        raise SystemExit(f"refused: the server on this port is not the {world} server started from this checkout "
                         f"(start it with testworld.py serve; identity file {f})")


def verify_save(path: Path) -> None:
    """A save counts as a backup only if it is a readable zip that holds level data."""
    try:
        with zipfile.ZipFile(path) as z:
            ok = z.testzip() is None and any(n.rsplit("/", 1)[-1].startswith("level") for n in z.namelist())
    except (OSError, zipfile.BadZipFile):
        ok = False
    if not ok:
        raise RuntimeError(f"backup {path} is missing or not a readable Factorio save")


class SaveError(RuntimeError):
    """A save was not confirmed on disk. Never report it as saved."""


def _stamp(path: Path):
    try:
        st = path.stat()
    except OSError:
        return None
    return st.st_mtime_ns, st.st_size


def wait_for_save(path: Path, before, timeout: float = 180, alive=None) -> None:
    """The game saves asynchronously: wait until path differs from `before` (its _stamp when the save was requested), has stopped
    changing and is a readable save. alive() false means the server process is gone, so there is nothing more to wait for."""
    last, end = None, time.time() + timeout
    while True:
        time.sleep(1)
        now = _stamp(path)
        if now and now != before and now[1] > 0 and now == last:
            try:
                return verify_save(path)
            except RuntimeError:
                pass  # a pause in the writing
        if time.time() >= end or (alive and not alive() and now == last):
            raise SaveError(f"{path.name} was not confirmed: no new, readable save file")
        last = now


if os.name == "nt":
    import msvcrt

    def _lock(f, on: bool):
        f.seek(0)
        msvcrt.locking(f.fileno(), msvcrt.LK_NBLCK if on else msvcrt.LK_UNLCK, 1)
else:
    import fcntl

    def _lock(f, on: bool):
        fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB if on else fcntl.LOCK_UN)


@contextmanager
def save_lock(saves: Path, timeout: float = 600):
    """One save at a time across processes (serve loop, CLI, MCP). The OS drops the lock if a process dies."""
    with (saves / ".save.lock").open("a+b") as f:
        end = time.time() + timeout
        while True:
            try:
                _lock(f, True)
                break
            except OSError:
                if time.time() >= end:
                    raise SaveError("another save is still in progress")
                time.sleep(0.5)
        try:
            yield
        finally:
            _lock(f, False)


def confirmed_save(request, path: Path, timeout: float = 180, alive=None) -> None:
    """request() asks the game to write `path`; returns only once that file is on disk and readable."""
    with save_lock(path.parent):
        before = _stamp(path)
        request()
        wait_for_save(path, before, timeout, alive)


def save_snapshot(blueprint: str, saves: Path, request, timeout: float = 180) -> str:
    """Save as under a new name, never overwriting. request(name) asks the game and returns False if it refuses.
    The name is reserved atomically first; after an unconfirmed save it stays reserved, as that file may still be written."""
    while True:
        name = snapshot_name(blueprint, saves)
        path, mark = saves / f"{name}.zip", _reservation(saves, name)
        try:
            mark.open("x").close()
        except FileExistsError:
            continue
        if not path.exists():
            break
        mark.unlink()  # finished by someone else between the two checks
    with save_lock(saves):
        if not request(name):
            mark.unlink()
            raise SaveError("the game refused Save as")
        wait_for_save(path, None, timeout)
    mark.unlink()
    log_snapshot(saves, name)
    return name
