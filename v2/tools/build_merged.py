#!/usr/bin/env python3
"""all-items.json (vanilla / modified_vanilla / added) -> merged.json in data-raw-dump shape {type:{name:proto}}.
Usage: build_merged.py ../all-items.json merged.json"""
import json, sys
a = json.load(open(sys.argv[1])); m = {}
for src in ('vanilla', 'modified_vanilla', 'added'):
    for t, d in a[src].items():
        if isinstance(d, dict): m.setdefault(t, {}).update(d)
json.dump(m, open(sys.argv[2], 'w')); print(len(m), 'types,', len(m['recipe']), 'recipes')
