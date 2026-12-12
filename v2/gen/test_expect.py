#!/usr/bin/env python3
"""Expected numbers for the slice game tests: per harness and recipe, machines, crafts/s at full speed and the need share (gate).
Need share = line sheet crafts/s of the recipe x (machines of the recipe in this harness / machines of the recipe in all harnesses), so a recipe
built in two slices (copper cable in 1a and 1b) is split by machine count. Writes ../plan/slices-game-test-expect.json and prints a table.
Usage (from v2/gen): test_expect.py --merged ../merged.json"""
import argparse, collections, json, pathlib
ap = argparse.ArgumentParser(); ap.add_argument('--merged', required=True); a = ap.parse_args()
H = pathlib.Path(__file__).resolve().parent
import sys; sys.path.insert(0, str(H.parents[1] / 'agent'))
from tesi.connect import load_protos
protos, recipes = load_protos(a.merged)
LS = {r['recipe']: r for r in json.load(open(H.parent / 'data/linesheet-v2.json'))['recipes']}
HARN = [('1a', 'cable_slice_slice_harness'), ('1b', 'cable_slice_1b_harness'), ('2', 'solder_slice_harness'), ('3', 'wafer_slice_harness'),
        ('4', 'slice4_harness'), ('5', 'slice5_harness'), ('6', 'slice6_harness'), ('7', 'slice7_harness'), ('8', 'slice8_harness')]
cnt = {}
for s, f in HARN:
    bp = json.load(open(H / (f + '.json')))['blueprint']
    c = collections.Counter((e['recipe'], e['name']) for e in bp['entities'] if e.get('recipe'))
    cnt[s] = dict(file=f + '.txt', entities=len(bp['entities']), by=c,
                  sources=sum(1 for e in bp['entities'] if e['name'] in ('ee-infinity-loader', 'infinity-pipe')), sinks=sum(1 for e in bp['entities'] if e['name'] == 'void-chest'))
tot = collections.Counter()
for s in cnt:
    for (r, m), n in cnt[s]['by'].items(): tot[r] += n
out = []
for s, f in HARN:
    rows = []
    for (r, m), n in sorted(cnt[s]['by'].items()):
        cps = protos[m]['crafting_speed'] / recipes[r].get('energy_required', .5)
        res = [x for x in recipes[r]['results'] if x.get('type', 'item') == 'item' or x.get('type') == 'fluid']
        need = LS[r]['crafts_per_s'] * n / tot[r] if r in LS else None
        rows.append(dict(recipe=r, machine=m, machines=n, crafts_per_s_full=round(n * cps, 3), crafts_per_s_need=None if need is None else round(need, 3),
                         product=res[0]['name'], product_per_craft=res[0].get('amount', 1), margin=None if not need else round(n * cps / need - 1, 4)))
    out.append(dict(slice=s, harness=cnt[s]['file'], entities=cnt[s]['entities'], sources=cnt[s]['sources'], sinks=cnt[s]['sinks'], recipes=rows))
json.dump(out, open(H.parent / 'plan/slices-game-test-expect.json', 'w'), indent=1)
for h in out:
    print(f"{h['slice']:3} {h['harness']:34} {h['entities']:5} entities, {h['sources']} sources, {h['sinks']} sinks")
    for r in h['recipes']: print(f"     {r['recipe']:38} {r['machines']:4} {r['crafts_per_s_full']:9.3f} need {r['crafts_per_s_need']}  margin {r['margin']}")
