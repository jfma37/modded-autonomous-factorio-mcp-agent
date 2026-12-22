"""The starved-machine and oxygen records of the stage 2 sampler (v2/stage2/game/sampler.py)."""
import collections, importlib.util, json, os, sys, types
from pathlib import Path

GAME = Path(__file__).resolve().parents[2] / "v2" / "stage2" / "game"


def load_sampler(monkeypatch, luaj=None):
    fake = types.ModuleType("common")
    fake.__dict__.update(json=json, os=os, sys=sys, time=types.SimpleNamespace(time=lambda: 0.0), step_ticks=lambda r, n: n, lua=lambda r, code: "0", luaj=luaj, AREA=((0, 0), (1, 1)))
    monkeypatch.setitem(sys.modules, "common", fake)
    monkeypatch.delitem(sys.modules, "topup_crude", raising=False)
    monkeypatch.syspath_prepend(str(GAME))
    spec = importlib.util.spec_from_file_location("stage2_sampler", GAME / "sampler.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    monkeypatch.delitem(sys.modules, "topup_crude", raising=False)
    return m


def test_starved_summary_counts_what_is_missing_per_recipe_and_machine(monkeypatch):
    m = load_sampler(monkeypatch)
    watched = [("board", 1.0, 2.0), ("board", 3.0, 2.0), ("brain", 9.0, 9.0)]
    out = m.starved_summary(watched, [[[1, "solder,cable"], [2, "cable"]], {}, [[1, "cable"]]])
    assert out["board"]["samples"] == 6 and out["board"]["starved"] == 3
    assert out["board"]["missing"] == {"solder": 1, "cable": 3} and out["board"]["only"] == {"cable": 2}
    assert out["board"]["machines"] == {"1,2": {"solder": 1, "cable": 2}, "3,2": {"cable": 1}}
    assert out["brain"] == {"samples": 3, "starved": 0, "missing": {}, "only": {}, "machines": {}}


def test_starved_machine_with_everything_in_stock_is_still_counted(monkeypatch):
    out = load_sampler(monkeypatch).starved_summary([("board", 1.0, 2.0)], [[[1, ""]]])
    assert out["board"]["starved"] == 1 and not out["board"]["missing"] and out["board"]["machines"] == {"1,2": {"?": 1}}


def test_oxygen_made_and_used_per_recipe(monkeypatch):
    m = load_sampler(monkeypatch)
    assert m.fluid_by_recipe({"electrolysis": 120, "steel": 60}, {"electrolysis": [30, 0], "steel": [0, 50], "acid": [0, 10]}) == {
        "electrolysis": {"made_s": 60.0, "used_s": 0.0}, "steel": {"made_s": 0.0, "used_s": 50.0}, "acid": {"made_s": 0.0, "used_s": 0.0}}


def test_window_asks_every_ten_seconds_and_reports_both(monkeypatch):
    asked = []
    m = load_sampler(monkeypatch, luaj=lambda r, code: asked.append(code) or [[1, "solder"]])
    meter = object.__new__(m.Meter)
    sample = lambda n: {"tick": 3600 * n, "m": [1, 10.0 * n], "d": [], "brains": 1, "networks": 1, "plants": {}, "pj": {}, "mined": {}}
    flow = {"flow": {}, "levels": {}, "over": {f: {"voided": 0, "header": 0} for f in m.OVER}}
    n = iter(range(1, 99))
    meter.__dict__.update(r=None, last=sample(0), fs=flow, topup=0, machines=[{"n": "machine", "rec": "board", "x": 1.0, "y": 2.0}], drills=[], status={1: "item_ingredient_shortage"},
                          watched=[("board", 1.0, 2.0)], oxygen={"board": [0, 5]}, setup={"resources": []}, sample=lambda: sample(next(n)), extras=dict, power=dict,
                          fluid_state=lambda: flow, alumina_belts=dict, coal_belts=dict, ore_belts=dict, unpowered=list)
    w = meter.window()
    assert asked == [m.MISSING] * m.NSUB
    assert w["starved"]["board"] == {"samples": 6, "starved": 6, "missing": {"solder": 6}, "only": {"solder": 6}, "machines": {"1,2": {"solder": 6}}}
    assert w["oxygen_by_recipe"] == {"board": {"made_s": 0.0, "used_s": 5.0}}
    json.dumps(w)
