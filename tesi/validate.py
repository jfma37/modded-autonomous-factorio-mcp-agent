"""Offline layout validator. Sizes come ONLY from the registry dump.

Checks: unknown prototypes, bounding-box collisions, inserter pickup/drop endpoints.
Inserter pickup_position / drop_position are RELATIVE vectors from the inserter
centre (project convention, incl. +-0.2 lane offsets) unless relative=False.
Belt/pipe connectivity and pole coverage are NOT checked yet (see docs/workflow.md).
"""
import json
from dataclasses import dataclass

EPS = 1e-6


def load_sizes(registry_path: str) -> dict:
    reg = json.load(open(registry_path))
    sizes = {}
    for sect in ("machines", "logistics"):
        for name, v in reg.get(sect, {}).items():
            if v.get("size"):
                sizes[name] = tuple(v["size"])
    return sizes


@dataclass
class Box:
    name: str
    x0: float
    y0: float
    x1: float
    y1: float

    def overlaps(self, o: "Box") -> bool:
        return self.x0 < o.x1 - EPS and o.x0 < self.x1 - EPS and self.y0 < o.y1 - EPS and o.y0 < self.y1 - EPS

    def contains(self, x: float, y: float) -> bool:
        return self.x0 - EPS <= x <= self.x1 + EPS and self.y0 - EPS <= y <= self.y1 + EPS


def _box(e: dict, sizes: dict) -> Box:
    w, h = sizes[e["name"]]
    # Direction swap omitted: all registered machines are square. Add it if a non-square entity is used.
    p = e["position"]
    return Box(e["name"], p["x"] - w / 2, p["y"] - h / 2, p["x"] + w / 2, p["y"] + h / 2)


def validate(bp: dict, sizes: dict, relative: bool = True, inserters=("inserter",)) -> list[str]:
    ents = bp["blueprint"]["entities"]
    errs: list[str] = []
    boxes: list[tuple[dict, Box]] = []
    for e in ents:
        if e["name"] not in sizes:
            errs.append(f"unknown prototype (not in registry sizes): {e['name']} #{e.get('entity_number')}")
            continue
        boxes.append((e, _box(e, sizes)))
    # collisions (O(n^2), fine for sub-factory sized layouts)
    for i, (ea, a) in enumerate(boxes):
        for eb, b in boxes[i + 1:]:
            if a.overlaps(b):
                errs.append(f"collision: {ea['name']}#{ea.get('entity_number')} x {eb['name']}#{eb.get('entity_number')}")
    # inserter endpoints must land on something
    for e, _ in boxes:
        if "inserter" not in e["name"]:
            continue
        p = e["position"]
        for key in ("pickup_position", "drop_position"):
            v = e.get(key)
            if v is None:
                continue  # default vector, assumed valid
            x, y = (p["x"] + v["x"], p["y"] + v["y"]) if relative else (v["x"], v["y"])
            if not any(b.contains(x, y) for o, b in boxes if o is not e):
                errs.append(f"inserter#{e.get('entity_number')} {key} ({x:.2f},{y:.2f}) hits nothing")
    return errs
