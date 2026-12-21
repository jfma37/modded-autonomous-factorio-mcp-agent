#!/usr/bin/env python3
"""Run the complete offline validation (tesi/suite.py: layout, connectivity, pole wires, power) on a blueprint string, book or file.
Usage: run_check.py BOOK_OR_BP --all-items ../../data/all-items.json [--merged merged.json] [--sheet linesheet-v2.json] [--strict] [-v]
--sheet enables the inserter rate and lane load checks. --strict is for a whole factory (nothing powered or fed from outside).
Exit code: 0 = no errors, 1 = errors (or no blueprint found)."""
import argparse, collections, json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('src'); ap.add_argument('--all-items', required=True); ap.add_argument('--merged'); ap.add_argument('--sheet')
    ap.add_argument('--strict', action='store_true'); ap.add_argument('--tesi-path'); ap.add_argument('-v', action='store_true'); a = ap.parse_args(argv)
    if a.tesi_path: sys.path.insert(0, a.tesi_path)
    from tesi.blueprint import decode
    from tesi.suite import CHECKS, blueprints, load_context, run_suite
    ctx = load_context(a.all_items, a.merged)
    rates = None
    if a.sheet:
        with open(a.sheet, encoding='utf-8') as f: sh = json.load(f)
        rates = {r['recipe']: r['crafts_per_s'] / r['n'] for r in sh['recipes']}
    s = a.src
    if os.path.exists(s):
        with open(s, encoding='utf-8') as f: s = f.read()
    bps = blueprints(decode(re.sub(r'\s', '', s)))
    kinds = collections.Counter(); totals = collections.Counter(); warns = 0; skipped = []
    for b in bps:
        r = run_suite({'blueprint': b}, ctx, rates, strict=a.strict)
        flat = [(k, m) for k in CHECKS for m in r['errors'][k]]
        totals.update({k: len(r['errors'][k]) for k in CHECKS}); warns += len(r['warnings'])
        skipped += [x for x in r['skipped'] if x not in skipped]
        for m in [m for _, m in flat] + r['warnings']: kinds[re.sub(r'[#\d(),.]+', '', m).split(' at ')[0][:60]] += 1
        per = ' '.join(f"{k} {len(r['errors'][k])}" for k in CHECKS)
        print(f"{b.get('label','?')[:55]:55s} entities {len(b.get('entities',[])):6d}  errors {r['error_count']:3d} ({per})  warnings {len(r['warnings']):3d}  one-lane {r['info'].get('one_lane_fills',0)}")
        if a.v:
            for k, m in flat[:6]: print(f'     {k}: {m}')
            for m in r['warnings'][:6]: print('     warning:', m)
    total = sum(totals.values())
    print('TOTAL errors', total, '(' + ' '.join(f'{k} {totals[k]}' for k in CHECKS) + ')', 'warnings', warns)
    if kinds: print(kinds.most_common(12))
    for x in skipped: print('NOT CHECKED:', x)
    if not bps: print('FAILED: no blueprint found in the input')
    return 1 if total or not bps else 0


if __name__ == '__main__':
    sys.exit(main())
