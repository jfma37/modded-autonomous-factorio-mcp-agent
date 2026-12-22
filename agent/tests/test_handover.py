"""Distributor planning (v2/handover/distlib.py): the mixed grouping that is switched on per item in v2/data/design.json."""
import json, sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / 'v2' / 'handover'))
pytest.importorskip('numpy')
import distlib as DL

DESIGN = json.loads((REPO / 'v2/data/design.json').read_text())
HANDOVER = json.loads((REPO / 'v2/handover/handover.json').read_text())
INS, OUTS = [60.0] * 4, [50.0, 50.0, 50.0, 26.0, 26.0, 26.0]            # 240 made, 228 used: 5.3% spare in all


def groups(plan):
    """Per group: supply, need, sorted needs."""
    return [(sum(INS[i] for i in gi), sum(OUTS[j] for j in go), sorted(OUTS[j] for j in go)) for gi, go, _ in plan]


def test_mixed_plan_serves_everyone_once_with_the_spare_supply():
    plan = DL.plan_mixed(INS, OUTS, 1.0, 0.05)
    assert sorted(i for gi, _, _ in plan for i in gi) == list(range(4))
    assert sorted(j for _, go, _ in plan for j in go) == list(range(6))
    assert all(sup >= 1.05 * dem for sup, dem, _ in groups(plan))
    assert all(DL.balancer_passes(d, [INS[i] for i in gi], [OUTS[j] for j in go], 1.05) for gi, go, d in plan)


def test_sorted_plan_leaves_thin_groups():
    """The reason for the search: joined in sorted order, the basic electronic components leave a group with under 2% spare."""
    e = HANDOVER['intermediate']['bob-basic-electronic-components']; scale = 1.05
    ins, outs = [e['made'] / len(e['producers'])] * len(e['producers']), sorted((c['rate'] for c in e['consumers']), reverse=True)
    spare = [sum(ins[i:i2]) / (sum(outs[j:j2]) / scale) - 1 for i, i2, j, j2, _ in DL.plan_groups(ins, outs, scale, hom=1e9)]
    assert min(spare) < 0.02
    assert HANDOVER['distributors'][e['item']]['group_margin'] >= DESIGN['mixed_groups'][e['item']]


def test_no_plan_when_the_supply_is_too_small():
    assert DL.plan_mixed(INS, OUTS, 1.0, 0.06) is None
    with pytest.raises(SystemExit, match='mixed_groups'):
        DL.C.setdefault('scale', 1.0)
        DL.distributor('some-item', INS, OUTS, 'label', min_spare=0.06)


def test_lanes_stay_even():
    """Two packers that empty the same lane may not share one producer belt pair when that lane cannot carry both."""
    ins, outs, lanes = [60.0] * 2, [28.0] * 4, [0, 0, 1, 1]
    for gi, go, _ in DL.plan_mixed(ins, outs, 1.0, 0.05, lanes):
        for lane in (0, 1):
            assert sum(outs[j] for j in go if lanes[j] == lane) <= sum(ins[i] for i in gi) / 2


def test_built_distributors_match_design():
    """Items in design.json are built with mixed groups and their spare supply; every other distributor keeps its old plan."""
    for item, spare in DESIGN['mixed_groups'].items():
        d = HANDOVER['distributors'][item]
        assert d['order'] == 'mixed groups' and d['min_spare'] == spare and d['group_margin'] >= spare
        assert d.get('lane_sim', d['sim'])['min_ratio'] >= 0.99 and not d['errors']      # no lane simulation when nothing takes a single lane
    assert {i for i, d in HANDOVER['distributors'].items() if d.get('order') == 'mixed groups'} == set(DESIGN['mixed_groups'])
