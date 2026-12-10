# Ratio audit tools (milestone 89)

Scripts used to check, change and measure the component area (x 280..700, y -80..480) of factorio-testworld over RCON. Results are in `analysis/component-routing-plan.md`, under "Ratio audit and capacity fixes".

Run them from this folder, with the test server running.

## 1. Get the world state

| Script | What it does |
|---|---|
| `python dump.py` | Writes every entity in the area to `comp.txt`, one line each: name, type, position, direction, underground type or splitter settings, pickup and drop positions, recipe, modules, inserter targets, unit number. |
| `python runlua.py samp.lua` | Appends the items on each inserter's pickup belt to `factorio-test/script-output/samp.txt`. Run it a few times, then copy the file here as `samp.txt`. |

## 2. Model the capacity

`model.py` holds the shared code. It works out per-inserter throughput, calibrated on the bench in the world (`bench.py`, results in `bench_hand*.txt`), and per-machine capacity: the minimum of machine speed, the input-inserter max-flow and the output inserters.

| Script | What it does |
|---|---|
| `python audit.py now` | Capacity per recipe: machine, input inserters, output inserters. |
| `belts.py` | Lane-level belt graph used by the flow scripts: 37.5/s per lane, side-loads onto one lane, splitters shared, undergrounds paired. |
| `python flow.py ITEM` | Max-flow from the producers' output inserters to the consumers' input inserters, with demand from `need.txt` (the per-item need at 0.2 robot brain 4/s), and the lanes that cap it. |
| `back.py` | Traces a supply path backwards from the consumers of an item. |
| `lbt.py` | The line-balancing table, before and after. |
| `kpi.py` | Entity counts and occupied tiles. |

## 3. Plan and place a change

- `patch.py` holds the builders, the validator and the placer.
  - The validator checks for tile collisions, for inserter pickup and drop positions that land on nothing, and for underground inputs that have no output.
  - The placer uses `create_entity` and sets the inserter vectors.
- `pB.py` ... `pT.py` are the changes of milestone 89. Each file's `build(E)` returns (unit numbers to remove, entities to add).
- `simflow.py` checks a change in the model before it is placed.
- `doD.py NAME...` validates and places a change.
- `chkins.py` checks the placed inserters' vectors and power in the game.

## 4. Measure in game

| Script | What it does |
|---|---|
| `python livewin.py N 8 TAG` | Samples machine status every second for N real seconds at game speed 8. |
| `python anal.py TAG` | Turns those samples into made/s against need, and the top states per recipe. |
| `python permach.py TAG RECIPE...` | Shows the states machine by machine. |
| `walkp.py X Y N` | Walks a belt downstream and prints its lane contents. |
| `beltq.lua` | Prints the lane contents at given points. |
| `mach.lua` | Prints the machine and inserter states in an area. |
