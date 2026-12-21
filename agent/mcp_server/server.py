"""MCP server: a handful of build/measure tools, no movement, mining or crafting.

Env: FACTORIO_RCON_HOST, FACTORIO_RCON_PORT (default: tesi.saves.RCON_PORT, 27015 or 27016 for v2), FACTORIO_RCON_PASSWORD, TESI_REGISTRY (default: ../data/all-items.json).
Run: python -m mcp_server.server
"""
import json, os, threading
from pathlib import Path
from mcp.server.fastmcp import FastMCP

from tesi import milestone
from tesi.blueprint import decode
from tesi.saves import RCON_PORT, SaveError, save_snapshot
from tesi.suite import CHECKS, blueprints, load_context, run_suite
from .rcon import Rcon

mcp = FastMCP("tesi-factorio")
_rcon = None
_rcon_lock = threading.Lock()


def rcon() -> Rcon:
    global _rcon
    with _rcon_lock:
        if _rcon is None:
            _rcon = Rcon(os.environ.get("FACTORIO_RCON_HOST", "127.0.0.1"),
                         int(os.environ.get("FACTORIO_RCON_PORT", RCON_PORT)),
                         os.environ.get("FACTORIO_RCON_PASSWORD", ""))
    return _rcon


@mcp.tool()
def validate_blueprint(blueprint_string: str, relative_inserter_vectors: bool = True,
                       whole_factory: bool = False) -> str:
    """Offline check (no game) of a blueprint or book: layout (prototypes, collisions, inserter ends), connectivity
    (belts, pipes, ports), pole wires and power coverage. ok is true only with zero errors; `skipped` lists what was
    not checked. whole_factory=True: nothing is powered or fed from outside the blueprint."""
    default = Path(__file__).resolve().parents[2] / "data" / "all-items.json"
    ctx = load_context(os.environ.get("TESI_REGISTRY", default))
    bps = blueprints(decode(blueprint_string))
    errors, warnings, skipped, counts = [], [], [], dict.fromkeys(CHECKS, 0)
    for i, body in enumerate(bps):
        r = run_suite({"blueprint": body}, ctx, strict=whole_factory, relative=relative_inserter_vectors)
        tag = f"{body.get('label', i)}: " if len(bps) > 1 else ""
        for k in CHECKS:
            counts[k] += len(r["errors"][k])
            errors += [f"{tag}{k}: {m}" for m in r["errors"][k]]
        warnings += [tag + m for m in r["warnings"]]
        skipped += [m for m in r["skipped"] if m not in skipped]
    if not bps:
        errors.append("no blueprint found in the string")
    return json.dumps({"ok": not errors, "error_count": len(errors), "errors": errors[:50], "checks": counts,
                       "warning_count": len(warnings), "warnings": warnings[:20], "skipped": skipped})


@mcp.tool()
def clear_area(x1: float, y1: float, x2: float, y2: float, substations: bool = False) -> str:
    """Destroy entities in the rectangle, keeping Editor Extensions ones.
    substations=True also removes added substations (rerun place_power afterwards)."""
    return rcon().call("clear_area", x1, y1, x2, y2, substations)


@mcp.tool()
def place_source(kind: str, name: str, x: float, y: float, count: int = 100) -> str:
    """Boundary supply: kind='item' (infinity chest) or 'fluid' (infinity pipe)."""
    return rcon().call("place_source", kind, name, x, y, count)


@mcp.tool()
def import_blueprint(blueprint_string: str, x: float, y: float) -> str:
    """Build a whole blueprint at x,y in one call (no reach limit). ok is false if not every entity was built."""
    return rcon().call("import_blueprint", blueprint_string, x, y, timeout=600)


@mcp.tool()
def read_area(x1: float, y1: float, x2: float, y2: float) -> str:
    """Export what is actually built as a blueprint string (compare with the plan)."""
    return rcon().call("read_area", x1, y1, x2, y2)


@mcp.tool()
def start_measure(item: str, window_ticks: int, x: float, y: float) -> str:
    """Start counting `item` arriving in the output container at x,y."""
    return rcon().call("start_measure", item, window_ticks, x, y)


@mcp.tool()
def measure_result() -> str:
    """items/s so far; `done` is true once window_ticks have elapsed."""
    return rcon().call("result")


@mcp.tool()
def get_status(x1: float, y1: float, x2: float, y2: float) -> str:
    """Histogram of assembler statuses (working / no_ingredients / full_output ...)."""
    return rcon().call("get_status", x1, y1, x2, y2)


@mcp.tool()
def set_speed(speed: float) -> str:
    """Game speed multiplier. Measure in ticks, never wall-clock."""
    return rcon().call("set_speed", speed)


@mcp.tool()
def place_power(x1: float, y1: float, x2: float, y2: float) -> str:
    """Cover the rectangle with wired infinity substations (one accumulator). Call after building."""
    return rcon().call("place_power", x1, y1, x2, y2)


@mcp.tool()
def check_power(x1: float, y1: float, x2: float, y2: float) -> str:
    """Unpowered electric entities in the area, and the number of substation networks (must be 1)."""
    return rcon().call("check_power", x1, y1, x2, y2)


@mcp.tool()
def save_as(blueprint_name: str) -> str:
    """Snapshot named factorio-testworld-<blueprint_name>. ONLY when the owner asks or that
    blueprint is completed. Never overwrites."""
    saves = Path(__file__).resolve().parents[2] / "factorio-test" / "saves"
    try:
        name = save_snapshot(blueprint_name, saves, lambda n: '"ok":true' in rcon().call("save_as", n))
    except (OSError, SaveError, ValueError) as why:
        return json.dumps({"ok": False, "err": str(why)})
    return json.dumps({"ok": True, "name": name})


@mcp.tool()
def add_item_sink(x: float, y: float, direction: str) -> str:
    """Void an item belt: Ultimate loader at (x,y), the free tile after the belt, into a Void Chest."""
    return rcon().call("add_item_sink", x, y, direction)


@mcp.tool()
def complete_milestone(name: str, targets: dict[str, float], x1: float, y1: float, x2: float, y2: float,
                       push: bool = False) -> str:
    """ONLY for a blueprint that is built in factorio-testworld and works. Checks validator, power and
    measured output per second, then Save as, records it in milestones/ and commits."""
    repo = Path(__file__).resolve().parents[2]
    try:
        return milestone.complete(rcon(), name, targets, (x1, y1, x2, y2), repo=repo,
                                  saves=repo / "factorio-test" / "saves",
                                  items_json=repo / "data" / "all-items.json", do_push=push)
    except milestone.Refused as why:
        return json.dumps({"ok": False, "refused": str(why)})


if __name__ == "__main__":
    mcp.run()
