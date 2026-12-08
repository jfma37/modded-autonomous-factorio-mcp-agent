"""Names for "Save as" snapshots: factorio-testworld-<completed blueprint name>."""
import re, time
from pathlib import Path

WORLD = "factorio-testworld"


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
