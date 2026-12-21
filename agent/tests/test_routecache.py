"""Fluid-route cache of the v2 assemblers (issue #6): no pickle, directory made up front, key follows its inputs, atomic files."""
import os, sys
from pathlib import Path
from types import SimpleNamespace as NS

import pytest

np = pytest.importorskip('numpy')
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'v2' / 'assembly'))
import routecache as RC  # noqa: E402


def grid():
    return NS(W=4, H=3, blk=np.zeros(12, np.uint8), owner=np.full(12, -1, np.int32), fa={(1, 1)},
              pax={'H': set(), 'V': set()}, ptg_line={'H': set(), 'V': set()})


def block(ox=0):
    return NS(ox=ox, oy=0, port=lambda k: dict(x=1, y=2), access=lambda p: ((ox + 1, 3), 8))


NETS = [dict(id=7, kind='fluid', src=('wall', ['water']), dst=('block', 'a', 'i0'), items=['water'])]
ROUTES = {9: [('source', (0, 0), 1)], 7: [('pipe', (1, 0), 1), ('entrance', (2, 0), 1), ('exit', (3, 0), 1)]}


def test_directory_is_made_up_front(tmp_path, monkeypatch):
    monkeypatch.setenv('FLUID_CACHE', str(tmp_path / 'a' / 'b'))
    assert RC.cache_dir() == str(tmp_path / 'a' / 'b') and (tmp_path / 'a' / 'b').is_dir()
    (tmp_path / 'file').write_text('x')
    monkeypatch.setenv('FLUID_CACHE', str(tmp_path / 'file'))
    with pytest.raises(SystemExit):
        RC.cache_dir()
    monkeypatch.delenv('FLUID_CACHE')
    assert RC.cache_dir() is None


def test_round_trip_keeps_order_and_types(tmp_path):
    g = grid(); g.blk[3] = 1; g.owner[4] = 7; g.pax['H'].add((2, 0)); g.ptg_line['V'].add((3, 1))
    path = tmp_path / 'c.npz'
    RC.save(path, g, ROUTES, [3])
    h = grid()
    routes, failed = RC.load(path, h, print)
    assert list(routes.items()) == list(ROUTES.items()) and failed == [3]
    assert (h.blk == g.blk).all() and (h.owner == g.owner).all() and h.pax == g.pax and h.ptg_line == g.ptg_line
    assert [p.name for p in tmp_path.iterdir()] == ['c.npz']          # no temporary file left


def test_key_follows_everything_the_router_reads():
    def key(g=None, blocks=None, params=(4.0, 1.0), funcs=(grid,), nets=NETS):
        return RC.key(g or grid(), nets, blocks or {'a': block()}, params, funcs)
    base = key()
    assert key() == base
    changed = [key(params=(4.0, 2.0)), key(funcs=(block,)), key(blocks={'a': block(1)})]
    for attr, edit in (('fa', lambda g: g.fa.add((2, 2))), ('pax', lambda g: g.pax['V'].add((0, 0))),
                       ('ptg_line', lambda g: g.ptg_line['H'].add((0, 0))), ('blk', lambda g: g.blk.__setitem__(0, 1))):
        g = grid(); edit(g); changed.append(key(g))
    assert base not in changed and len(set(changed)) == len(changed)


def test_unusable_files_are_ignored_and_pickle_is_never_run(tmp_path):
    marker = tmp_path / 'ran'

    class Evil:
        def __reduce__(self): return (os.mkdir, (str(marker),))

    np.savez(tmp_path / 'evil.npz', owner=np.array([Evil()], dtype=object), blk=np.zeros(12), meta=np.array('{}'))
    (tmp_path / 'cut.npz').write_bytes(b'PK\x03\x04')
    said = []
    for name in ('evil.npz', 'cut.npz', 'missing.npz'):
        g = grid()
        assert RC.load(tmp_path / name, g, said.append) is None and (g.owner == -1).all()
    assert not marker.exists() and len(said) == 2
