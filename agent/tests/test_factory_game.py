"""Factory game scripts (v2/assembly/game) against a stand-in server: same guards, origin record and run acceptance as stage 2."""
import importlib.util, json, re, runpy, sys, types, zipfile
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
GAME = ROOT / "v2" / "assembly" / "game"


@pytest.fixture
def common(monkeypatch, tmp_path):
    """The factory's common.py as `common`, writing to tmp_path; other tests keep their own `common`."""
    monkeypatch.setenv("FACTORY_OUT", str(tmp_path)); monkeypatch.setenv("S2_OUT", str(tmp_path))
    monkeypatch.setattr(sys, "path", [str(GAME), *sys.path])
    for name in ("common", "sampler", "placing"):
        monkeypatch.delitem(sys.modules, name, raising=False)
    spec = importlib.util.spec_from_file_location("common", GAME / "common.py")
    module = importlib.util.module_from_spec(spec)
    monkeypatch.setitem(sys.modules, "common", module)
    spec.loader.exec_module(module)
    monkeypatch.setattr(module, "connect", lambda: None)
    yield module
    for name in ("common", "sampler", "placing"):
        sys.modules.pop(name, None)


def script(name, monkeypatch, *argv):
    monkeypatch.setattr(sys, "argv", [name, *argv])
    try:
        runpy.run_path(str(GAME / name))
    except (SystemExit, RuntimeError) as why:
        return str(why)


destructive = lambda c: any(w in c for w in ("destroy", "set_tiles"))


def world(common, monkeypatch, tmp_path, *argv, water=0, cliffs=0, outside=0, backup_ok=True):
    sent, ground = [], dict(water=water, cliffs=cliffs)

    def lua(r, code):
        sent.append(code)
        if "server_save" in code and backup_ok:
            with zipfile.ZipFile(tmp_path / (re.search(r'server_save\("(.+?)"\)', code)[1] + ".zip"), "w") as z: z.writestr("w/level.dat0", "x")
        if "set_tiles" in code: n = ground["water"]; ground["water"] = 0; return str(n)
        if "count_tiles_filtered" in code: return json.dumps(ground)
        if "raise_destroy" in code: return json.dumps(dict(left={}, failed={}))
        return str(outside) if "rcon.print(n)" in code else "{}"

    for m in (common, common.stage2): monkeypatch.setattr(m, "lua", lua)
    monkeypatch.setattr(common, "luaj", lambda r, code: json.loads(lua(r, code)))
    monkeypatch.setattr(common.stage2, "SAVES", tmp_path)
    monkeypatch.setattr(common.time, "sleep", lambda s: None)
    if not backup_ok:
        clock = iter(range(0, 10 ** 6, 100)); monkeypatch.setattr(common.time, "time", lambda: next(clock))
    return sent, script("world.py", monkeypatch, *argv)


def test_world_clears_the_area_after_the_backup(common, monkeypatch, tmp_path):
    sent, why = world(common, monkeypatch, tmp_path)
    assert why is None
    first = next(i for i, c in enumerate(sent) if destructive(c))
    assert any("before-factory" in c for c in sent[:first]) and "p.x>=-100 and p.x<370 and p.y>=-30 and p.y<480" in sent[first]


@pytest.mark.parametrize("kw", [dict(water=60), dict(cliffs=1), dict(outside=5), dict(backup_ok=False)])
def test_world_changes_nothing_when_a_check_fails(common, monkeypatch, tmp_path, kw):
    sent, why = world(common, monkeypatch, tmp_path, **kw)
    assert why and not any(destructive(c) for c in sent)


def test_world_flags(common, monkeypatch, tmp_path):
    sent, why = world(common, monkeypatch, tmp_path, "--wipe-surface", "--replace-water", water=60, outside=5)
    assert why is None and any("return true end" in c for c in sent) and any("lab-dark-1" in c for c in sent)


def test_area_holds_the_whole_blueprint(common):
    (x0, y0), (x1, y1) = common.AREA
    pos = [e["position"] for e in common.blueprint()["entities"]]
    assert x0 + 5 < min(p["x"] for p in pos) and max(p["x"] for p in pos) < x1 - 5 and y0 + 5 < min(p["y"] for p in pos) and max(p["y"] for p in pos) < y1 - 5


def test_import_records_the_origin(common, monkeypatch, tmp_path):
    entities = common.blueprint()["entities"]
    x, y = (min(e["position"][k] for e in entities) for k in "xy")
    size = len((ROOT / "v2" / "assembly" / "final.txt").read_text().strip()); sent = []

    def luaj(r, code):
        if "build_blueprint" in code: return dict(code=0, ghosts=len(entities), min_x=x, min_y=y)
        if "revive" in code: a, b = map(int, re.search(r"for i=(\d+),math.min\((\d+)", code).groups()); return dict(n=min(b, len(entities)) - a + 1, f={})
        return {"base": "2.1"} if "active_mods" in code else {"nauvis": {}}

    monkeypatch.setattr(common, "lua", lambda r, code: sent.append(code) or (str(size) if "table.concat" in code else "0"))
    monkeypatch.setattr(common, "luaj", luaj)
    assert script("import_bp.py", monkeypatch) is None
    rec = json.loads((tmp_path / "import.json").read_text())["provenance"]
    assert rec["blueprint_sha256"] == common.digest() and rec["blueprint"] == "v2/assembly/final.txt" and rec["mod_manifest"] == {"base": "2.1"}
    assert any("storage.tesi_provenance=helpers" in c for c in sent)


def fidelity(common, monkeypatch, tmp_path, edit=lambda world: None):
    """fidelity.py against a world that holds exactly the blueprint, changed by edit(world). Returns (exit reason, record)."""
    vec = lambda v: [v["x"], v["y"]] if isinstance(v, dict) else list(v)
    world = []
    for e in common.blueprint()["entities"]:
        t = dict(n=e["name"], x=e["position"]["x"], y=e["position"]["y"], d=e.get("direction", 0), recipe=e.get("recipe"), type=e.get("type"), filters=e.get("filters"))
        if "infinity_settings" in e:
            i = e["infinity_settings"]; t.update(fluid=i["name"], mode=i["mode"], pct=i["percentage"], temp=i.get("temperature"))
        for k, short in (("pickup_position", "pick"), ("drop_position", "drop")):
            if k in e: t[short] = vec(e[k])
        world.append(t)
    edit(world)

    def luaj(r, code):
        if "electric_network_id" in code: return dict(poles=1, networks={"1": 1}, wires=1)
        first, last = map(int, re.search(r"for i=(\d+),math.min\((\d+)", code).groups())
        return world[first - 1:last]

    monkeypatch.setattr(common, "lua", lambda r, code: str(len(world)))
    monkeypatch.setattr(common, "luaj", luaj)
    return script("fidelity.py", monkeypatch), json.loads((tmp_path / "fidelity.json").read_text())


def test_fidelity_compares_the_factory_blueprint(common, monkeypatch, tmp_path):
    why, rec = fidelity(common, monkeypatch, tmp_path)
    assert why is None and rec["unexpected"] == {} and rec["entities_design"] == rec["checked"]["position"] == len(common.blueprint()["entities"])


def test_fidelity_fails_on_a_missing_and_a_turned_entity(common, monkeypatch, tmp_path):
    def edit(world):
        world.pop(next(i for i, t in enumerate(world) if "inserter" in t["n"]))
        belt = next(t for t in world if t["n"] == "bob-ultimate-transport-belt"); belt["d"] = (belt["d"] + 4) % 16
    why, rec = fidelity(common, monkeypatch, tmp_path, edit)
    assert why == "1" and rec["unexpected"]["missing"] == 1 and rec["unexpected"]["direction"] == 1


def run(common, monkeypatch, tmp_path, *argv, fail_at=None):
    """run.py with the committed factory's recipes and a meter of perfect windows; raises instead of window number fail_at."""
    need = {x["recipe"]: x["crafts_need"] for x in json.loads((ROOT / "v2" / "assembly" / "final_kpi.json").read_text())["recipes"]}
    import sampler
    count, sent = [0], []

    class Meter:
        ends = [dict(net=1, x=0, y=0, items=["a"], src="dist:a", dst="b", dst_port="I0")]
        machines = [dict(rec=k, n="m", x=0, y=0, sp=v, en=1, pr=0) for k, v in need.items()]

        def __init__(self, r): self.last = dict(tick=0)

        def restore_chests(self): sent.append("chests")

        def window(self):
            count[0] += 1
            if count[0] == fail_at: raise RuntimeError("the server stalled")
            w = dict(tick=3600 * count[0], ticks=3600, brains=60, brains_per_s=1.0, crafts_per_s=need, status={f"{k}|working": 6 for k in need}, coal_min=9,
                     boilers={}, networks=[1], players=0, ups=60, power=dict(demand=500.0, production=500.0))
            return w, [v * 60 for v in need.values()], [[8, 0]]

    monkeypatch.setattr(sampler, "Meter", Meter)
    monkeypatch.setattr(sampler, "lua", lambda r, code: sent.append(code) or "")
    monkeypatch.setattr(sampler, "luaj", lambda r, code: dict(blueprint_sha256=common.digest()))
    common.dump("rects.json", dict(blueprint_sha256=common.digest(), rects={}))
    why = script("run.py", monkeypatch, *argv)
    return why, json.loads((tmp_path / "run.json").read_text()), sent


def test_a_full_run_is_accepted_and_has_the_export_fields(common, monkeypatch, tmp_path):
    why, rec, _ = run(common, monkeypatch, tmp_path)
    assert why is None and rec["passed"] and len(rec["windows"]) == 120 and rec["stopped_early"] is None
    assert rec["provenance"]["blueprint_sha256"] == common.digest() and rec["robot_brain_per_s"]["mean"] == 1.0


def test_a_trial_is_not_accepted(common, monkeypatch, tmp_path):
    why, rec, _ = run(common, monkeypatch, tmp_path, "3")
    assert why is None and not rec["passed"] and len(rec["windows"]) == 3


@pytest.mark.parametrize("fail_at,measured", [(1, 0), (30, 28)])
def test_a_stalled_run_is_written_and_the_world_restored(common, monkeypatch, tmp_path, fail_at, measured):
    why, rec, sent = run(common, monkeypatch, tmp_path, fail_at=fail_at)
    assert "not accepted" in why and not rec["passed"] and len(rec["windows"]) == measured and "stalled" in rec["stopped_early"]
    assert "chests" in sent and any("game.speed=1 " in c for c in sent)


def test_files_of_another_build_are_refused(common, tmp_path):
    from sampler import of_this_build
    with pytest.raises(SystemExit): of_this_build("ends.json", "ends")
    common.dump("ends.json", dict(blueprint_sha256="other", ends=[]))
    with pytest.raises(SystemExit): of_this_build("ends.json", "ends")


def test_old_setup_scripts_stop_at_once():
    old = sorted((ROOT / "v2" / "measured").rglob("setup.py"))
    assert old
    for p in old:
        with pytest.raises(SystemExit, match="record of a past run"): runpy.run_path(str(p))
