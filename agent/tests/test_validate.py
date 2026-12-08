import json

from tesi.blueprint import decode, encode
from tesi.saves import snapshot_name
from tesi.validate import load_sizes, validate, validate_power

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


def test_list_vectors_and_rotation():
    sizes = dict(SIZES, splitter=(2, 1))
    ins = {"name": "inserter", "position": {"x": 2.5, "y": 0.5},
           "pickup_position": [-1.0, 0.0], "drop_position": [1.0, 0.0]}
    belt = {"name": "transport-belt", "position": {"x": 3.5, "y": 0.5}}
    assert validate(bp(m(1, 1), ins, belt), sizes) == []
    split = {"name": "splitter", "position": {"x": 5.5, "y": 1.0}, "direction": 4}
    side = {"name": "transport-belt", "position": {"x": 6.5, "y": 0.5}}
    assert validate(bp(split, side), sizes) == []


def test_load_sizes_all_items(tmp_path):
    data = {
        "vanilla": {"splitter": {"s": {"collision_box": [[-0.9, -0.4], [0.9, 0.4]]}},
                    "item": {"iron-plate": {"stack_size": 100}}},
        "modified_vanilla": {"furnace": {"f": {"collision_box": [[-0.7, -0.7], [0.7, 0.7]]}}},
        "added": {"furnace": {"f": {"tile_width": 3, "tile_height": 3}}},
    }
    p = tmp_path / "all-items.json"
    p.write_text(json.dumps(data))
    assert load_sizes(p) == {"s": (2, 1), "f": (3, 3)}
    p.write_text(json.dumps({"machines": {"m": {"size": [2, 2]}}}))
    assert load_sizes(p) == {"m": (2, 2)}


def test_power_coverage():
    sub = {"name": "ee-super-substation", "position": {"x": 0, "y": 0}}
    sizes = dict(SIZES, **{"ee-super-substation": (2, 2)})
    args = (sizes, {"ee-super-substation": 64}, {"inserter"})
    ins = lambda x: {"name": "inserter", "position": {"x": x, "y": 0.5}}
    assert validate_power(bp(sub, ins(63.5)), *args) == []
    assert any("unpowered" in e for e in validate_power(bp(sub, ins(80.5)), *args))
    assert validate_power(bp(ins(80.5)), *args, substations=[(60, 0)]) == []


def test_snapshot_name(tmp_path):
    first = snapshot_name("tesi bobs copper wires", tmp_path)
    assert first == "factorio-testworld-tesi bobs copper wires"
    (tmp_path / f"{first}.zip").write_text("")
    assert snapshot_name("tesi bobs copper wires", tmp_path) == first + "-2"
    assert snapshot_name("a/b: c", tmp_path) == "factorio-testworld-a-b- c"


def test_loader_needs_container():
    sizes = {"mdrn-ultimate-loader": (1, 1), "void-chest": (1, 1)}
    loader = {"name": "mdrn-ultimate-loader", "position": {"x": 0.5, "y": 0.5}, "direction": 4, "type": "input"}
    chest = {"name": "void-chest", "position": {"x": 1.5, "y": 0.5}}
    assert validate(bp(loader, chest), sizes) == []
    assert any("loader" in e for e in validate(bp(loader), sizes))
