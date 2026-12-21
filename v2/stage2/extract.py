"""Stage 2 extraction and fluid modules (offline), same block conventions as the factory: belts run south, item inputs enter at the top,
outputs leave at the bottom; fluid input ports are the top pipe of a stub (fed from the tile above), fluid output ports the bottom pipe
(giving to the tile below). Every function returns (entities, ports, meta) in block coordinates; meta lists what the setup script must
create in the world before the import (resources cannot be in a blueprint, water tiles cannot be placed by one) and what the block makes.

  mine(ore, k)            k ore belts: per belt one bob-mining-drill-4 on each side facing it (the two deliver 58 /s measured, ../data/design.json), every
                          slot an ee-super-speed-module (+250%); Joseph's array (blueprints/resource-gathering/ore drilling.txt) puts drills on both
                          sides of a belt the same way. Patch: the ore's infinite variant under every drill's 5 x 5 mining area.
  source_manifold(...)    a header pipe fed by offshore pumps on a painted water strip (water) or by bob-pumpjack-3 on crude-oil (oil),
                          with one output stub per consumer, each through a bob-pump-4 (4,800 /s, starts a new fluid segment).
  manifold(f, ins, outs)  a header pipe joining the producer ports of one fluid (stubs from the top) to its consumers (stubs to the bottom,
                          one bob-pump-4 each), so that every routed pipe is its own fluid segment (measured limit: 320 tiles per axis).
  plant()                 the tested 810 MW steam plant (v2/gen/plant_feed.json) with its infinity sources removed: each of its two water
                          inlets gets 3 offshore pumps (3,600 /s, the inlet needs 2,700 at full load) on a painted water strip; coal enters
                          at the three former loader tiles, moving north."""
import json, math, os

BELT, POLE, PIPE, PUMP = 'bob-ultimate-transport-belt', 'bob-medium-electric-pole-4', 'pipe', 'bob-pump-4'
DRILL, JACK, OFFSHORE, MODULE = 'bob-mining-drill-4', 'bob-pumpjack-3', 'offshore-pump', 'ee-super-speed-module'
N, E, S, W = 0, 4, 8, 12
DRILL_SLOTS, JACK_SLOTS, MOD_INV = 8, 5, 2                     # mining drill module inventory = 2 (Joseph's ore drilling.txt)
OVERFLOW = ('bob-oxygen', 'bob-chlorine', 'bob-hydrogen-sulfide')      # fluids whose manifold drains its surplus (run 2: oxygen from electrolysis and nitrogen has no other sink; run 3: chlorine from brine electrolysis filled up and blocked the electrolysers; run 6: hydrogen sulfide backed up
                                                # from the sulfur block, blocked petroleum gas sweetening 8% and left factory feed 547 short of petroleum gas)
VOID = 'bob-void-pump'
LANE, OFFSHORE_RATE, PUMP_RATE = 37.5, 1200.0, 4800.0
DESIGN = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'design.json')))
BELT_RATE = DESIGN['ore_belt_rate']   # an ore belt with 2 drills (one per lane): measured in the game, a drill drops at most about 29.5 /s onto a free lane (blocked 12% of the time even there), not 37.5; run 4: 2 bauxite drills gave 59-60 /s
HERE = os.path.dirname(os.path.abspath(__file__)); V2 = os.path.normpath(os.path.join(HERE, '..'))


def modules(n):
    return [dict(id=dict(name=MODULE), items=dict(in_inventory=[dict(inventory=MOD_INV, stack=s) for s in range(n)]))]


def infinite_ore(ore):
    return f'creative-mod_infinite-{ore}'


def mine(ore, k):
    """k units of 8 columns: [drill facing E][belt][drill facing W][pole]. The drop point (0, -1.85) rotated lands on the belt tile."""
    ents, ports = [], []
    add = lambda nm, x, y, **kw: ents.append(dict(name=nm, position=dict(x=x, y=y), **kw))
    for i in range(k):
        x0 = 8 * i
        add(DRILL, x0 + 1.5, 1.5, direction=E, items=modules(DRILL_SLOTS))
        add(DRILL, x0 + 5.5, 1.5, direction=W, items=modules(DRILL_SLOTS))
        for y in range(3): add(BELT, x0 + 3.5, y + .5, direction=S)
        add(POLE, x0 + 7.5, 1.5)
        ports.append(dict(dir='out', kind='belt', x=x0 + 3, y=2, items=[ore], rate={ore: BELT_RATE}, cap={ore: BELT_RATE}))
    meta = dict(kind='mine', ore=ore, belts=k, drills=2 * k, rate=k * BELT_RATE,
                resources=[dict(name=infinite_ore(ore), area=[-1, -1, 8 * k, 4], amount=60000)])   # every drill's 5 x 5 area; 60,000 = the infinite minimum, 20% yield (game test: 8,000 gave 2.7%, 6.4 /s per drill)
    return ents, ports, meta


def source_manifold(fluid, outs, n_src):
    """Header on row 3 (x 0 .. wd-1). Water: offshore pumps on row 2 facing north (water rows 0-1), output into the header below them.
    Oil: pumpjacks facing south on rows 0-2 (output tile = centre + (-1, 2) = header row 3), one pole row above them (row -1).
    Outputs: a bob-pump-4 facing south on rows 4-5 under every even column, the port pipe on row 6."""
    ents, ports, meta = [], [], dict(kind='source', fluid=fluid)
    add = lambda nm, x, y, **kw: ents.append(dict(name=nm, position=dict(x=x, y=y), **kw))
    C = len(outs)
    if fluid == 'water':
        wd = max(2 * n_src + 2, 2 * C - 1)
        for i in range(n_src): add(OFFSHORE, 2 * i + 1.5, 2.5, direction=N)      # the pump is 1.2 wide: one every 2 tiles
        meta.update(water=[[0, 0, 2 * n_src + 2, 2]], offshore_pumps=n_src, rate=n_src * OFFSHORE_RATE)
    else:
        wd = max(3 * n_src, 2 * C - 1)
        for i in range(n_src): add(JACK, 3 * i + 1.5, 1.5, direction=S, items=modules(JACK_SLOTS))
        for i in range(0, n_src, 2): add(POLE, 3 * i + 1.5, -0.5)
        meta.update(resources=[dict(name='crude-oil', position=[3 * i + 1.5, 1.5], amount=300000) for i in range(n_src)], pumpjacks=n_src,
                    rate=n_src * 675.0)
    for x in range(wd): add(PIPE, x + .5, 3.5)
    for j, r in enumerate(outs):
        x = 2 * j
        add(PUMP, x + .5, 5.0, direction=S); add(PIPE, x + .5, 6.5)
        ports.append(dict(dir='out', kind='pipe', x=x, y=6, items=[fluid], rate={fluid: r}, key=f'o{j}'))
    for x in range(1, max(2, 2 * C - 1), 10): add(POLE, x + .5, 4.5)
    return ents, ports, meta


def manifold(fluid, ins, outs):
    """Inputs: port pipes on row 0 at even columns; header row 1; outputs: bob-pump-4 facing south on rows 2-3, port pipe row 4."""
    ents, ports = [], []
    add = lambda nm, x, y, **kw: ents.append(dict(name=nm, position=dict(x=x, y=y), **kw))
    P, C = len(ins), len(outs); wd = 2 * max(P, C) - 1
    for i, r in enumerate(ins):
        add(PIPE, 2 * i + .5, .5); ports.append(dict(dir='in', kind='pipe', x=2 * i, y=0, items=[fluid], rate={fluid: r}, key=f'i{i}'))
    for x in range(wd): add(PIPE, x + .5, 1.5)
    for j, r in enumerate(outs):
        x = 2 * j
        add(PUMP, x + .5, 3.0, direction=S); add(PIPE, x + .5, 4.5)
        ports.append(dict(dir='out', kind='pipe', x=x, y=4, items=[fluid], rate={fluid: r}, key=f'o{j}'))
    for x in range(1, max(2, 2 * C - 1), 10): add(POLE, x + .5, 2.5)
    if fluid in OVERFLOW:                                              # surplus drain: overflow valve (opens above 80% full) -> pipe -> void pumps
        add('bob-overflow-valve', wd + .5, 1.5, direction=E)           # input west (the header end), output east
        add(PIPE, wd + 1.5, 1.5)
        add(VOID, wd + 2.5, 1.5, direction=E, recipe='void-' + fluid)  # input faces west
        add(VOID, wd + 1.5, .5, direction=N, recipe='void-' + fluid)   # input faces south
        add(VOID, wd + 1.5, 2.5, direction=S, recipe='void-' + fluid)  # input faces north
        add(POLE, wd + 2.5, 2.5)
    return ents, ports, dict(kind='manifold', fluid=fluid, inputs=P, outputs=C, pumps=C, overflow=fluid in OVERFLOW)


def plant():
    bp = json.load(open(os.path.join(V2, 'gen', 'plant_feed.json')))['blueprint']
    ents, ports, water = [], [], []
    num = {}
    for e in bp['entities']:
        if e['name'] == 'ee-infinity-loader':
            x, y = math.floor(e['position']['x']), math.floor(e['position']['y'])
            ports.append(dict(dir='in', kind='belt', x=x, y=y, items=['coal'], rate={}, acc=[x, y, N], key=f'coal{x}'))
            continue
        g = {k: v for k, v in e.items()}
        if e['name'] == 'infinity-pipe':                               # water inlet: plain pipe, header above, 3 offshore pumps, water strip
            g = dict(name=PIPE, position=e['position'], entity_number=e['entity_number'])
            x, y = math.floor(e['position']['x']), math.floor(e['position']['y'])
            for dx in (-1, 0, 1):                                       # pumps 1.2 wide: two per inlet, at dx -1 and +1 (2,400 /s of the 2,700 /s full-load need; plants run at 73%)
                ents.append(dict(name=PIPE, position=dict(x=x + dx + .5, y=y - .5)))
                if dx != 0: ents.append(dict(name=OFFSHORE, position=dict(x=x + dx + .5, y=y - 1.5), direction=N))
            water.append([x - 2, y - 4, x + 3, y - 2])
        ents.append(g)
    wires = bp.get('wires', [])
    return ents, ports, dict(kind='plant', water=water, offshore_pumps=2 * len(water), wires=wires, mw=810)
