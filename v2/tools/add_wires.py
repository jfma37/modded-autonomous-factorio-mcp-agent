#!/usr/bin/env python3
"""Add copper wires between the electric poles of a blueprint (json or 0eN... string) and write <out>.json / <out>.txt.
Why: a blueprint built by script does not connect its poles (slice 3 test: 24 poles in 21 networks). Factorio 2.x blueprints carry the wires as "wires": [[a, 5, b, 5], ...].
Only poles within reach (maximum_wire_distance of both) are joined, shortest links first; poles of the blueprint that are already wired keep their wires.
Usage: add_wires.py <blueprint.json|blueprint.txt> <out-prefix> --all-items ../../data/all-items.json --tesi-path ../../agent"""
import argparse, json, sys
ap = argparse.ArgumentParser(); ap.add_argument('src'); ap.add_argument('out'); ap.add_argument('--all-items', required=True); ap.add_argument('--tesi-path', required=True); a = ap.parse_args()
sys.path.insert(0, a.tesi_path)
from tesi.blueprint import decode, encode
from tesi.wires import load_wire_reach, wire_poles, validate_wires
text = open(a.src).read().strip()
bp = json.loads(text) if text.startswith('{') else decode(text)
reach = load_wire_reach(a.all_items)
before = len(bp['blueprint'].get('wires', []))
bp['blueprint'].setdefault('wires', []).extend(wire_poles(bp, reach))
errs = validate_wires(bp, reach)
json.dump(bp, open(a.out + '.json', 'w')); open(a.out + '.txt', 'w').write(encode(bp))
print(f"wires {before} -> {len(bp['blueprint']['wires'])}; remaining findings: {errs or 'none'}")
