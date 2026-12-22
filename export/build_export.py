#!/usr/bin/env python3
"""Build the export package from the committed blueprints and measurement files: export/build_export.py [--zip OUT.zip] [--check]

Writes export/MANIFEST.json (md5, size, entity counts of every deliverable), export/kpi.csv, export/KPI.md and the build size figures in the root
README.md (between <!-- size:... --> and <!-- repeats:... --> markers). Every figure is read from a file. It stops if a KPI file or a measured run belongs to another
blueprint than the committed one (SHA-256 of the blueprint string). --check writes nothing and exits 1 if a generated file is out of date.
--zip also packs the export folder, the deliverables, the measured runs and every file export/README.md links to, at their repository paths.
The blueprint files themselves stay where the generators write them (v2/assembly, v2/stage2); nothing is copied into git twice."""
import argparse, collections, csv, hashlib, io, json, os, re, sys, zipfile

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, 'agent'))
from tesi.blueprint import decode
from tesi.provenance import blueprint_digest

# which files make up a deliverable and which run measured it; the figures themselves are never typed in here
DELIVERABLES = {
    'factory': dict(base='v2/assembly/final', run='v2/measured/regroup/run2/run.json', label='regroup run 2 (current layout)', extra=[]),
    'whole_network': dict(base='v2/stage2/final_s2', run='v2/measured/stage2/ramp-fix/run.json', label='stage 2 ramp-fix run (current layout, cold start)', extra=['_setup.json']),
}
REPEATS = ('v2/measured/repeats/repeats.json', {'factory': 'factory', 'whole_network': 'stage2'})  # repeated runs of the exported builds, written by v2/tools/repeats.py
SUFFIXES = ['.txt', '_kpi.md', '_kpi.json', '.png']
REFERENCE_RUNS = dict(balancers2='v2/measured/balancers/run2/run.json', rebuild='v2/measured/stage2/rebuild/run.json', ferric='v2/measured/stage2/ferric/run.json', overflow='v2/measured/stage2/overflow/run.json', first_layout='v2/measured/stage2/run7/run.json')  # older builds, for comparison only
MACHINES = {'bob-electronics-machine-3': 'electronics machine 3', 'bob-assembling-machine-6': 'assembling machine 6', 'bob-electric-chemical-mixing-furnace-2': 'mixing furnace 2',
            'bob-chemical-plant-4': 'chemical plant 4', 'bob-electrolyser-5': 'electrolyser 5', 'bob-oil-refinery-4': 'oil refinery 4', 'bob-distillery-5': 'distillery 5',
            'bob-air-pump-4': 'air pump 4', 'bob-void-pump': 'void pump'}
REQUIRED_WINDOWS = 120  # a run with fewer measured windows (warm-up, interrupted) is not published
BELTS = ('bob-ultimate-transport-belt', 'bob-ultimate-underground-belt'); PIPES = ('pipe', 'pipe-to-ground', 'bob-copper-tungsten-pipe-to-ground')


class Stale(Exception):
    pass


def path(rel):
    return os.path.join(ROOT, rel)


def read(rel):
    with open(path(rel), encoding='utf-8') as f: return f.read()


def load(rel):
    return json.loads(read(rel))


def fingerprint(rel):
    """md5 and size; text files are compared with LF line ends so that a Windows checkout gives the same figures."""
    with open(path(rel), 'rb') as f: b = f.read()
    if not rel.endswith('.png'): b = b.replace(b'\r\n', b'\n')
    return dict(md5=hashlib.md5(b).hexdigest(), bytes=len(b))


def require(digest, found, what, fix):
    if found != digest:
        raise Stale(f'{what} belongs to another blueprint (recorded {str(found)[:12]}, committed blueprint {digest[:12]}). {fix}')


def stats(bp):
    ents = bp['entities']; c = collections.Counter(e['name'] for e in ents)
    return dict(entities=len(ents), machines={v: c.get(k, 0) for k, v in MACHINES.items() if c.get(k, 0)}, machines_total=sum(c.get(k, 0) for k in MACHINES),
                belt_tiles=sum(c.get(k, 0) for k in BELTS), splitters=c.get('bob-ultimate-splitter', 0), pipe_pieces=sum(c.get(k, 0) for k in PIPES),
                inserters=sum(v for k, v in c.items() if 'inserter' in k), poles=sum(v for k, v in c.items() if 'pole' in k or 'substation' in k),
                drills=c.get('bob-mining-drill-4', 0), pumpjacks=c.get('bob-pumpjack-3', 0), offshore_pumps=c.get('offshore-pump', 0))


def measured(run):
    """The headline figures of a run.json, factory format or stage 2 format."""
    if 'robot_brain_per_s' in run:
        return dict(mean_per_s=run['robot_brain_per_s']['mean'], lowest_10_block=run['robot_brain_per_s']['min_10_window_block'],
                    power_mw_mean=run['power_MW']['mean'], idle=f"{run['idle_total']['not_working']:.1%}")
    return dict(mean_per_s=round(run['mean_brains_s'], 4), lowest_10_block=round(run['lowest_block'], 4), power_mw_mean=round(run['mw_mean'], 1), idle='n/a')


def climb(run):
    """Mean rate over three stretches of a stage 2 run, counted in game minutes from the cold start (warm-up included)."""
    rate = [w['brains'] / 60 for w in run['warmup_windows'] + run['windows']]
    mean = lambda x: sum(x) / len(x)
    return mean(rate[:10]), mean(rate[10:40]), mean(rate[60:])


def repeated(name, digest):
    """Mean, sample SD and confidence interval of the repeated runs of this blueprint; None if the committed series is about another build."""
    source, keys = REPEATS; series = load(source).get(keys[name]) or {}
    if series.get('blueprint_sha256') != digest: return None
    s = series['summary']; b, low, mw = s['brains_s'], s['lowest_block'], s['mw']
    return dict(runs=b['n'], source=source, blueprint_sha256=digest, mean_per_s=round(b['mean'], 4), sd_per_s=round(b['sd'], 4), ci95_per_s=[round(x, 4) for x in b['ci95']], lowest_10_block_mean=round(low['mean'], 4), lowest_10_block_min=round(low['min'], 4), power_mw_mean=round(mw['mean'], 1), power_mw_sd=round(mw['sd'], 1))


def collect(name, d):
    base = d['base']; digest = blueprint_digest(path(base + '.txt')); bp = decode(read(base + '.txt'))
    kpi = load(base + '_kpi.json')
    require(digest, kpi.get('blueprint_sha256'), base + '_kpi.json', 'Rerun the KPI generator.')
    run = load(d['run']); prov = run.get('provenance') or {}
    require(digest, prov.get('blueprint_sha256'), d['run'], 'This blueprint has not been measured: run it in the game and point DELIVERABLES at that run.')
    done = len(run.get('windows') or [])
    if done < REQUIRED_WINDOWS or run.get('stopped_early'):
        raise Stale(f"{d['run']} is not a complete run ({done} of {REQUIRED_WINDOWS} windows, stopped early: {run.get('stopped_early')}). Run it again to the end.")
    st = stats(bp['blueprint'])
    st['width'], st['height'] = kpi['area']['factory'][:2] if 'area' in kpi else (kpi['W'], kpi['H'])  # factory: without its test power plant
    st['tiles'] = st['width'] * st['height']
    files = [base + s for s in SUFFIXES + d['extra']]
    m = dict(run=d['label'], **measured(run), source=d['run'], blueprint_sha256=digest, git_commit=prov.get('git_commit'), mod_manifest=prov.get('mod_manifest'))
    return dict(files={f: fingerprint(f) for f in files}, stats=st, measured=m), run


def render():
    """{repository path: new content} of every generated file."""
    manifest = {}; runs = {}
    for name, d in DELIVERABLES.items():
        manifest[name], runs[name] = collect(name, d); manifest[name]['repeated'] = repeated(name, manifest[name]['measured']['blueprint_sha256'])
    rows_in = [(n, v['stats'], v['measured']) for n, v in manifest.items()]
    cols = ['deliverable', 'measured run', 'throughput /s (mean)', 'lowest 10-window block /s', 'power MW (mean, measured)', 'width', 'height', 'tiles2', 'entities', 'production machines',
            'belt tiles', 'splitters', 'pipe pieces', 'inserters', 'poles and substations', 'drills', 'pumpjacks', 'offshore pumps']
    buf = io.StringIO(); w = csv.writer(buf, lineterminator='\n'); w.writerow(cols)
    for name, st, m in rows_in:
        w.writerow([name, m['run'], m['mean_per_s'], m['lowest_10_block'], m['power_mw_mean'], st['width'], st['height'], st['tiles'], st['entities'], st['machines_total'], st['belt_tiles'],
                    st['splitters'], st['pipe_pieces'], st['inserters'], st['poles'], st['drills'], st['pumpjacks'], st['offshore_pumps']])
    f, g = rows_in[0][1], rows_in[1][1]; mf, mg = rows_in[0][2], rows_in[1][2]
    L = ['# Export KPI table', '', 'Generated by `export/build_export.py` from the committed blueprints and measurement files (do not edit by hand). Throughput and power are measured in the game, the rest is counted from the blueprint JSON.', '',
         '| KPI | Factory (boundary-fed) | Whole network (ore, water, crude oil) |', '|---|---|---|']
    rows = [('Measured run', mf['run'], mg['run']), ('Throughput, mean (robot brains /s)', mf['mean_per_s'], mg['mean_per_s']), ('Lowest 10-window block (/s)', mf['lowest_10_block'], mg['lowest_10_block']),
            ('Power, measured mean (MW)', mf['power_mw_mean'], mg['power_mw_mean']), ('Footprint (tiles wide x high)', f"{f['width']} x {f['height']}", f"{g['width']} x {g['height']}"),
            ('Footprint (tiles squared)', f"{f['tiles']:,}", f"{g['tiles']:,}"), ('Entities', f"{f['entities']:,}", f"{g['entities']:,}"), ('Production machines', f"{f['machines_total']:,}", f"{g['machines_total']:,}"),
            ('Belt tiles (belts and undergrounds)', f"{f['belt_tiles']:,}", f"{g['belt_tiles']:,}"), ('Splitters', f"{f['splitters']:,}", f"{g['splitters']:,}"), ('Pipe pieces (pipes and pipes-to-ground)', f"{f['pipe_pieces']:,}", f"{g['pipe_pieces']:,}"),
            ('Inserters', f"{f['inserters']:,}", f"{g['inserters']:,}"), ('Poles and substations', f"{f['poles']:,}", f"{g['poles']:,}"), ('Mining drills / pumpjacks / offshore pumps', '-', f"{g['drills']} / {g['pumpjacks']} / {g['offshore_pumps']}")]
    reps = [v['repeated'] for v in manifest.values()]
    cells = lambda text: [text(r) if r else 'not repeated for this build' for r in reps]
    rows[4:4] = [('Repeated runs: different runs of this blueprint', *cells(lambda r: r['runs'])), ('Repeated runs: throughput, mean and sample SD (/s)', *cells(lambda r: f"{r['mean_per_s']:.4f}, SD {r['sd_per_s']:.4f}")),
                 ('Repeated runs: 95% confidence interval of the mean (/s)', *cells(lambda r: f"{r['ci95_per_s'][0]:.4f} to {r['ci95_per_s'][1]:.4f}")), ('Repeated runs: lowest 10-window block, mean and worst (/s)', *cells(lambda r: f"{r['lowest_10_block_mean']:.4f}, {r['lowest_10_block_min']:.4f}"))]
    L += [f'| {a_} | {b_} | {c_} |' for a_, b_, c_ in rows]
    before, ferric, over, first = (measured(load(REFERENCE_RUNS[k])) for k in ('rebuild', 'ferric', 'overflow', 'first_layout'))
    early, middle, late = climb(runs['whole_network'])
    L += ['', 'Notes:', '', f"- Factory entities and counts include the boundary sources and the 810 MW steam plant that feed it in the factory-only test; the footprint is the factory box without that plant ({f['width']} x {f['height']}).",
          f'- Whole-network throughput is the 2 h run of the current build from a cold start. The mean includes the start: {early:.2f} /s in game minutes 1 to 10, {middle:.2f} /s in minutes 11 to 40, {late:.2f} /s from minute 61.',
          f"- For comparison, on other builds: the build before it (rebuild run: older factory, 26 instead of 29 water electrolysers, silicon plates split unevenly) had a {before['mean_per_s']} /s mean (lowest 10-block {before['lowest_10_block']}); the same with 10 instead of 11 coal belts (ferric run) had a {ferric['mean_per_s']} /s mean (lowest 10-block {ferric['lowest_10_block']}); the overflow-only run had a {over['mean_per_s']} /s mean (lowest 10-block {over['lowest_10_block']}); the best whole run is still run 7 on the first layout, {first['mean_per_s']} /s (lowest 10-block {first['lowest_10_block']}, {first['power_mw_mean']:,.0f} MW).",
          '- Crude oil was topped up by script in every stage 2 run (see the main README, section 4.7).', '', 'Machines by type:', '', '| Machine | Factory | Whole network |', '|---|---|---|']
    for m in sorted(set(f['machines']) | set(g['machines'])): L.append(f"| {m} | {f['machines'].get(m, 0):,} | {g['machines'].get(m, 0):,} |")
    readme = read('README.md')
    size = {'build': f"Factory {f['width']} x {f['height']} = {f['tiles']:,} tiles, {f['machines_total']:,} machines. Whole network {g['width']} x {g['height']} = {g['tiles']:,} tiles, {g['entities']:,} entities, {g['machines_total']:,} production machines",
            'network': f"{g['width']} x {g['height']} tiles, {g['entities']:,} entities"}
    for key, text in size.items():
        readme, n = re.subn(f'(<!-- size:{key} -->).*?(<!-- /size -->)', lambda m_: m_[1] + text + m_[2], readme)
        if not n: raise Stale(f'README.md has lost its <!-- size:{key} --> marker')
    for name, r in zip(manifest, reps):
        text = f"{r['mean_per_s']:.4f} /s mean of {r['runs']} different runs, sample SD {r['sd_per_s']:.4f}, 95% confidence interval {r['ci95_per_s'][0]:.4f} to {r['ci95_per_s'][1]:.4f}; lowest 10-window block of any run {r['lowest_10_block_min']:.3f}" if r else 'not repeated for this build'
        readme, n = re.subn(f'(<!-- repeats:{name} -->).*?(<!-- /repeats -->)', lambda m_: m_[1] + text + m_[2], readme)
        if not n: raise Stale(f'README.md has lost its <!-- repeats:{name} --> marker')
    return {'export/MANIFEST.json': json.dumps(manifest, indent=1), 'export/kpi.csv': buf.getvalue(), 'export/KPI.md': '\n'.join(L) + '\n', 'README.md': readme}, manifest


def out_of_date(outputs):
    return [rel for rel, text in outputs.items() if not os.path.exists(path(rel)) or read(rel) != text]


def zip_members(manifest):
    """Repository paths that make the archive stand alone: links in export/README.md resolve inside it."""
    members = ['export/README.md', 'export/MANIFEST.json', 'export/KPI.md', 'export/kpi.csv']
    for v in manifest.values():
        run = v['measured']['source']
        members += list(v['files']) + [run, run[:-len('json')] + 'md'] + ([v['repeated']['source']] if v['repeated'] else [])
    for link in re.findall(r'\]\(([^)\s]+)\)', read('export/README.md')):
        if '://' not in link and not link.startswith('#'):
            members.append(os.path.normpath(os.path.join('export', link.split('#')[0])).replace(os.sep, '/'))
    missing = [m for m in members if not os.path.isfile(path(m))]
    if missing: raise Stale(f'export/README.md links to files that do not exist: {missing}')
    return list(dict.fromkeys(members))


def main(argv=None):
    ap = argparse.ArgumentParser(); ap.add_argument('--zip'); ap.add_argument('--check', action='store_true'); a = ap.parse_args(argv)
    try:
        outputs, manifest = render()
        members = zip_members(manifest)
    except Stale as e:
        print('STALE:', e); return 1
    if a.check:
        old = out_of_date(outputs)
        print('out of date (run export/build_export.py):' if old else 'export and README figures are up to date', *old)
        return 1 if old else 0
    for rel, text in outputs.items():
        with open(path(rel), 'w', encoding='utf-8', newline='\n') as f: f.write(text)
    if a.zip:
        with zipfile.ZipFile(a.zip, 'w', zipfile.ZIP_DEFLATED) as z:
            for m in members: z.write(path(m), m)
        print(a.zip, os.path.getsize(a.zip), 'bytes,', len(members), 'files')
    print(outputs['export/KPI.md'])
    return 0


if __name__ == '__main__':
    sys.exit(main())
