"""The driver of the repeated game runs (v2/tools/run_series.py): order of the steps and care for the live world."""
import importlib.util, sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location('run_series', REPO / 'v2' / 'tools' / 'run_series.py')
S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)


@pytest.mark.parametrize('kind, start', [('factory', 'smoke.py'), ('stage2', 'bootstrap.py')])
def test_the_delay_stands_between_import_and_start(kind, start):
    names = [s[0] for s in S.steps(kind, 13)]
    assert names.index('import_bp.py') < names.index('fidelity.py') < names.index('delay.py') == names.index(start) - 1 and names[-1] == 'run.py'
    assert ['delay.py', '13'] in S.steps(kind, 13) and 'delay.py' not in [s[0] for s in S.steps(kind)]
    assert all((REPO / S.KINDS[kind]['folder'] / n).exists() for n in names)
    assert S.steps(kind, windows=60)[-1] == ['run.py', '60'] and S.steps(kind)[-1] == ['run.py']


@pytest.fixture
def saves(tmp_path, monkeypatch):
    monkeypatch.setattr(S, 'SAVES', tmp_path); monkeypatch.setattr(S, 'running', lambda env: False)
    (tmp_path / f'{S.WORLD}.zip').write_bytes(b'changed'); (tmp_path / 'live.zip').write_bytes(b'live')
    return tmp_path


def call(monkeypatch, *args):
    monkeypatch.setattr(sys, 'argv', ['run_series.py', *map(str, args)]); S.main()


def test_restore_puts_the_live_world_back(saves, monkeypatch, capsys):
    call(monkeypatch, 'factory', saves / 'out', '--live-copy', 'live', '--restore-live')
    assert (saves / f'{S.WORLD}.zip').read_bytes() == b'live' and S.sha256(saves / 'live.zip') in capsys.readouterr().out and not (saves / 'out').exists()


@pytest.mark.parametrize('problem', ['no copy', 'server', 'folder used'])
def test_nothing_is_overwritten_when_something_is_wrong(saves, monkeypatch, problem):
    if problem == 'no copy': (saves / 'live.zip').unlink()
    if problem == 'server': monkeypatch.setattr(S, 'running', lambda env: True)
    if problem == 'folder used': (saves / 'out').mkdir(); (saves / 'out' / 'run.json').write_text('{}')
    with pytest.raises(SystemExit):
        call(monkeypatch, 'factory', saves / 'out', '--live-copy', 'live')
    assert (saves / f'{S.WORLD}.zip').read_bytes() == b'changed'
