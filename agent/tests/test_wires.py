from tesi.wires import wire_poles, validate_wires, COPPER

REACH = {'pole': 15, 'other': 7.5}


def bp(*poles, wires=None):
    ents = [dict(entity_number=i + 1, name=n, position=dict(x=x, y=y)) for i, (n, x, y) in enumerate(poles)]
    out = {'blueprint': {'entities': ents}}
    if wires is not None: out['blueprint']['wires'] = wires
    return out


def test_chain_joined_by_shortest_links():
    b = bp(('pole', 0, 0), ('pole', 12, 0), ('pole', 24, 0), ('pole', 12, 12))
    w = wire_poles(b, REACH)
    assert len(w) == 3 and all(x[1] == COPPER and x[3] == COPPER for x in w)
    assert [1, 5, 3, 5] not in w                      # 24 tiles: out of reach
    b['blueprint']['wires'] = w
    assert validate_wires(b, REACH) == []


def test_unwired_blueprint_is_reported_and_existing_wires_are_kept():
    b = bp(('pole', 0, 0), ('pole', 10, 0), ('pole', 20, 0))
    assert 'separate networks' in validate_wires(b, REACH)[0]
    b['blueprint']['wires'] = [[1, 5, 2, 5]]
    assert wire_poles(b, REACH) == [[2, 5, 3, 5]]


def test_reach_is_the_shorter_of_the_two_poles_and_far_poles_stay_split():
    b = bp(('pole', 0, 0), ('other', 10, 0))          # 10 > 7.5
    assert wire_poles(b, REACH) == []
    b['blueprint']['wires'] = [[1, 5, 2, 5]]
    assert any('long' in e for e in validate_wires(b, REACH))
