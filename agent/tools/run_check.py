#!/usr/bin/env python3
"""Run connect.check on a blueprint string/book/file.
Usage: run_check.py BOOK_OR_BP --all-items ../../all-items.json --merged merged.json [--sheet ../linesheet-v2.json] [-v]
Needs tesi/ (repo agent/ folder) on PYTHONPATH for sizes."""
import argparse, base64, collections, json, os, re, sys, zlib
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from tesi.connect import check, load_protos
ap = argparse.ArgumentParser(); ap.add_argument('src'); ap.add_argument('--all-items', required=True); ap.add_argument('--merged', required=True)
ap.add_argument('--sheet'); ap.add_argument('--tesi-path'); ap.add_argument('-v', action='store_true'); a = ap.parse_args()
if a.tesi_path: sys.path.insert(0, a.tesi_path)
from tesi.validate import load_sizes
sizes = load_sizes(a.all_items); protos, recipes = load_protos(a.merged)
rates = None
if a.sheet:
    sh = json.load(open(a.sheet)); rates = {r['recipe']: r['crafts_per_s'] / r['n'] for r in sh['recipes']}
s = open(a.src).read() if os.path.exists(a.src) else a.src
j = json.loads(zlib.decompress(base64.b64decode(re.sub(r'\s', '', s)[1:])))
bps = [b['blueprint'] for b in j['blueprint_book']['blueprints'] if 'blueprint' in b] if 'blueprint_book' in j else [j['blueprint']]
kinds = collections.Counter(); tot_e = tot_w = 0
for b in bps:
    r = check({'blueprint': b}, protos, sizes, recipes, rates)
    tot_e += len(r['errors']); tot_w += len(r['warnings'])
    for m in r['errors'] + r['warnings']: kinds[re.sub(r'[#\d(),.]+', '', m).split(' at ')[0][:60]] += 1
    print(f"{b.get('label','?')[:55]:55s} entities {len(b.get('entities',[])):5d}  errors {len(r['errors']):3d}  warnings {len(r['warnings']):3d}  one-lane {r['info'].get('one_lane_fills',0)}")
    if a.v:
        for m in (r['errors'] + r['warnings'])[:6]: print('    ', m)
print('TOTAL errors', tot_e, 'warnings', tot_w); print(kinds.most_common(12))
