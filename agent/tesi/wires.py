"""Copper wires between electric poles in a blueprint.
Factorio 2.x stores them in the blueprint as "wires": [[entity_a, 5, entity_b, 5], ...] (5 = pole copper connector; read from a real blueprint, blueprints/power/810MW steam turbines (fixed).txt).
A blueprint built by script (create_entity, raise_built) has NO automatic pole connections: slice 3 imported that way left 24 poles in 21 separate networks (measured 2026-12-12), so every
generated blueprint should carry its wires. wire_poles() adds the fewest wires that join all poles that are within reach of each other; validate_wires() reports what is still split."""
import json, math
COPPER = 5


def load_wire_reach(path) -> dict:
    """From all-items.json: {pole name: maximum_wire_distance}."""
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    out = {}
    for section in ("vanilla", "modified_vanilla", "added"):
        for name, proto in data.get(section, {}).get("electric-pole", {}).items():
            if isinstance(proto, dict) and proto.get("maximum_wire_distance"):
                out[name] = proto["maximum_wire_distance"]
    return out


def _poles(bp, reach):
    return [(e["entity_number"], e["position"]["x"], e["position"]["y"], reach[e["name"]]) for e in bp["blueprint"]["entities"] if e["name"] in reach]


def _find(par, x):
    while par[x] != x:
        par[x] = par[par[x]]
        x = par[x]
    return x


def _groups(bp, poles):
    """Union-find over the poles joined by the wires already in the blueprint (copper pole to pole)."""
    par = {p[0]: p[0] for p in poles}
    for a, ca, b, cb in bp["blueprint"].get("wires", []):
        if ca == COPPER and cb == COPPER and a in par and b in par:
            par[_find(par, a)] = _find(par, b)
    return par


def wire_poles(bp: dict, reach: dict) -> list:
    """Returns the new wires [[a, 5, b, 5], ...] that join all poles which can be joined (shortest links first). Poles that are out of reach of every other pole stay alone."""
    poles = _poles(bp, reach)
    par = _groups(bp, poles)
    cell = max((p[3] for p in poles), default=1)
    grid = {}
    for i, p in enumerate(poles):
        grid.setdefault((int(p[1] // cell), int(p[2] // cell)), []).append(i)
    cand = []
    for i, p in enumerate(poles):
        cx, cy = int(p[1] // cell), int(p[2] // cell)
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                for j in grid.get((cx + dx, cy + dy), []):
                    if j <= i:
                        continue
                    q = poles[j]; d = math.hypot(p[1] - q[1], p[2] - q[2])
                    if d <= min(p[3], q[3]) + 1e-9:
                        cand.append((d, p[0], q[0]))
    new = []
    for d, a, b in sorted(cand):
        ra, rb = _find(par, a), _find(par, b)
        if ra != rb:
            par[ra] = rb
            new.append([a, COPPER, b, COPPER])
    return new


def validate_wires(bp: dict, reach: dict) -> list:
    """Errors: a wire to something that is not a pole or longer than the poles' reach; more than one pole network (poles that could not be joined are reported once)."""
    poles = _poles(bp, reach); pos = {p[0]: p for p in poles}; errs = []
    for a, ca, b, cb in bp["blueprint"].get("wires", []):
        if ca != COPPER or cb != COPPER:
            continue
        if a not in pos or b not in pos:
            errs.append(f"wire {a}-{b}: not a pole")
            continue
        d = math.hypot(pos[a][1] - pos[b][1], pos[a][2] - pos[b][2])
        if d > min(pos[a][3], pos[b][3]) + 1e-9:
            errs.append(f"wire {a}-{b} is {d:.1f} tiles long, reach {min(pos[a][3], pos[b][3])}")
    par = _groups(bp, poles)
    n = len({_find(par, p[0]) for p in poles})
    if n > 1:
        errs.append(f"{len(poles)} poles form {n} separate networks (no wires between them)")
    return errs
