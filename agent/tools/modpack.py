"""The pinned mod stack in data/modpack/: check a mods folder against it, or pin a new one.

    python agent/tools/modpack.py check            # factorio-test/mods against the manifest, exit 1 on a difference
    python agent/tools/modpack.py write            # after changing mods on purpose: rewrite data/modpack/
    ... --mods DIR                                 # another mods folder

manifest.json lists every mod with its version and SHA-1 (the mod portal publishes the same SHA-1 per release);
mod-list.json and mod-settings.dat are copies of the game's files. Only startup settings are compared, because
only they change the prototypes."""
import argparse, hashlib, json, re, shutil, struct, sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
PACK = REPO / "data" / "modpack"
OFFICIAL = {"base", "elevated-rails", "quality", "recycler", "space-age"}  # part of the game, no zip
LOCAL = {"tesi-bridge": "agent/mod/tesi-bridge"}                           # installed as a folder from this repo


def startup_settings(path: Path) -> dict:
    """The startup section of mod-settings.dat (Factorio property tree)."""
    b, p = path.read_bytes(), 8  # 8 bytes: game version

    def rd(n):
        nonlocal p
        v, p = b[p:p + n], p + n
        if len(v) != n:
            raise ValueError(f"{path.name} is cut off")
        return v

    def num(f):
        return struct.unpack(f, rd(struct.calcsize(f)))[0]

    def text():
        if num("<?"):
            return ""
        n = num("<B")
        return rd(num("<I") if n == 255 else n).decode()

    def tree():
        kind = num("<B")
        num("<?")
        if kind in (4, 5):  # list, dictionary
            return {text(): tree() for _ in range(num("<I"))}
        read = {0: lambda: None, 1: lambda: num("<?"), 2: lambda: num("<d"), 3: text,
                6: lambda: num("<q"), 7: lambda: num("<Q")}
        if kind not in read:
            raise ValueError(f"{path.name}: unknown value type {kind}")
        return read[kind]()

    num("<?")
    return {name: v["value"] for name, v in tree()["startup"].items()}


def sha1(path: Path) -> str:
    return hashlib.sha1(path.read_bytes()).hexdigest()


def enabled(mods: Path) -> set:
    return {m["name"] for m in json.loads((mods / "mod-list.json").read_text(encoding="utf-8"))["mods"] if m["enabled"]}


def check(mods: Path, pack: Path = PACK) -> list:
    """Every difference between the mods folder and the manifest, as readable lines."""
    want = json.loads((pack / "manifest.json").read_text(encoding="utf-8"))
    problems = []
    for m in want["mods"]:
        f = mods / f"{m['name']}_{m['version']}.zip"
        if not f.is_file():
            have = sorted(p.name for p in mods.glob(f"{m['name']}_*.zip"))
            problems.append(f"missing {f.name}" + (f" (found {', '.join(have)})" if have else ""))
        elif sha1(f) != m["sha1"]:
            problems.append(f"{f.name}: content differs from the pinned SHA-1")
        others = sorted(p.name for p in mods.glob(f"{m['name']}_*.zip")
                        if p != f and re.fullmatch(re.escape(m["name"]) + r"_[\d.]+\.zip", p.name))
        if f.is_file() and others:
            problems.append(f"{m['name']}: also present {', '.join(others)} (the game loads the newest)")
    for name, source in LOCAL.items():
        for f in sorted((REPO / source).iterdir()):
            copy = mods / name / f.name
            if not copy.is_file() or copy.read_bytes().replace(b"\r\n", b"\n") != f.read_bytes().replace(b"\r\n", b"\n"):
                problems.append(f"{name}/{f.name} is not the one in {source} (copy the folder again)")
    pinned = enabled(pack)
    try:
        have = enabled(mods)
    except FileNotFoundError:
        problems.append("missing mod-list.json")
    else:
        problems += [f"not enabled: {n}" for n in sorted(pinned - have)]
        problems += [f"enabled but not pinned: {n}" for n in sorted(have - pinned)]
    if not (mods / "mod-settings.dat").is_file():
        problems.append("missing mod-settings.dat")
    else:
        a, b = startup_settings(pack / "mod-settings.dat"), startup_settings(mods / "mod-settings.dat")
        problems += [f"startup setting {k}: pinned {a.get(k)!r}, here {b.get(k)!r}"
                     for k in sorted(a.keys() | b.keys()) if a.get(k) != b.get(k)]
    return problems


def write(mods: Path, pack: Path = PACK) -> dict:
    old = json.loads((pack / "manifest.json").read_text(encoding="utf-8")) if (pack / "manifest.json").exists() else {}
    info = mods.parent / "data" / "base" / "info.json"
    version = json.loads(info.read_text(encoding="utf-8"))["version"] if info.is_file() else old.get("factorio")
    entries = []
    for name in sorted(enabled(mods) - OFFICIAL - LOCAL.keys(), key=str.lower):
        found = [(tuple(map(int, m[1].split("."))), m[1], p) for p in mods.glob("*.zip")
                 if (m := re.fullmatch(re.escape(name) + r"_(\d+(?:\.\d+)*)\.zip", p.name))]
        if not found:
            raise SystemExit(f"{name} is enabled but there is no zip for it in {mods}")
        _, v, f = max(found)
        entries.append({"name": name, "version": v, "sha1": sha1(f)})
    manifest = {"factorio": version, "official_mods": sorted(enabled(mods) & OFFICIAL), "local_mods": LOCAL,
                "mods": entries}
    pack.mkdir(parents=True, exist_ok=True)
    for f in ("mod-list.json", "mod-settings.dat"):
        shutil.copyfile(mods / f, pack / f)
    (pack / "manifest.json").write_text(json.dumps(manifest, indent=1) + "\n", encoding="utf-8", newline="\n")
    return manifest


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("action", choices=("check", "write"))
    ap.add_argument("--mods", type=Path, default=REPO / "factorio-test" / "mods")
    a = ap.parse_args()
    if not a.mods.is_dir():
        sys.exit(f"no mods folder at {a.mods}")
    if a.action == "write":
        print(f"pinned {len(write(a.mods)['mods'])} mods in {PACK}")
        return
    problems = check(a.mods)
    print("\n".join(problems) or "mods folder matches data/modpack")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
