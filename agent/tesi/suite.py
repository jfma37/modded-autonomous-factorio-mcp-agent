"""The complete offline validation of a blueprint, shared by tools/run_check.py and the MCP validate_blueprint tool.

Four checks: layout (validate.validate: prototypes, entity numbers, collisions, inserter ends, loaders), connect (connect.check: belts, pipes,
ports, inserter rates), wires (copper wires between poles) and power (every electric entity inside a pole's supply square).
A check that cannot run is listed in "skipped" with the reason; it is never reported as passed."""
import copy, json

from .connect import check, load_protos, protos_from
from .validate import load_power, load_sizes, unpowered, validate
from .wires import load_wire_reach, validate_wires

SECTIONS = ("vanilla", "modified_vanilla", "added")
CHECKS = ("layout", "connect", "wires", "power")
INFINITY_LOADER = "ee-infinity-loader"


def load_context(data_path, merged_path=None) -> dict:
    """Prototype data for the four checks, from all-items.json. merged_path (build_merged.py output) is optional: without it the same data is merged in memory."""
    with open(data_path, encoding="utf-8") as f:
        data = json.load(f)
    if not any(k in data for k in SECTIONS):
        raise ValueError(f"{data_path}: the full validation needs the all-items.json format (vanilla / modified_vanilla / added)")
    if merged_path:
        protos, recipes = load_protos(merged_path)
    else:
        merged = {}
        for src in SECTIONS:
            for kind, entries in data.get(src, {}).items():
                if isinstance(entries, dict):
                    merged.setdefault(kind, {}).update(entries)
        protos, recipes = protos_from(merged)
    supply, consumers = load_power(data_path)
    return dict(sizes=load_sizes(data_path), protos=protos, recipes=recipes, reach=load_wire_reach(data_path), supply=supply, consumers=consumers)


def blueprints(obj) -> list:
    """Every blueprint in a decoded string: a single one, or all of a book, nested books included."""
    if "blueprint" in obj:
        return [obj["blueprint"]]
    return [b for entry in obj.get("blueprint_book", {}).get("blueprints", []) for b in blueprints(entry)]


def _to_relative(ents):
    """Absolute inserter vectors -> relative to the inserter centre, which is what the checks read."""
    for e in ents:
        for key in ("pickup_position", "drop_position"):
            v = e.get(key)
            if v is None or "inserter" not in e["name"]:
                continue
            x, y = (v["x"], v["y"]) if isinstance(v, dict) else v
            e[key] = [x - e["position"]["x"], y - e["position"]["y"]]


def run_suite(bp, ctx, rates=None, strict=False, relative=True) -> dict:
    """bp = {"blueprint": {...}}. strict = a whole factory: nothing may be powered or fed from outside the blueprint.
    rates = {recipe: crafts/s per machine}; without it the inserter rate and lane load checks of connect.check have nothing to compare with."""
    body = dict(bp["blueprint"])
    ents = body["entities"] = copy.deepcopy(body.get("entities", []))
    if not relative:
        _to_relative(ents)
    bp = dict(blueprint=body)
    sizes = ctx["sizes"]
    errors = {k: [] for k in CHECKS}
    skipped = []
    # an Editor Extensions infinity loader makes its own items, so it needs no container behind it
    own_source = {f"loader#{e.get('entity_number')} has nothing" for e in ents if e["name"] == INFINITY_LOADER}
    errors["layout"] = [m for m in validate(bp, sizes) if m.split(" at ")[0] not in own_source]
    r = check(bp, ctx["protos"], sizes, ctx["recipes"], rates, strict=strict)
    errors["connect"] = r["errors"]
    if not rates:
        skipped.append("connect: inserter rates and lane loads not compared with a design rate (no line sheet given)")
    errors["wires"] = validate_wires(bp, ctx["reach"])
    has_pole = any(e["name"] in ctx["supply"] for e in ents)
    has_consumer = any(e["name"] in ctx["consumers"] for e in ents)
    if has_pole or (strict and has_consumer):
        errors["power"] = unpowered(ents, sizes, ctx["supply"], ctx["consumers"])
    elif has_consumer:
        skipped.append("power: no electric poles in the blueprint, coverage not checked (use whole-factory mode to require it)")
    return dict(errors=errors, error_count=sum(map(len, errors.values())), warnings=r["warnings"], skipped=skipped, info=r["info"])
