"""MCP server: a handful of build/measure tools, no movement, mining or crafting.

Env: FACTORIO_RCON_HOST, FACTORIO_RCON_PORT, FACTORIO_RCON_PASSWORD, TESI_REGISTRY.
Run: python -m mcp_server.server
"""
import json, os
from mcp.server.fastmcp import FastMCP

from tesi.blueprint import decode
from tesi.validate import load_sizes, validate
from .rcon import Rcon

mcp = FastMCP("tesi-factorio")
_rcon = None


def rcon() -> Rcon:
    global _rcon
    if _rcon is None:
        _rcon = Rcon(os.environ.get("FACTORIO_RCON_HOST", "127.0.0.1"),
                     int(os.environ.get("FACTORIO_RCON_PORT", "27015")),
                     os.environ.get("FACTORIO_RCON_PASSWORD", ""))
    return _rcon


@mcp.tool()
def validate_blueprint(blueprint_string: str, relative_inserter_vectors: bool = True) -> str:
    """Offline check (no game): unknown prototypes, collisions, inserter endpoints."""
    sizes = load_sizes(os.environ["TESI_REGISTRY"])
    errs = validate(decode(blueprint_string), sizes, relative_inserter_vectors)
    return json.dumps({"ok": not errs, "errors": errs[:50], "error_count": len(errs)})


@mcp.tool()
def clear_area(x1: float, y1: float, x2: float, y2: float) -> str:
    """Destroy every entity in the rectangle."""
    return rcon().call("clear_area", x1, y1, x2, y2)


@mcp.tool()
def place_source(kind: str, name: str, x: float, y: float, count: int = 100) -> str:
    """Boundary supply: kind='item' (infinity chest) or 'fluid' (infinity pipe)."""
    return rcon().call("place_source", kind, name, x, y, count)


@mcp.tool()
def import_blueprint(blueprint_string: str, x: float, y: float) -> str:
    """Build a whole blueprint at x,y in one call (no reach limit)."""
    return rcon().call("import_blueprint", blueprint_string, x, y)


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


if __name__ == "__main__":
    mcp.run()
