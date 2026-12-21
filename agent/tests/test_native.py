"""The compiled helpers: the splitter simulation against its Python twin, bad input to both libraries, and the router's paths."""
import ctypes, random, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "v2"), str(ROOT / "v2" / "handover"), str(ROOT / "v2" / "assembly")]
np = pytest.importorskip("numpy")
import splitsim  # noqa: E402
import assemble  # noqa: E402
import native  # noqa: E402

try:
    for name in native.LIBS:
        native.compiler(*native.LIBS[name][1:])
except SystemExit as why:
    pytest.skip(str(why), allow_module_level=True)


def random_module(rng, width, rows):
    """South-facing belts and splitters in a width x rows box."""
    ents = []
    for r in range(rows):
        c = 0
        while c < width:
            edge = r in (0, rows - 1)
            if not edge and c + 1 < width and rng.random() < 0.4:
                ents.append(dict(name="x-splitter", position=dict(x=c + 1.0, y=r + .5))); c += 2
                continue
            if edge or rng.random() < 0.85:
                ents.append(dict(name="x-transport-belt", position=dict(x=c + .5, y=r + .5)))
            c += 1
    return ents


@pytest.mark.parametrize("seed", range(20))
def test_c_simulation_matches_python(seed):
    rng = random.Random(seed)
    width, rows = rng.randint(2, 6), rng.randint(3, 8)
    ents = random_module(rng, width, rows)
    ins = {c: rng.uniform(5, 90) for c in rng.sample(range(width), rng.randint(1, width))}
    outs = {c: rng.uniform(5, 90) for c in rng.sample(range(width), rng.randint(1, width))}
    T = rng.choice((4.0, 12.0))                                     # 4 s is shorter than the window
    a, b = splitsim.simulate_py(ents, ins, outs, T=T, measure=6.0), splitsim.simulate(ents, ins, outs, T=T, measure=6.0)
    assert b == pytest.approx(a, abs=1e-6)


def test_short_run_is_averaged_over_its_own_length():
    ents = [dict(name="x-transport-belt", position=dict(x=.5, y=y + .5)) for y in range(2)]
    for sim in (splitsim.simulate, splitsim.simulate_py):
        assert sim(ents, {0: 30}, {0: 30}, T=10, measure=60)[0] == pytest.approx(30, rel=0.02)


def test_c_simulation_refuses_bad_graphs():
    lib = splitsim._lib()
    I = lambda *v: (ctypes.c_int * len(v))(*v)
    D = lambda *v: (ctypes.c_double * len(v))(*v)

    def run(row=(0, 1), ntg=(1, 0), tg=(1, -1, -1, -1), in_node=0, out_node=1, T=1.0, dt=1 / 60):
        return lib.sim(2, I(*row), I(*ntg), I(*tg), I(0, 0), 0, 1, 1, I(in_node), D(10), 1, I(out_node), D(10),
                       T, 1.0, dt, 8.0, 75.0, D(0, 0), D(0))

    assert run() == 0
    for bad in (dict(row=(0, 5)), dict(row=(1, 0)), dict(ntg=(3, 0)), dict(ntg=(-1, 0)), dict(tg=(9, -1, -1, -1)),
                dict(tg=(0, -1, -1, -1)), dict(in_node=2), dict(out_node=-1), dict(T=0.0), dict(dt=0.0)):
        assert run(**bad) == -1, bad


W = H = 24


def route(blk, start, goal, reach=5, gdir=1):
    n = W * H
    zero_i, zero_f = np.zeros(n, np.int32), np.zeros(n, np.float32)
    owner = np.full(n, -1, np.int32)
    starts = np.array(start, np.int32)
    out = np.zeros(4 * 4000, np.int32)
    k = assemble.lib().route(W, H, blk, owner, zero_i, zero_i, zero_i, zero_f, zero_f, zero_f, 0, 1.0, 0.15, 3.0, 1.0, 0.72, 1.0,
                             1, starts, np.zeros(1, np.float32), goal[0], goal[1], gdir, 0, 0, W - 1, H - 1, reach, out, out.size, 200000)
    return k, [tuple(int(v) for v in out[4 * i:4 * i + 4]) for i in range(max(k, 0))]


def wall(width):
    blk = np.zeros(W * H, np.uint8)
    blk.reshape(H, W)[:, 8:8 + width] = 1
    return blk


def test_router_spans_stop_at_reach():
    k, path = route(wall(4), [2, 5, 1], (20, 5))        # entrance at x=7, exit at x=12: 5 apart, 4 tiles between
    assert k > 0
    spans = [abs(path[i + 1][0] - p[0]) for i, p in enumerate(path) if p[3] == 1]
    assert spans == [5]
    assert route(wall(5), [2, 5, 1], (20, 5))[0] == -1


def check_path(blk, path):
    tiles = [(x, y) for x, y, _, _ in path]
    assert len(tiles) == len(set(tiles))
    assert all(not blk[y * W + x] & 1 for x, y in tiles)
    spans = []
    for i, (x, y, d, kind) in enumerate(path):
        if kind != 1:
            continue
        x2, y2, d2, kind2 = path[i + 1]
        assert kind2 == 2 and d2 == d and abs(x2 - x) + abs(y2 - y) <= 5
        spans.append((d % 2, {(i_, j_) for i_ in range(min(x, x2), max(x, x2) + 1) for j_ in range(min(y, y2), max(y, y2) + 1)}))
    for i, (axis, cells) in enumerate(spans):
        assert not any(axis == other and cells & more for other, more in spans[i + 1:])


def test_router_paths_are_valid_and_threads_agree():
    cases = []
    for seed in range(150):
        rng = random.Random(seed)
        blk = (np.random.default_rng(seed).random(W * H) < rng.uniform(0.1, 0.35)).astype(np.uint8)
        sx, sy, gx, gy = (rng.randrange(W) for _ in range(4))
        blk[sy * W + sx] = blk[gy * W + gx] = 0
        cases.append((blk, [sx, sy, rng.randrange(4)], (gx, gy), 5, rng.randrange(4)))
    serial = [route(*c) for c in cases]
    for (blk, *_), (k, path) in zip(cases, serial):
        if k > 0:
            check_path(blk, path)
    assert sum(k > 0 for k, _ in serial) > 50
    with ThreadPoolExecutor(8) as pool:
        assert list(pool.map(lambda c: route(*c), cases)) == serial


def test_router_refuses_bad_directions():
    blk = np.zeros(W * H, np.uint8)
    assert route(blk, [2, 5, 4], (20, 5))[0] == -3
    assert route(blk, [2, 5, 1], (20, 5), gdir=-1)[0] == -3


def test_iters_must_be_positive():
    with pytest.raises(ValueError):
        assemble.route_belts(assemble.Grid(4, 4), [], {}, None, print, iters=0)
