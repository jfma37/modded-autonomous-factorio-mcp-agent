"""The shared offline validation (tesi/suite.py) and the exit code of tools/run_check.py."""
import json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "agent" / "tools"))
sys.path.insert(0, str(ROOT / "v2" / "stage2" / "game"))

import pytest

import run_check
from fidelity_rules import unexpected
from tesi.blueprint import encode
from tesi.suite import CHECKS, blueprints, load_context, run_suite

DATA = ROOT / "data" / "all-items.json"


@pytest.fixture(scope="module")
def ctx():
    return load_context(DATA)


def ent(n, name, x, y, **kw):
    return dict(entity_number=n, name=name, position=dict(x=x, y=y), **kw)


def bp(*ents, **kw):
    return {"blueprint": dict(entities=list(ents), **kw)}


POLE, MACHINE = "medium-electric-pole", "bob-electronics-machine-3"
GOOD = bp(ent(1, POLE, 0.5, 0.5), ent(2, MACHINE, 2, 1))


def test_clean_blueprint_has_all_four_checks(ctx):
    r = run_suite(GOOD, ctx, strict=True)
    assert set(r["errors"]) == set(CHECKS) and r["error_count"] == 0


@pytest.mark.parametrize("check, bad", [
    ("layout", bp(ent(1, MACHINE, 1, 1), ent(2, MACHINE, 1, 1))),
    ("connect", bp(ent(1, "bob-ultimate-underground-belt", 0.5, 0.5, type="input"))),
    ("wires", bp(ent(1, POLE, 0.5, 0.5), ent(2, POLE, 50.5, 0.5))),
    ("power", bp(ent(1, POLE, 0.5, 0.5), ent(2, MACHINE, 41, 1))),
])
def test_each_check_reports_its_defect(ctx, check, bad):
    assert run_suite(bad, ctx)["errors"][check]


def test_missing_poles_are_skipped_for_a_block_and_fail_a_factory(ctx):
    block = bp(ent(1, MACHINE, 1, 1))
    r = run_suite(block, ctx)
    assert r["error_count"] == 0 and any(s.startswith("power:") for s in r["skipped"])
    assert run_suite(block, ctx, strict=True)["errors"]["power"]


def test_input_is_not_modified_and_books_are_walked(ctx):
    before = json.dumps(GOOD)
    run_suite(GOOD, ctx, relative=False)
    assert json.dumps(GOOD) == before
    book = {"blueprint_book": {"blueprints": [GOOD, {"blueprint_book": {"blueprints": [GOOD]}}]}}
    assert len(blueprints(book)) == 2


def test_run_check_exit_code(tmp_path):
    for name, obj, code in (("good", GOOD, 0), ("bad", bp(ent(1, MACHINE, 1, 1), ent(2, MACHINE, 1, 1)), 1),
                            ("empty", {"blueprint_book": {"blueprints": []}}, 1)):
        f = tmp_path / f"{name}.txt"
        f.write_text(encode(obj))
        assert run_check.main([str(f), "--all-items", str(DATA)]) == code, name


def test_fidelity_keeps_only_unexplained_differences():
    protos = {"void": {"_type": "furnace"}, "mixer": {"_type": "assembling-machine", "fluid_boxes_off_when_no_fluid_recipe": True}}
    design = [ent(1, "void", 0, 0, recipe="v"), ent(2, "mixer", 5, 0, recipe="plate", direction=4), ent(3, "mixer", 9, 0, recipe="wet", direction=4)]
    recipes = {"plate": {"ingredients": [{"type": "item"}]}, "wet": {"ingredients": [{"type": "fluid"}]}}
    diff = lambda name, x, got: dict(name=name, x=x, y=0, got=got)
    rec = dict(differences={"recipe": {"items": [diff("void", 0, None)]}, "direction": {"items": [diff("mixer", 5, 0)]}},
               extra_in_world=[{"n": "item-request-proxy"}], count_differences={"item-request-proxy": [0, 1]})
    assert unexpected(design, rec, protos, recipes) == {}
    rec["differences"]["direction"]["items"].append(diff("mixer", 9, 0))
    rec["differences"]["missing"] = {"items": [diff("void", 0, None)]}
    rec["extra_in_world"].append({"n": "void"})
    assert unexpected(design, rec, protos, recipes) == {"direction": 1, "missing": 1, "extra in world": 1}
