"""Stage 2 game scripts against stand-ins: a run counts only with all 120 windows, a stalled server is noticed, a partial import stops."""
import collections, importlib.util, json, os, runpy, sys, types
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
GAME = ROOT / "v2" / "stage2" / "game"


def window():
    return {"brains": 60, "power": {"demand": 1700.0, "production": 1800.0}, "ups": 60, "plants": {k: {"coal": 9, "lo": 9} for k in "123"},
            "h2s": {}, "oxygen": {}, "chlorine": {}, "extras": [{"547": 1.0, "549": 1.0, "551": 1.0}], "status": {"x": {"working": 1}}, "crafts_s": {},
            "alumina_belts": {}, "crude_s": 0.0, "crude_low_before_topup": 0, "coal_belts": {"p1": 1, "p2": 1, "p3": 1}, "ore_per_drill": {},
            "ore_status": {}, "type_status": {}, "unpowered": [], "crude_spot_resets": 0, "crude_reset_calls": 0}


def run_benchmark(monkeypatch, tmp_path, argv=(), fail_at=None):
    """run.py with a meter that yields good windows and raises instead of window number fail_at. Returns (exit, run.json, lua calls)."""
    calls, count = [], [0]

    class Meter:
        topup = 0

        def __init__(self, r):
            pass

        def window(self):
            count[0] += 1
            if count[0] == fail_at:
                raise RuntimeError("the server stalled")
            return window()

        def fluids(self):
            return {}

    def status_totals(w):
        return collections.Counter(working=1)

    fake = types.ModuleType("sampler")
    fake.__dict__.update(json=json, os=os, sys=sys, Meter=Meter, status_totals=status_totals, V2=str(ROOT / "v2"), OUT=str(tmp_path),
                         connect=lambda: None, lua=lambda r, code: calls.append(code), luaj=lambda r, code: {"blueprint": "b"},
                         dump=lambda name, obj: (tmp_path / name).write_text(json.dumps(obj)))
    monkeypatch.setitem(sys.modules, "sampler", fake)
    monkeypatch.setattr(sys, "argv", ["run.py", *argv])
    code = None
    try:
        runpy.run_path(str(GAME / "run.py"))
    except SystemExit as e:
        code = e.code
    return code, json.loads((tmp_path / "run.json").read_text()), calls


def resumed(code):
    return all(w in code for w in ("remove_unfiltered_items=true", "game.speed=1", "game.tick_paused=false"))


COMPLETE = "all 120 measurement windows completed"


def test_a_full_run_is_complete(monkeypatch, tmp_path):
    code, run, calls = run_benchmark(monkeypatch, tmp_path)
    assert code is None and run["gate"][COMPLETE] and run["stopped_early"] is None and len(run["windows"]) == 120
    assert calls[0] == "game.speed=1000" and len(calls) == 2 and resumed(calls[1])


def test_a_short_trial_is_not_accepted(monkeypatch, tmp_path):
    code, run, _ = run_benchmark(monkeypatch, tmp_path, argv=["3"])
    assert code is None and not run["passed"] and not run["gate"][COMPLETE] and len(run["windows"]) == 3


@pytest.mark.parametrize("fail_at, measured", [(1, 0), (2, 0), (7, 5)])  # window 1 is the warm-up
def test_an_interrupted_run_is_written_as_failed_and_speed_is_restored(monkeypatch, tmp_path, fail_at, measured):
    code, run, calls = run_benchmark(monkeypatch, tmp_path, fail_at=fail_at)
    assert "not accepted" in code and not run["passed"] and not run["gate"][COMPLETE]
    assert len(run["windows"]) == measured and "the server stalled" in run["stopped_early"]
    assert resumed(calls[-1])


def load_common(monkeypatch, tmp_path):
    monkeypatch.setenv("S2_OUT", str(tmp_path))
    monkeypatch.setattr(sys, "path", list(sys.path))
    spec = importlib.util.spec_from_file_location("stage2_common", GAME / "common.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_step_ticks_stops_waiting_for_a_stalled_server(monkeypatch, tmp_path):
    common = load_common(monkeypatch, tmp_path)
    monkeypatch.setattr(common, "lua", lambda r, code: "100" if "ticks_to_run=600" in code else "600 100")
    now = iter(range(0, 10000, 50))
    monkeypatch.setattr(common, "time", types.SimpleNamespace(monotonic=lambda: next(now), sleep=lambda s: None))
    with pytest.raises(RuntimeError, match="stalled"):
        common.step_ticks(None, 600)


def test_step_ticks_waits_for_a_slow_server(monkeypatch, tmp_path):
    common = load_common(monkeypatch, tmp_path)
    replies = iter(["100"] + ["%d %d" % (600 - i, 100 + i) for i in range(1, 600)] + ["0 700"])
    monkeypatch.setattr(common, "lua", lambda r, code: next(replies))
    now = iter(range(0, 100000, 100))  # 100 s between ticks, under the limit of 120 s
    monkeypatch.setattr(common, "time", types.SimpleNamespace(monotonic=lambda: next(now), sleep=lambda s: None))
    assert common.step_ticks(None, 600) == 600


def run_import(monkeypatch, tmp_path, revived, failed):
    """import_bp.py on a two-entity blueprint. Returns (exit, import.json, lua code sent after the revival)."""
    entities = [{"name": "a", "position": {"x": 0.5, "y": 0.5}}, {"name": "b", "position": {"x": 1.5, "y": 0.5}}]
    (tmp_path / "v2" / "stage2").mkdir(parents=True); (tmp_path / "v2" / "stage2" / "final_s2.txt").write_text("0abc")
    after, done = [], []

    def lua(r, code):
        if done:
            after.append(code)
        return "4" if "table.concat" in code else "0"

    def luaj(r, code):
        if "build_blueprint" in code:
            return {"code": 0, "ghosts": 2, "min_x": 0.5, "min_y": 0.5}
        if "revive" in code:
            done.append(True)
            return {"n": revived, "f": failed}
        after.append(code)
        return {"drills": 0, "bad": [], "nauvis": {}}

    fake = types.ModuleType("common")
    fake.__dict__.update(json=json, os=os, sys=sys, time=__import__("time"), S2=str(tmp_path), V2=str(tmp_path / "v2"), DESIGN="final_s2", ROOT=str(tmp_path), OUT=str(tmp_path), COUNT="count",
                         connect=lambda: None, lua=lua, luaj=luaj, blueprint=lambda: {"entities": entities},
                         dump=lambda name, obj: (tmp_path / name).write_text(json.dumps(obj)))
    monkeypatch.setitem(sys.modules, "common", fake)
    monkeypatch.syspath_prepend(str(GAME))
    code = None
    try:
        runpy.run_path(str(GAME / "import_bp.py"))
    except SystemExit as e:
        code = e.code
    return code, json.loads((tmp_path / "import.json").read_text()), after


@pytest.mark.parametrize("revived, failed", [(1, [{"name": "b", "x": 1.5, "y": 0.5}]), (1, {})])
def test_a_partial_import_aborts_before_the_setup(monkeypatch, tmp_path, revived, failed):
    code, rec, after = run_import(monkeypatch, tmp_path, revived, failed)
    assert "import failed" in code and rec["import"]["revived"] == 1 and "provenance" not in rec and "modules" not in rec
    assert after == ["storage.tmp_gh=nil storage.tmp_bp=nil"]


def test_a_complete_import_records_its_origin_and_sets_up(monkeypatch, tmp_path):
    code, rec, after = run_import(monkeypatch, tmp_path, 2, {})
    assert code is None and rec["provenance"]["blueprint_sha256"] and "modules" in rec
    assert any("tesi_provenance=helpers" in c for c in after)
