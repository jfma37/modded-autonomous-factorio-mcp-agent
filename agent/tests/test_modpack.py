import json, shutil, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import modpack  # noqa: E402


def test_pinned_pack_is_complete():
    want = json.loads((modpack.PACK / "manifest.json").read_text(encoding="utf-8"))
    names = {m["name"] for m in want["mods"]}
    assert names == modpack.enabled(modpack.PACK) - modpack.OFFICIAL - modpack.LOCAL.keys()
    assert modpack.startup_settings(modpack.PACK / "mod-settings.dat")


def test_write_then_check_reports_differences(tmp_path):
    mods, pack = tmp_path / "mods", tmp_path / "pack"
    mods.mkdir()
    (mods / "mod-list.json").write_text(json.dumps({"mods": [{"name": n, "enabled": True} for n in ("base", "a", "tesi-bridge")]}))
    shutil.copy(modpack.PACK / "mod-settings.dat", mods)
    shutil.copytree(modpack.REPO / "agent" / "mod" / "tesi-bridge", mods / "tesi-bridge")
    (mods / "a_1.9.0.zip").write_bytes(b"old")
    (mods / "a_1.10.0.zip").write_bytes(b"new")
    assert [m["version"] for m in modpack.write(mods, pack)["mods"]] == ["1.10.0"]  # newest, not last by text
    (mods / "a_1.9.0.zip").unlink()
    assert modpack.check(mods, pack) == []
    (mods / "a_1.10.0.zip").write_bytes(b"other")
    (mods / "tesi-bridge" / "control.lua").write_text("-- stale")
    found = modpack.check(mods, pack)
    assert len(found) == 2 and "SHA-1" in found[0] and "control.lua" in found[1]
