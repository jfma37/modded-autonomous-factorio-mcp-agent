"""The table of the repeated runs (v2/tools/repeats.py)."""
import importlib.util, json, statistics
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location('repeats', REPO / 'v2' / 'tools' / 'repeats.py')
R = importlib.util.module_from_spec(spec); spec.loader.exec_module(R)


def test_summary_uses_the_sample_deviation_and_the_t_distribution():
    s = R.summary([1.0, 0.99, 0.98])
    assert (s['n'], s['min'], s['max']) == (3, 0.98, 1.0) and s['mean'] == pytest.approx(0.99) and s['sd'] == pytest.approx(0.01)
    assert s['ci95'] == pytest.approx([0.99 - 4.303 * 0.01 / 3 ** 0.5, 0.99 + 4.303 * 0.01 / 3 ** 0.5])
    five = [0.99, 1.0, 1.01, 0.98, 1.0]
    assert R.summary(five)['ci95'][1] - statistics.fmean(five) == pytest.approx(2.776 * statistics.stdev(five) / 5 ** 0.5)
    assert R.summary([1.0])['sd'] is None and R.summary([])['n'] == 0


def test_ramp_ends_when_every_later_block_holds():
    rates = [0.90] * 20 + [1.0] * 100
    minutes, steady = R.ramp(5, rates)
    assert minutes == 10 + 5 + 18 and steady == pytest.approx(statistics.fmean(rates[18:]))      # block 18 holds two low windows: 0.98
    assert R.ramp(5, [1.0] * 120) == (15, 1.0) and R.ramp(5, [1.0] * 110 + [0.9] * 10) == (None, None)


def factory(mean, windows=120, digest='d', stopped=None):
    return dict(provenance=dict(blueprint_sha256=digest), stopped_early=stopped, gates={'mean': mean >= 0.995}, warmup=dict(minutes=3),
                windows=[dict(brains_per_s=mean)] * windows, robot_brain_per_s=dict(mean=mean, min_10_window_block=mean), power_MW=dict(mean=520.0), idle_total=dict(not_working=0.05))


@pytest.fixture
def series(tmp_path):
    (tmp_path / 'final.txt').write_text('0abc'); digest = R.blueprint_digest(tmp_path / 'final.txt')
    def build(*runs):
        out = []
        for i, (run, extra) in enumerate(runs, 1):
            d = tmp_path / f'run{i}'; d.mkdir(); run['provenance']['blueprint_sha256'] = digest if run['provenance']['blueprint_sha256'] == 'd' else 'other'
            (d / 'run.json').write_text(json.dumps(run)); out.append(dict(folder=f'run{i}', **extra))
        return dict(frozen=dict(git_commit='abc', game_version='2.1.25', modpack_sha256='0' * 64),
                    blueprints=dict(factory=dict(label='Factory', blueprint='final.txt', blueprint_sha256=digest, planned=5, runs=out))), tmp_path
    return build


def test_a_low_run_counts_and_cannot_be_excluded(series):
    s, root = series((factory(1.0), {}), (factory(0.90), {}))
    r = R.evaluate(s, root)['factory']
    assert r['summary']['brains_s']['n'] == 2 and r['summary']['brains_s']['min'] == 0.90 and r['runs'][1]['gates_failed'] == ['mean']
    s['blueprints']['factory']['runs'][1]['technical_failure'] = 'looks wrong'
    with pytest.raises(SystemExit, match='it counts'):
        R.evaluate(s, root)


@pytest.mark.parametrize('bad', [factory(1.0, windows=50, stopped='interrupted'), factory(1.0, digest='x')])
def test_a_technical_failure_is_listed_but_not_counted(series, bad):
    s, root = series((factory(1.0), {}), (bad, {}))
    with pytest.raises(SystemExit, match='technical_failure'):
        R.evaluate(s, root)
    s['blueprints']['factory']['runs'][1]['technical_failure'] = 'server stalled'
    r = R.evaluate(s, root)['factory']
    assert r['summary']['brains_s']['n'] == 1 and 'server stalled' in r['runs'][1]['excluded']
    assert 'no: server stalled' in R.tables(s, dict(factory=r))


def test_a_copy_of_a_run_is_listed_but_counts_once(series):
    s, root = series((factory(1.0), {}), (factory(0.99), dict(start_delay_s=13)), (factory(0.99), dict(start_delay_s=23)))
    r = R.evaluate(s, root)['factory']; text = R.tables(s, dict(factory=r))
    assert r['summary']['brains_s']['n'] == 2 and r['runs'][2]['copy_of'] == 'run2' and r['with_copies']['n'] == 3
    assert r['summary']['brains_s']['sd'] > r['with_copies']['sd'] and 'no: same run as run2' in text and 'over 3 runs' in text


def test_earlier_builds_are_compared_with_the_range_of_one_further_run(series):
    s, root = series((factory(1.0), {}), (factory(0.99), {}), (factory(0.98), {}))
    s['blueprints']['factory']['earlier_builds'] = [dict(label='far', run='run4/run.json'), dict(label='near', run='run2/run.json')]
    (root / 'run4').mkdir(); (root / 'run4/run.json').write_text(json.dumps(factory(0.9)))
    r = R.evaluate(s, root)['factory']; text = R.tables(s, dict(factory=r))
    assert r['one_more_run'] == pytest.approx([0.99 - 4.303 * 0.01 * (4 / 3) ** 0.5, 0.99 + 4.303 * 0.01 * (4 / 3) ** 0.5], abs=1e-4)
    assert '[far]' in text and '0.9000 | below' in text and '0.9900 | inside' in text


def test_a_changed_blueprint_stops_the_series(series):
    s, root = series((factory(1.0), {})); (root / 'final.txt').write_text('0abd')
    with pytest.raises(SystemExit, match='start again'):
        R.evaluate(s, root)


def test_both_real_run_formats_are_read():
    f = R.figures(json.loads((REPO / 'v2/measured/balancers/run2/run.json').read_text()))
    s = R.figures(json.loads((REPO / 'v2/measured/stage2/rebuild/run.json').read_text()))
    assert f['brains_s'] == 0.9961 and f['mw_per_brain'] == pytest.approx(523.1 / 0.9961) and f['idle'] == 0.0607
    assert s['brains_s'] == pytest.approx(0.99569, abs=1e-5) and 0 < s['idle'] < 0.2 and s['ramp_minutes'] > 15 and s['steady_s'] > s['brains_s']


@pytest.mark.skipif(not (REPO / 'v2/measured/repeats/series.json').exists(), reason='no repeated runs yet')
def test_the_committed_table_is_up_to_date(monkeypatch):
    monkeypatch.setattr('sys.argv', ['repeats.py', '--check']); R.main()
