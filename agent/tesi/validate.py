"""Offline layout validator. Sizes come ONLY from all-items.json (or the old registry format).

Checks: unknown prototypes, duplicate entity numbers, bounding-box collisions, inserter pickup/drop endpoints.
Inserter pickup_position / drop_position are RELATIVE vectors from the inserter
centre (project convention, incl. +-0.2 lane offsets) unless relative=False.
Belt/pipe connectivity is NOT checked yet; power coverage is optional (validate_power).
"""
import json
import math
from collections import Counter
from dataclasses import dataclass

EPS = 1e-6


def _tile_size(proto: dict) -> tuple:
    if proto.get("tile_width") and proto.get("tile_height"):
        return proto["tile_width"], proto["tile_height"]
    box = proto.get("collision_box") or [[-0.5, -0.5], [0.5, 0.5]]
    if isinstance(box, dict):
        box = [box["left_top"], box["right_bottom"]]
    (x0, y0), (x1, y1) = [(p["x"], p["y"]) if isinstance(p, dict) else p[:2] for p in box[:2]]
    return max(1, math.ceil(x1 - x0 - 0.05)), max(1, math.ceil(y1 - y0 - 0.05))


def load_sizes(path) -> dict:
    """name -> (width, height) from all-items.json, or from the old registry format."""
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    sizes = {}
    if not any(k in data for k in ("vanilla", "modified_vanilla", "added")):
        for sect in ("machines", "logistics"):
            for name, v in data.get(sect, {}).items():
                if v.get("size"):
                    sizes[name] = tuple(v["size"])
        return sizes
    for section in ("vanilla", "modified_vanilla", "added"):  # later overrides earlier
        for protos in data.get(section, {}).values():
            for name, proto in protos.items():
                # only entity prototypes carry a box; items, recipes, fluids do not
                if isinstance(proto, dict) and ("collision_box" in proto or "tile_width" in proto):
                    sizes[name] = _tile_size(proto)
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
    if e.get("direction", 0) in (4, 12):  # east / west: non-square entities are rotated
        w, h = h, w
    p = e["position"]
    return Box(e["name"], p["x"] - w / 2, p["y"] - h / 2, p["x"] + w / 2, p["y"] + h / 2)


def validate(bp: dict, sizes: dict, relative: bool = True, inserters=("inserter",)) -> list[str]:
    ents = bp["blueprint"]["entities"]
    errs: list[str] = []
    boxes: list[tuple[dict, Box]] = []
    counts = Counter(e["entity_number"] for e in ents if "entity_number" in e)
    errs += [f"duplicate entity_number {n} ({c} entities): the game cannot import it" for n, c in counts.items() if c > 1]
    for e in ents:
        if e["name"] not in sizes:
            errs.append(f"unknown prototype (not in registry sizes): {e['name']} #{e.get('entity_number')}")
            continue
        boxes.append((e, _box(e, sizes)))
    # collisions: boxes that share a tile cell (same pairs and order as the plain O(n^2) scan)
    cells = {}
    for i, (_, b) in enumerate(boxes):
        for cx in range(math.floor(b.x0 + EPS), math.ceil(b.x1 - EPS)):
            for cy in range(math.floor(b.y0 + EPS), math.ceil(b.y1 - EPS)):
                cells.setdefault((cx, cy), []).append(i)
    pairs = set()
    for lst in cells.values():
        for a_ in range(len(lst)):
            for b_ in range(a_ + 1, len(lst)):
                i, j = lst[a_], lst[b_]
                if boxes[i][1].overlaps(boxes[j][1]): pairs.add((min(i, j), max(i, j)))
    for i, j in sorted(pairs):
        ea, eb = boxes[i][0], boxes[j][0]
        errs.append(f"collision: {ea['name']}#{ea.get('entity_number')} x {eb['name']}#{eb.get('entity_number')}")
    hits = _point_index(boxes)
    # inserter endpoints must land on something
    for e, _ in boxes:
        if "inserter" not in e["name"]:
            continue
        p = e["position"]
        for key in ("pickup_position", "drop_position"):
            v = e.get(key)
            if v is None:
                continue  # default vector, assumed valid
            vx, vy = (v["x"], v["y"]) if isinstance(v, dict) else v  # the game exports [x, y]
            x, y = (p["x"] + vx, p["y"] + vy) if relative else (vx, vy)
            if not hits(x, y, e):
                errs.append(f"inserter#{e.get('entity_number')} {key} ({x:.2f},{y:.2f}) hits nothing")
    errs += _loader_errors(boxes, hits)
    return errs


def _point_index(boxes):
    """hits(x, y, skip): does any box other than skip's contain the point (box edges included, as Box.contains)."""
    cells = {}
    for e, b in boxes:
        for cx in range(math.floor(b.x0 - EPS), math.floor(b.x1 + EPS) + 1):
            for cy in range(math.floor(b.y0 - EPS), math.floor(b.y1 + EPS) + 1):
                cells.setdefault((cx, cy), []).append((e, b))
    def hits(x, y, skip):
        return any(o is not skip and b.contains(x, y) for o, b in cells.get((math.floor(x), math.floor(y)), []))
    return hits


def _loader_errors(boxes, hits=None) -> list[str]:
    """A 1x1 loader needs something on its container side: ahead when loading in ("input"),
    behind when unloading ("output")."""
    ahead = {0: (0, -1), 4: (1, 0), 8: (0, 1), 12: (-1, 0)}
    errs = []
    for e, _ in boxes:
        if "loader" not in e["name"] or e.get("type") not in ("input", "output"):
            continue
        dx, dy = ahead[e.get("direction", 0)]
        sign = 1 if e["type"] == "input" else -1
        x, y = e["position"]["x"] + sign * dx, e["position"]["y"] + sign * dy
        if not (hits(x, y, e) if hits else any(b.contains(x, y) for o, b in boxes if o is not e)):
            errs.append(f"loader#{e.get('entity_number')} has nothing at ({x:.2f},{y:.2f}) to load/unload")
    return errs


def load_power(path) -> tuple[dict, set]:
    """From all-items.json: {pole name: supply distance} and the names of electric consumers."""
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    supply, consumers = {}, set()
    for section in ("vanilla", "modified_vanilla", "added"):
        for kind, protos in data.get(section, {}).items():
            for name, proto in protos.items():
                if not isinstance(proto, dict):
                    continue
                if kind == "electric-pole" and proto.get("supply_area_distance"):
                    supply[name] = proto["supply_area_distance"]
                source = proto.get("energy_source")
                if (isinstance(source, dict) and source.get("type") == "electric"
                        and "collision_box" in proto and kind != "electric-energy-interface"):
                    consumers.add(name)
    return supply, consumers


def unpowered(ents: list, sizes: dict, supply: dict, consumers: set) -> list[str]:
    """Consumers whose box does not overlap the supply square of any pole in the blueprint (every pole type counts)."""
    cell, grid = 20, {}
    for e in ents:
        r = supply.get(e["name"])
        if r is None:
            continue
        x, y = e["position"]["x"], e["position"]["y"]
        for cx in range(math.floor((x - r) / cell), math.floor((x + r) / cell) + 1):
            for cy in range(math.floor((y - r) / cell), math.floor((y + r) / cell) + 1):
                grid.setdefault((cx, cy), []).append(Box(e["name"], x - r, y - r, x + r, y + r))
    bad = []
    for e in ents:
        if e["name"] not in consumers or e["name"] not in sizes:
            continue
        b = _box(e, sizes)
        cells = ((cx, cy) for cx in range(math.floor(b.x0 / cell), math.floor(b.x1 / cell) + 1)
                 for cy in range(math.floor(b.y0 / cell), math.floor(b.y1 / cell) + 1))
        if not any(b.overlaps(a) for c in cells for a in grid.get(c, [])):
            bad.append(f"unpowered {e['name']}#{e.get('entity_number')} at {math.floor(b.x0 + EPS)},{math.floor(b.y0 + EPS)}")
    return bad


def validate_power(bp: dict, sizes: dict, supply: dict, consumers: set,
                   substations=(), substation="ee-super-substation") -> list[str]:
    """Each consumer must overlap a substation's supply square. `substations` adds (x, y)
    positions of substations outside the blueprint, in blueprint coordinates."""
    ents = bp["blueprint"]["entities"]
    reach = supply[substation]
    centres = [(e["position"]["x"], e["position"]["y"]) for e in ents if e["name"] == substation]
    areas = [Box(substation, x - reach, y - reach, x + reach, y + reach)
             for x, y in centres + list(substations)]
    return [f"unpowered: {e['name']} #{e.get('entity_number')} is outside every substation supply area"
            for e in ents
            if e["name"] in consumers and e["name"] in sizes
            and not any(_box(e, sizes).overlaps(a) for a in areas)]
