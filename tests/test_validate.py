from tesi.blueprint import decode, encode
from tesi.validate import validate

SIZES = {"bob-electronics-machine-3": (2, 2), "transport-belt": (1, 1), "inserter": (1, 1)}


def bp(*ents):
    return {"blueprint": {"item": "blueprint", "entities": [dict(entity_number=i + 1, **e) for i, e in enumerate(ents)]}}


def m(x, y): return {"name": "bob-electronics-machine-3", "position": {"x": x, "y": y}}


def test_roundtrip():
    b = bp(m(1, 1))
    assert decode(encode(b)) == b
    assert encode(b).startswith("0")


def test_collision_and_clean():
    assert any("collision" in e for e in validate(bp(m(1, 1), m(2, 1)), SIZES))
    assert validate(bp(m(1, 1), m(3, 1)), SIZES) == []


def test_unknown_prototype():
    assert any("unknown" in e for e in validate(bp({"name": "nope", "position": {"x": 0, "y": 0}}), SIZES))


def test_inserter_relative_vectors():
    ins = {"name": "inserter", "position": {"x": 2.5, "y": 0.5},
           "pickup_position": {"x": -1.0, "y": 0.0}, "drop_position": {"x": 1.0, "y": 0.0}}
    belt = {"name": "transport-belt", "position": {"x": 3.5, "y": 0.5}}
    assert validate(bp(m(1, 1), ins, belt), SIZES) == []
    bad = dict(ins, drop_position={"x": 3.0, "y": 0.0})
    assert any("drop_position" in e for e in validate(bp(m(1, 1), bad, belt), SIZES))
