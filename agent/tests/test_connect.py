import sys, os

from tesi.connect import check, group_rates

P = {
    'belt': dict(_type='transport-belt'),
    'ug': dict(_type='underground-belt', max_distance=5),
    'ins': dict(_type='inserter', rotation_speed=0.04, pickup_position=[0, -1], insert_position=[0, 1.2]),
    'mach': dict(_type='assembling-machine', crafting_speed=4, fluid_boxes=[dict(production_type='input', pipe_connections=[dict(flow_direction='input', direction=0, position=[0.5, -0.5])])]),
    'pipe': dict(_type='pipe'),
}
S = {'belt': (1, 1), 'ug': (1, 1), 'ins': (1, 1), 'mach': (2, 2), 'pipe': (1, 1)}
REC = {'r': dict(ingredients=[dict(type='item', name='a', amount=30)], results=[dict(type='item', name='b', amount=1)]),
       'wa': dict(ingredients=[dict(type='fluid', name='water', amount=1)], results=[]),
       'oi': dict(ingredients=[dict(type='fluid', name='oil', amount=1)], results=[])}

def bp(*es):
    out = []
    for i, e in enumerate(es):
        e = dict(e); e['entity_number'] = i + 1; e['position'] = dict(x=e.pop('x'), y=e.pop('y')); out.append(e)
    return {'blueprint': {'entities': out}}
def run(*es, **kw): return check(bp(*es), P, S, REC, **kw)
def run_strict(*es, **kw): return check(bp(*es), P, S, REC, strict=True, **kw)
def belt(x, y, d=4, **k): return dict(name='belt', x=x, y=y, direction=d, **k)
def far(): return dict(name='mach', x=10, y=10)
def has(lst, txt): return any(txt in s for s in lst)

def test_good_chain():
    r = run(belt(.5, .5), belt(1.5, .5), belt(2.5, .5), dict(name='ins', x=2.5, y=1.5, direction=0), dict(name='mach', x=3, y=3, recipe='r'))
    assert r['errors'] == [] and not has(r['warnings'], 'dead end')

def test_head_on():
    assert has(run(belt(.5, .5, 4), belt(1.5, .5, 12), far())['errors'], 'head-on')

def test_inserter_hits_nothing():
    assert has(run(dict(name='ins', x=5.5, y=5.5, direction=0), far())['errors'], 'hits nothing')

def test_dead_end_without_pickup():
    assert has(run(belt(.5, .5), belt(1.5, .5), belt(2.5, .5), far())['warnings'], 'dead end')

def test_sideload():
    r = run(belt(.5, .5), belt(1.5, .5), belt(2.5, .5), belt(1.5, -.5, 8), far())
    assert has(r['warnings'], 'sideload')

def test_curve_is_not_sideload():
    r = run(belt(.5, .5, 4), belt(1.5, .5, 8), belt(1.5, 1.5, 8), far())
    assert not has(r['warnings'], 'sideload')

def test_underground_pair_and_missing_exit():
    ok = run(dict(name='ug', x=.5, y=.5, direction=4, type='input'), dict(name='ug', x=3.5, y=.5, direction=4, type='output'), far())
    assert not has(ok['errors'], 'underground')
    bad = run(dict(name='ug', x=.5, y=.5, direction=4, type='input'), far())
    assert has(bad['errors'], 'no exit')

def test_throughput_flagged():
    es = [belt(.5, .5), dict(name='ins', x=.5, y=1.5, direction=0), dict(name='mach', x=1, y=3, recipe='r')]
    assert has(run(*es, rates={'r': 1.0})['errors'], 'input inserters')
    assert not has(run(*es, rates={'r': 0.1})['errors'], 'input inserters')

def test_unfed_group():
    r = run(dict(name='mach', x=-5, y=-5), belt(.5, .5), belt(1.5, .5), dict(name='ins', x=1.5, y=1.5, direction=0), dict(name='mach', x=2, y=3, recipe='r'), far())
    assert not has(r['warnings'], 'never fed') and r['info']['input_groups_from_outside'] == 1
    r = run_strict(dict(name='mach', x=-5, y=-5), belt(.5, .5), belt(1.5, .5), dict(name='ins', x=1.5, y=1.5, direction=0), dict(name='mach', x=2, y=3, recipe='r'), far())
    assert has(r['warnings'], 'never fed')

def test_one_lane_fill_and_both_lanes():
    base = [dict(name='mach', x=1, y=1, recipe='r'), dict(name='ins', x=1.5, y=2.5, direction=0), belt(.5, 3.5), belt(1.5, 3.5), belt(2.5, 3.5), dict(name='mach', x=10, y=10)]
    one = run(*base)
    assert one['info']['one_lane_fills'] == 1
    both = run(*base, dict(name='ins', x=.5, y=4.5, direction=8), dict(name='mach', x=1, y=6, recipe='r'))
    assert both['info']['one_lane_fills'] == 0

def test_fluid_port_and_mixing():
    m1 = dict(name='mach', x=0, y=0, recipe='wa'); m2 = dict(name='mach', x=4, y=0, recipe='oi')
    assert has(run(m1, far())['errors'], 'has no pipe')
    pipes = [dict(name='pipe', x=.5 + i, y=-1.5) for i in range(5)]
    r = run(m1, m2, *pipes)
    assert has(r['errors'], 'mixes fluids')
    assert not has(run(m1, *pipes[:1])['errors'], 'has no pipe')

# ---- loaders, merges, pipe-to-ground reach, lane overload (added with slices 5-8)
P['ldr'] = dict(_type='loader-1x1'); S['ldr'] = (1, 1)
for _md in (11, 27):
    P[f'ptg{_md}'] = dict(_type='pipe-to-ground', fluid_box=dict(pipe_connections=[dict(connection_type='underground', max_underground_distance=_md)]))
    S[f'ptg{_md}'] = (1, 1)

def test_input_loader_is_a_sink():
    chain = [belt(.5, .5), belt(1.5, .5), belt(2.5, .5)]
    assert has(run(*chain, far())['warnings'], 'dead end')
    assert not has(run(*chain, dict(name='ldr', x=3.5, y=.5, direction=4, type='input'), far())['warnings'], 'dead end')

def test_output_loader_is_a_source():
    rest = [belt(1.5, .5), belt(2.5, .5), dict(name='ins', x=2.5, y=1.5, direction=0), dict(name='mach', x=3, y=3, recipe='r'), far()]
    assert not has(run_strict(dict(name='ldr', x=.5, y=.5, direction=4, type='output'), *rest)['warnings'], 'never fed')
    assert has(run_strict(dict(name='pipe', x=.5, y=.5), *rest)['warnings'], 'never fed')

def test_pipe_to_ground_reach_from_prototype():
    def net(kind, k):
        m1 = dict(name='mach', x=0, y=0, recipe='wa'); m2 = dict(name='mach', x=2 + k, y=0, recipe='oi')
        return run(m1, m2, dict(name='pipe', x=.5, y=-1.5), dict(name=kind, x=1.5, y=-1.5, direction=12),
                   dict(name=kind, x=1.5 + k, y=-1.5, direction=4), dict(name='pipe', x=2.5 + k, y=-1.5))
    assert has(net('ptg27', 20)['errors'], 'mixes fluids')      # 20 tiles: joined by the long pipe-to-ground
    assert not has(net('ptg11', 20)['errors'], 'mixes fluids')  # too far for the plain one
    assert has(net('ptg11', 10)['errors'], 'mixes fluids')

def test_lane_overload_warning():
    es = [dict(name='mach', x=1, y=3, recipe='r'), dict(name='ins', x=.5, y=4.5, direction=0), belt(.5, 5.5), belt(1.5, 5.5), belt(2.5, 5.5), far()]
    assert has(run(*es, rates={'r': 32.0})['warnings'], 'over 80%') and has(run(*es, rates={'r': 40.0})['warnings'], 'overloaded')
    assert not has(run(*es, rates={'r': 20.0})['warnings'], 'over 80%')

P['pump'] = dict(_type='pump'); S['pump'] = (1, 2)

def test_overextended_segment_and_pump():
    pipes = [dict(name='pipe', x=.5, y=y + .5) for y in range(331)]
    assert has(run(*pipes)['warnings'], 'overextended')
    cut = [p for p in pipes if not (165 <= p['y'] < 167)]
    r = run(*cut, dict(name='pump', x=.5, y=166, direction=8))
    assert not has(r['warnings'], 'overextended') and r['info']['longest_fluid_segment_tiles'] == 165
    assert not has(run(*pipes[:320])['warnings'], 'overextended')

def test_pump_side_does_not_join():
    m1 = dict(name='mach', x=0, y=0, recipe='wa'); m2 = dict(name='mach', x=4, y=0, recipe='oi')
    # water line ends in a vertical pump at x 1.5; the oil line passes the pump's side at x 2.5: no join in the game
    side = run(m1, m2, dict(name='pipe', x=.5, y=-1.5), dict(name='pipe', x=1.5, y=-1.5), dict(name='pump', x=1.5, y=-3, direction=0),
               dict(name='pipe', x=2.5, y=-3.5), dict(name='pipe', x=3.5, y=-3.5), dict(name='pipe', x=4.5, y=-3.5), dict(name='pipe', x=4.5, y=-2.5), dict(name='pipe', x=4.5, y=-1.5))
    assert not has(side['errors'], 'mixes fluids')
    end = run(m1, m2, dict(name='pipe', x=.5, y=-1.5), dict(name='pipe', x=1.5, y=-1.5), dict(name='pump', x=1.5, y=-3, direction=0),
              dict(name='pipe', x=1.5, y=-4.5), dict(name='pipe', x=2.5, y=-4.5), dict(name='pipe', x=3.5, y=-4.5), dict(name='pipe', x=4.5, y=-4.5),
              dict(name='pipe', x=4.5, y=-3.5), dict(name='pipe', x=4.5, y=-2.5), dict(name='pipe', x=4.5, y=-1.5))
    assert has(end['errors'], 'mixes fluids')

def test_recipe_split_across_two_blocks_keeps_each_blocks_demand():
    # one recipe, two blocks of two machines each: block 'a' needs 0.2 crafts/s, block 'b' needs 1.4 (0.1 and 0.7 per machine)
    es = []
    for k, x in enumerate((0, 10, 20, 30)):
        es += [belt(x + .5, .5), dict(name='ins', x=x + .5, y=1.5, direction=0), dict(name='mach', x=x + 1, y=3, recipe='r')]
    blueprint = bp(*es); ents = blueprint['blueprint']['entities']
    group = lambda e: 'a' if e['position']['x'] < 20 else 'b'
    rates = group_rates(ents, P, REC, dict(a={'r': 0.2}, b={'r': 1.4}), group)
    assert sorted(rates.values()) == [0.1, 0.1, 0.7, 0.7]
    short = [s for s in check(blueprint, P, S, REC, machine_rates=rates)['errors'] if 'input inserters' in s]
    assert len(short) == 2 and all(any(f"mach#{n} " in s for s in short) for n in (9, 12))
    # the recipe-wide average (1.6 crafts/s over 4 machines) passes every machine and hides the short block
    assert not has(check(blueprint, P, S, REC, rates={'r': 1.6 / 4})['errors'], 'input inserters')


def test_underground_reaches_max_distance_and_no_further():
    ug = lambda x, t: dict(name='ug', x=x, y=.5, direction=4, type=t)
    assert not has(run(ug(.5, 'input'), ug(5.5, 'output'), far())['errors'], 'underground')      # 5 apart = max_distance
    assert has(run(ug(.5, 'input'), ug(6.5, 'output'), far())['errors'], 'no exit')

def test_fluid_port_needs_a_pipe_that_faces_it():
    mach = dict(name='mach', x=1, y=1, recipe='wa')
    def port(d):
        ptg = dict(name='ptg', x=1.5, y=-.5, direction=d)
        return check(bp(mach, ptg), dict(P, ptg=dict(_type='pipe-to-ground')), dict(S, ptg=(1, 1)), REC)
    assert not has(port(8)['errors'], 'fluid port')                                              # open towards the machine
    assert has(port(0)['errors'], 'does not face')

def test_amount_range_counts_as_its_middle():
    rec = {'r': dict(ingredients=[dict(type='item', name='a', amount_min=20, amount_max=40)], results=[])}
    es = [belt(.5, .5), dict(name='ins', x=.5, y=1.5, direction=0), dict(name='mach', x=1, y=3, recipe='r')]
    assert has(check(bp(*es), P, S, rec, rates={'r': 1.0})['errors'], '< need 30.0/s')

def test_belt_direction_matters():
    # items are put on at the right end of an eastbound belt and picked up upstream of that
    es = [belt(.5, .5), belt(1.5, .5), belt(2.5, .5), dict(name='ins', x=.5, y=1.5, direction=0), dict(name='mach', x=1, y=3, recipe='r'),
          dict(name='ins', x=2.5, y=1.5, direction=8), dict(name='mach', x=3, y=3, recipe='r'),
          dict(name='mach', x=-10, y=10)]                                        # so the belt's start is not at the blueprint edge
    w = run_strict(*es)['warnings']
    assert has(w, 'nothing upstream feeds it') and has(w, 'nothing downstream takes it')
    assert not has(run(*es)['warnings'], 'nothing upstream')                                     # a single block may be fed from outside
