#!/usr/bin/env python3
"""Compare two data exports (all-items.json format) and say whether anything the two blueprints use has changed.

Usage: diff_data.py OLD.json NEW.json [--out report.json]
Used = every entity and recipe in v2/assembly/final.txt and v2/stage2/final_s2.txt, the modules put in by script, and the items and fluids of those
recipes. Every field of a used prototype is compared (sizes, speeds, belt rates, energy use, ingredients, ...). Exit code 0 = nothing used differs, 1 = it does."""
import argparse, collections, json, os, sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'agent'))
from tesi.blueprint import load as load_blueprint
from tesi.suite import SECTIONS

BLUEPRINTS = ('v2/assembly/final.txt', 'v2/stage2/final_s2.txt')
BY_SCRIPT = ('ee-super-speed-module', 'item-bob-sodium-hydroxide-incineration')      # inserted / enabled by v2/stage2/game/import_bp.py


def prototypes(path):
    """{(type, name): prototype} over all sections."""
    with open(path, encoding='utf-8') as f: d = json.load(f)
    return {(t, n): p for s in SECTIONS for t, ps in d.get(s, {}).items() if isinstance(ps, dict) for n, p in ps.items()}


def fields(a, b, at=''):
    """[(path, old, new)] of every differing leaf; an empty list and an empty table are the same thing in Lua."""
    if a in ([], {}) and b in ([], {}): return []
    if isinstance(a, dict) and isinstance(b, dict):
        return [x for k in sorted(set(a) | set(b)) for x in fields(a.get(k), b.get(k), f'{at}.{k}' if at else k)]
    if isinstance(a, list) and isinstance(b, list) and len(a) == len(b):
        return [x for i, (p, q) in enumerate(zip(a, b)) for x in fields(p, q, f'{at}[{i}]')]
    return [] if a == b else [(at, a, b)]


def used_names(recipes):
    """(entity and recipe names, item and fluid names) of the two blueprints."""
    ents = [e for p in BLUEPRINTS for e in load_blueprint(os.path.join(ROOT, p))['blueprint']['entities']]
    names = {e['name'] for e in ents} | {e['recipe'] for e in ents if e.get('recipe')} | set(BY_SCRIPT)
    goods = set()
    for n in names:
        for key in ('ingredients', 'results'):
            v = (recipes.get(n) or {}).get(key) or []
            goods |= {x['name'] for x in (v.values() if isinstance(v, dict) else v)}
    return names, goods


def compare(old, new, names, goods):
    used, other = {}, collections.Counter()
    for key in sorted(set(old) | set(new)):
        a, b = old.get(key), new.get(key)
        diff = [('(whole prototype)', 'present' if a else 'missing', 'present' if b else 'missing')] if a is None or b is None else fields(a, b)
        if not diff: continue
        if key[1] in names or (key[1] in goods and key[0] != 'recipe'): used['/'.join(key)] = [dict(field=f, old=x, new=y) for f, x, y in diff]
        else: other[key[0]] += 1
    return used, dict(other)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('old'); ap.add_argument('new'); ap.add_argument('--out'); a = ap.parse_args(argv)
    old, new = prototypes(a.old), prototypes(a.new)
    names, goods = used_names({n: p for (t, n), p in list(old.items()) + list(new.items()) if t == 'recipe'})
    used, other = compare(old, new, names, goods)
    print(f'{len(old)} prototypes before, {len(new)} after; {len(names)} entities and recipes and {len(goods)} items and fluids are used by the blueprints')
    for key, diff in used.items():
        print('USED', key)
        for d in diff: print('    ', d['field'], ':', json.dumps(d['old'])[:120], '->', json.dumps(d['new'])[:120])
    print(f'{len(used)} used prototypes differ; other differences by type: {other}')
    if a.out:
        with open(a.out, 'w', encoding='utf-8', newline='\n') as f: json.dump(dict(used=used, other=other, prototypes=[len(old), len(new)]), f, indent=1)
    return 1 if used else 0


if __name__ == '__main__':
    sys.exit(main())
