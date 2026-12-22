#!/usr/bin/env python3
"""Mean and spread of the repeated final runs: v2/tools/repeats.py [--check]

Reads v2/measured/repeats/series.json (the frozen blueprints and the list of runs) and the run.json of every run, and writes the tables between the
<!-- repeats:begin/end --> markers of v2/measured/repeats/README.md and v2/measured/repeats/repeats.json. No figure is typed by hand.
The run is the unit: the 120 windows inside one run depend on each other, so they are never treated as 120 samples.
Every run in series.json is listed. A run leaves the statistics only for a technical reason ("technical_failure" in series.json), and only if its
files show one: fewer than 120 windows, stopped early, another blueprint than the frozen one, or a failed entity comparison. A low result is not one.
The game is deterministic, so a run that starts from the same state is the same run again. A run whose 120 window counts all equal those of an earlier
run is listed as its copy and counts once; counted twice it would make the spread look smaller than it is.
--check writes nothing and exits 1 if a generated file is out of date."""
import argparse, json, math, statistics, sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / 'agent'))
from tesi.provenance import blueprint_digest

HERE = REPO / 'v2' / 'measured' / 'repeats'
WINDOWS, BLOCK, RAMP = 120, 10, 0.98
SMOKE_MINUTES = 10  # smoke.py runs these before the warm-up
T975 = {1: 12.706, 2: 4.303, 3: 3.182, 4: 2.776, 5: 2.571, 6: 2.447, 7: 2.365, 8: 2.306, 9: 2.262, 10: 2.228, 11: 2.201, 12: 2.179}  # t(0.975, df)
METRICS = [('brains_s', 'Robot brains /s', 4), ('lowest_block', 'Lowest 10-window block /s', 4), ('mw', 'Mean power, MW', 1),
           ('mw_per_brain', 'MW per robot brain /s', 1), ('idle', 'Idle share of the machines', 4)]
RAMP_METRICS = [('ramp_minutes', 'Ramp-up time, game minutes from the cold start', 0), ('steady_s', 'Robot brains /s after the ramp-up', 4)]
BY_DESIGN_IDLE = ('void-', 'item-bob-sodium-hydroxide-incineration')  # overflow pumps and incinerators stand still on purpose


def ramp(warm, rates):
    """(minutes from the cold start until every later 10-window block stays at or above 0.98 /s, mean rate from there on); (None, None) if never."""
    blocks = [sum(rates[i:i + BLOCK]) / BLOCK for i in range(len(rates) - BLOCK + 1)]
    low = [i for i, b in enumerate(blocks) if b < RAMP - 1e-9]
    start = low[-1] + 1 if low else 0
    if start >= len(blocks): return None, None
    return SMOKE_MINUTES + warm + start, statistics.fmean(rates[start:])


def counts(run):
    """Robot brains per window, the fingerprint of a run."""
    return [w['brains'] if 'brains' in w else w['brains_per_s'] for w in run['windows']]


def figures(run):
    """The compared figures of one run.json, factory format or stage 2 format."""
    if 'robot_brain_per_s' in run:
        rates, warm = [w['brains_per_s'] for w in run['windows']], run['warmup']['minutes']
        out = dict(brains_s=run['robot_brain_per_s']['mean'], lowest_block=run['robot_brain_per_s']['min_10_window_block'], mw=run['power_MW']['mean'], idle=run['idle_total']['not_working'])
        gates = run['gates']
    else:
        rates, warm = [w['brains'] / 60 for w in run['windows']], len(run['warmup'])
        st = [v['statuses'] for k, v in run['recipes'].items() if not k.startswith(BY_DESIGN_IDLE)]
        out = dict(brains_s=run['mean_brains_s'], lowest_block=run['lowest_block'], mw=run['mw_mean'], idle=1 - sum(s.get('working', 0) for s in st) / sum(sum(s.values()) for s in st))
        gates = run['gate']
    out['mw_per_brain'] = out['mw'] / out['brains_s']
    out['ramp_minutes'], out['steady_s'] = ramp(warm, rates)
    out['gates_failed'] = [k for k, v in gates.items() if not v]
    return out


def technical_reasons(run, digest, fidelity=None):
    """What the files themselves say is technically wrong with a run."""
    why = []
    if len(run.get('windows', [])) < WINDOWS: why.append(f"{len(run.get('windows', []))} of {WINDOWS} windows")
    if run.get('stopped_early'): why.append(f"stopped early: {run['stopped_early']}")
    if ((run.get('provenance') or {}).get('blueprint_sha256')) != digest: why.append('another blueprint than the frozen one')
    if fidelity is not None and not fidelity: why.append('the entity comparison failed')
    return why


def summary(values):
    """n, mean, sample standard deviation, range and 95% confidence interval of the mean (t-distribution) over runs."""
    v = [x for x in values if x is not None]; n = len(v)
    if not n: return dict(n=0)
    out = dict(n=n, mean=statistics.fmean(v), min=min(v), max=max(v), sd=None, ci95=None)
    if n > 1:
        out['sd'] = statistics.stdev(v); half = T975[n - 1] * out['sd'] / math.sqrt(n)
        out['ci95'] = [out['mean'] - half, out['mean'] + half]
    return out


def one_more_run(s):
    """The range in which one further run of the same blueprint falls with 95% confidence (prediction interval)."""
    half = T975[s['n'] - 1] * s['sd'] * math.sqrt(1 + 1 / s['n']); return [s['mean'] - half, s['mean'] + half]


def evaluate(series, root=REPO):
    out = {}
    for key, s in series['blueprints'].items():
        digest = blueprint_digest(root / s['blueprint'])
        if digest != s['blueprint_sha256']: raise SystemExit(f"{key}: {s['blueprint']} is not the frozen blueprint any more, the series has to start again")
        runs, seen = [], []
        for r in s['runs']:
            run = json.loads((root / r['folder'] / 'run.json').read_text(encoding='utf-8'))
            why = technical_reasons(run, digest, r.get('fidelity_ok')); said = r.get('technical_failure')
            if said and not why: raise SystemExit(f"{r['folder']}: excluded as '{said}', but its files show a complete run of the frozen blueprint; it counts")
            if why and not said: raise SystemExit(f"{r['folder']}: {'; '.join(why)}; name the technical_failure in series.json and repeat the run")
            copy = None if said else next((f for f, c in seen if c == counts(run)), None)
            if not said and not copy: seen.append((r['folder'], counts(run)))
            runs.append(dict(folder=r['folder'], start_delay_s=r.get('start_delay_s', 0), excluded=f"{said} ({'; '.join(why)})" if said else None, copy_of=copy, **({} if said else figures(run))))
        complete = [r for r in runs if not r['excluded']]; counted = [r for r in complete if not r['copy_of']]
        out[key] = dict(label=s['label'], blueprint=s['blueprint'], blueprint_sha256=digest, runs=runs, planned=s['planned'],
                        summary={m: summary([r[m] for r in counted]) for m, _, _ in METRICS + RAMP_METRICS}, with_copies=summary([r['brains_s'] for r in complete]), ramp_reported=bool(s.get('ramp')),
                        earlier=[dict(label=e['label'], run=e['run'], brains_s=figures(json.loads((root / e['run']).read_text(encoding='utf-8')))['brains_s']) for e in s.get('earlier_builds', [])])
        if len(counted) > 1: out[key]['one_more_run'] = one_more_run(out[key]['summary']['brains_s'])
    return out


def fmt(x, digits):
    return '-' if x is None else f'{x:.{digits}f}'


def tables(series, result):
    f = series['frozen']; L = ['Written by `python v2/tools/repeats.py` from the committed run files; do not edit between the markers.', '',
         f"Frozen for the whole series: git commit `{f['git_commit']}`, Factorio {f['game_version']}, mods and settings as pinned in [`data/modpack/`](../../../data/modpack/README.md) (`{f['modpack_sha256'][:12]}`).", '']
    for key, r in result.items():
        rows = METRICS + (RAMP_METRICS if r['ramp_reported'] else []); n = r['summary']['brains_s']['n']
        L += [f"### {r['label']}", '', f"`{r['blueprint']}`, SHA-256 `{r['blueprint_sha256']}`. {n} different runs of {r['planned']} planned" + (f", {len(r['runs']) - n} more listed but not counted" if len(r['runs']) > n else '') + '.', '',
              '| Per run | ' + ' | '.join(['Extra start delay, s'] + [t for _, t, _ in rows] + ['Gates failed', 'Counted']) + ' |', '|---' * (len(rows) + 4) + '|']
        for x in r['runs']:
            link = f"[{Path(x['folder']).name}]({'../' * 3}{x['folder']}/run.md)"
            if x['excluded']: L.append(f"| {link} | {x['start_delay_s']} |" + ' - |' * (len(rows) + 1) + f" no: {x['excluded']} |")
            else: L.append(f"| {link} | {x['start_delay_s']} | " + ' | '.join(fmt(x[m], d) for m, _, d in rows) + f" | {'; '.join(x['gates_failed']) or 'none'} | {'no: same run as ' + Path(x['copy_of']).name if x['copy_of'] else 'yes'} |")
        L += ['', '| Over the runs | n | Mean | Sample SD | Minimum | Maximum | 95% confidence interval of the mean |', '|---|---|---|---|---|---|---|']
        for m, t, d in rows:
            s = r['summary'][m]; e = d + 1 if m in ('mw', 'mw_per_brain', 'ramp_minutes') else d
            L.append(f"| {t} | {s['n']} | " + ('- | - | - | - | - |' if not s['n'] else f"{fmt(s['mean'], e)} | {fmt(s['sd'], e)} | {fmt(s['min'], d)} | {fmt(s['max'], d)} | {'-' if not s['ci95'] else ' to '.join(fmt(x, e) for x in s['ci95'])} |"))
        if any(x['copy_of'] for x in r['runs']):
            s = r['with_copies']; L += ['', f"A start delay that gives the same 120 window counts as an earlier run is that run again, so it counts once. With the copies counted too, robot brains would be {fmt(s['mean'], 4)} /s with a sample SD of {fmt(s['sd'], 4)} over {s['n']} runs."]
        if r['earlier'] and r.get('one_more_run'):
            lo, hi = r['one_more_run']
            L += ['', f"One further run of this blueprint would fall between {fmt(lo, 4)} and {fmt(hi, 4)} /s with 95% confidence. Earlier builds have one run each; assuming that they spread as much as this one:", '',
                  '| Earlier build | Robot brains /s, one run | Compared with that range |', '|---|---|---|']
            for e in r['earlier']:
                where = 'below: the difference is larger than the start explains' if e['brains_s'] < lo else 'above: the difference is larger than the start explains' if e['brains_s'] > hi else 'inside: the difference may come from the start alone'
                L.append(f"| [{e['label']}]({'../' * 3}{str(Path(e['run']).with_suffix('.md').as_posix())}) | {fmt(e['brains_s'], 4)} | {where} |")
        L.append('')
    return '\n'.join(L)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0]); ap.add_argument('--check', action='store_true'); a = ap.parse_args()
    series = json.loads((HERE / 'series.json').read_text(encoding='utf-8')); result = evaluate(series)
    readme = HERE / 'README.md'; begin, end = '<!-- repeats:begin -->', '<!-- repeats:end -->'
    text = readme.read_text(encoding='utf-8'); head, rest = text.split(begin); _, tail = rest.split(end)
    new = {readme: head + begin + '\n' + tables(series, result) + '\n' + end + tail, HERE / 'repeats.json': json.dumps(result, indent=1) + '\n'}
    stale = [p for p, t in new.items() if not p.exists() or p.read_text(encoding='utf-8') != t]
    if a.check:
        if stale: sys.exit('out of date: ' + ', '.join(str(p.relative_to(REPO)) for p in stale))
        return
    for p in stale: p.write_text(new[p], encoding='utf-8', newline='\n')
    for key, r in result.items(): print(key, {m: s.get('mean') for m, s in r['summary'].items()}, 'runs', r['summary']['brains_s']['n'])


if __name__ == '__main__':
    main()
