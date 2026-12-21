"""The one pairing rule for underground belts, shared by the validator (connect.py) and the assembler (assemble.py).

max_distance (prototype) is the furthest an exit may stand from its entrance, counted entrance to exit: 5 for the vanilla yellow
belt, so 4 tiles in between. v2/assembly/router.cpp builds spans under the same limit (its `reach`)."""

VEC = {0: (0, -1), 4: (1, 0), 8: (0, 1), 12: (-1, 0)}


def partner(x, y, direction, name, max_distance, lookup):
    """(exit, distance) of the underground entrance on tile (x, y) facing `direction`, or None.

    lookup(x, y) gives the belt entity on a tile, or None. The first underground belt of the same name on the line that faces
    this way or the opposite way decides: it is the partner only if it is an exit facing the same way. Other tiers pass."""
    vx, vy = VEC[direction]
    for k in range(1, max_distance + 1):
        o = lookup(x + vx * k, y + vy * k)
        if o is None or o['name'] != name or o.get('direction', 0) not in (direction, (direction + 8) % 16):
            continue
        return (o, k) if o.get('direction', 0) == direction and o.get('type', 'input') == 'output' else None
    return None
