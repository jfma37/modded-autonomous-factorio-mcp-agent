"""Names for "Save as" snapshots: factorio-testworld-<completed blueprint name>."""
import os, re, time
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


def snapshot_name(blueprint: str, saves: Path) -> str:
    """Never overwrites: a blueprint completed again gets -2, -3, ..."""
    clean = re.sub(r"[^A-Za-z0-9 _-]+", "-", blueprint).strip(" -")
    if not clean:
        raise ValueError("give the name of the completed blueprint")
    name = f"{WORLD}-{clean}"
    n = 2
    while (saves / f"{name}.zip").exists():
        name = f"{WORLD}-{clean}-{n}"
        n += 1
    return name


def log_snapshot(saves: Path, name: str) -> None:
    with (saves / "timeline.log").open("a", encoding="utf-8") as f:
        print(time.strftime("%Y-%m-%d %H:%M:%S"), name, sep="  ", file=f)
