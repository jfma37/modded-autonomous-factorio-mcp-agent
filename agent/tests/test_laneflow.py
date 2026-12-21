"""Lane loads: each lane on its own, splitters divide the flow, full belts back up to the inserters."""
import pytest

from tesi.connect import check

P = {'belt': dict(_type='transport-belt'), 'ug': dict(_type='underground-belt', max_distance=5), 'spl': dict(_type='splitter'),
     'ins': dict(_type='inserter', rotation_speed=0.1, pickup_position=[0, -1], insert_position=[0, 1.2]), 'mach': dict(_type='assembling-machine', crafting_speed=4)}
S = {'belt': (1, 1), 'ug': (1, 1), 'spl': (2, 1), 'ins': (1, 1), 'mach': (1, 1)}
REC = {'r': dict(ingredients=[], results=[dict(type='item', name='b', amount=1)])}
SOUTH = 8


def belt(x, y, d=SOUTH): return dict(name='belt', x=x + .5, y=y + .5, direction=d)
def line(x, y0, y1): return [belt(x, y) for y in range(y0, y1 + 1)]
def splitter(x, y, **k): return dict(name='spl', x=x + 1, y=y + .5, direction=SOUTH, **k)       # covers tiles x and x + 1


def feed(x, y, rate, lane='R'):
    """A machine and an inserter that put `rate`/s on one lane of the south-running belt at tile (x, y); lane R is its west side."""
    west = lane == 'R'; s = -1 if west else 1
    return [dict(name='mach', x=x + .5 + 2 * s, y=y + .5, recipe='r', rate=rate),
            dict(name='ins', x=x + .5 + s, y=y + .5, direction=12 if west else 4, pickup_position=[s, 0], drop_position=[-s * .8, 0])]


def lanes(*es):
    out, rates = [], {}
    for i, e in enumerate(es, 1):
        e = dict(e, entity_number=i); e['position'] = dict(x=e.pop('x'), y=e.pop('y'))
        if 'rate' in e: rates[i] = e.pop('rate')
        out.append(e)
    r = check({'blueprint': {'entities': out}}, P, S, REC, machine_rates=rates)
    assert r['errors'] == []
    return [w for w in r['warnings'] if 'from inserters' in w or 'settle' in w], r['info']


def test_one_truly_overloaded_lane():
    w, info = lanes(*line(0, 0, 5), *feed(0, 0, 25), *feed(0, 2, 25))
    assert len(w) == 1 and 'lane R gets 50.0/s' in w[0] and 'overloaded' in w[0] and info['lanes_overloaded'] == 1


def test_the_same_items_on_two_lanes_are_fine():
    assert lanes(*line(0, 0, 5), *feed(0, 0, 25), *feed(0, 2, 25, 'L'))[0] == []


def test_over_80_percent_is_not_called_overloaded():
    w, info = lanes(*line(0, 0, 5), *feed(0, 0, 16), *feed(0, 2, 16))
    assert len(w) == 1 and 'over 80%' in w[0] and info['lanes_overloaded'] == 0


def test_balanced_splitter_group_does_not_warn():
    # two belts of 25/s on one lane, joined by a splitter into two belts: the old check added them up to 50/s on one lane
    assert lanes(*line(0, 0, 2), *line(1, 0, 2), *feed(0, 0, 25), *feed(1, 1, 25, 'L'), splitter(0, 3), *line(0, 4, 6), *line(1, 4, 6))[0] == []
    es = [*line(0, 0, 2), *line(5, 0, 2), *feed(0, 0, 25), *feed(5, 0, 25), belt(0, 3, 4), *[belt(x, 3, 4) for x in range(1, 3)], belt(3, 3), belt(5, 3, 12), belt(4, 3)]
    assert lanes(*es, splitter(3, 4), *line(3, 5, 7), *line(4, 5, 7))[0] == []


def test_splitter_into_one_belt_adds_up():
    es = [*line(0, 0, 3), *line(6, 0, 3), *feed(0, 0, 25), *feed(6, 0, 25), belt(0, 4, 4), *[belt(x, 4, 4) for x in range(1, 3)], belt(3, 4),
          belt(6, 4, 12), belt(5, 4, 12), belt(4, 4), splitter(3, 5)]
    w, info = lanes(*es, *line(3, 6, 8))
    assert info['lanes_overloaded'] >= 1 and all('lane R' in x and 'can take' in x for x in w)       # 50/s into one lane, seen back at the inserters
    assert lanes(*es, *line(3, 6, 8), *line(4, 6, 8))[0] == []


@pytest.mark.parametrize('side', ['left', 'right'])
def test_a_reserved_side_gets_nothing(side):
    # facing south, left = east (tile 1); the filter keeps that side for an item that never comes, so everything needs the other one
    f = dict(output_priority=side, filter=dict(name='x'))
    both = [*line(0, 0, 2), *feed(0, 0, 25), splitter(0, 3, **f)]
    assert lanes(*both, *line(0, 4, 6), *line(1, 4, 6))[0] == []
    only = line(1, 4, 6) if side == 'left' else line(0, 4, 6)                                       # belt only at the reserved side
    w, info = lanes(*both, *only)
    assert info['lanes_overloaded'] == 1 and 'can take 0.0/s' in w[0]


def test_a_full_output_pushes_the_rest_to_the_other_side():
    # 50/s on lane R reach the splitter; its output 0 shares that lane with a sideload of 18/s, so 5.5 of its 25 go to output 1 instead
    es = [*line(0, 0, 2), *feed(0, 0, 25), *line(1, -6, 2), *feed(1, -5, 25), splitter(0, 3), *line(0, 4, 8), *line(1, 4, 8),
          *line(-3, 1, 4), *feed(-3, 1, 18), belt(-3, 5, 4), belt(-2, 5, 4), belt(-1, 5, 4)]
    w, info = lanes(*es)
    assert w == [] and info['lanes_overloaded'] == 0


def test_sideload_puts_both_lanes_on_one():
    side = [belt(-2, 3, 4), belt(-1, 3, 4)]
    top = dict(name='mach', x=-1.5, y=1.5, recipe='r', rate=20); bot = dict(name='mach', x=-1.5, y=5.5, recipe='r', rate=20)
    i1 = dict(name='ins', x=-1.5, y=2.5, pickup_position=[0, -1], drop_position=[0, .8]); i2 = dict(name='ins', x=-1.5, y=4.5, pickup_position=[0, 1], drop_position=[0, -.8])
    w, info = lanes(*line(0, 0, 6), *side, top, bot, i1, i2)
    assert info['lanes_overloaded'] == 2                                                             # 20 + 20 on the near lane of the main belt
    w, info = lanes(*line(0, 3, 6), *side, top, bot, i1, i2)                                         # a curve keeps the two lanes apart
    assert w == []


def test_a_loop_settles():
    es = [*line(0, 0, 2), *feed(0, 0, 10), splitter(0, 3), *line(0, 4, 8), belt(1, 4, 4), belt(2, 4, 0), belt(2, 3, 0), belt(2, 2, 12), belt(1, 2)]
    assert lanes(*es)[0] == []
