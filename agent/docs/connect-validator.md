# Connectivity validator

Offline check of a blueprint (0e string, book or JSON) before it goes into a world. It extends the old validator (`tesi/validate.py`: unknown entities, overlaps, inserter endpoints, power) with belt, pipe and inserter-capacity checks.

The command line and the MCP tool `validate_blueprint` run this check together with the layout, pole wire and power checks (`agent/tesi/suite.py`); the exit code is 1 if any of them finds an error.

Files: `agent/tesi/connect.py` (checks), `agent/tests/test_connect.py` (11 tests), `agent/tools/run_check.py` (command line).

```
cd agent
python tools/run_check.py "../blueprints/components/components automation blueprint book.txt" \
    --all-items ../data/all-items.json --merged ../v2/merged.json --tesi-path . [--sheet ../v2/data/linesheet-v2.json] [-v]
```

`merged.json` is built from the item export: `python v2/tools/build_merged.py data/all-items.json v2/merged.json` (not committed).

## What it checks

- Inserter pickup and drop endpoints (default and custom vectors) hit something; inserters between two belts.
- Belts: head-on belts, belts entering an underground exit from behind, undergrounds without an exit, side-loads and merges (warning), dead ends without a pickup, belt groups that are picked from but never fed or filled but never emptied. Loaders count as belt ends: an input loader at the end of a belt is a sink, an output loader behind its start is a source. A splitter with one output side open on purpose (a merge) is not a dead end.
- One-lane fills (all inserter drops of a belt group on one lane) are reported as info only.
- Machine fluid ports without a pipe; one pipe network carrying two fluids. Pipe-to-ground pairs join up to the prototype's `max_underground_distance` (11 plain, 27 copper-tungsten).
- With `--sheet` (or rates passed by a generator): per-machine input and output inserter capacity against the recipe need, and **lane overload**: the items/s that output inserters drop on each lane of a belt, warned above 80% of the lane (37.5 /s on the ultimate belt). Source of the 80%: the slice 3 game test, where a lane at 89.6% left its last machine at 87.5%.
- When one recipe is made in two blocks with different demand (carbon: factory and stage 2), pass `machine_rates` from `group_rates()` so each block's machines carry their own load, not the recipe-wide average.
- Entity types `boiler` and `generator` are known (power plant).

## Not checked

- Which item is on a belt (needs item labels from the generator).
- Pipe throughput. Long-inserter reach beyond 2 tiles of custom vectors on splitters.
- Lane load from items that arrive by belt from upstream (only inserter drops are counted).
- Pipe segment length limits (game `max_pipeline_extent`); the slices keep their pipe segments short.

## Capacity model

Inserter capacity comes from measured rates (items/s, Factorio 2.1.25): fast 17.8 chest to chest, 12.4 from a belt, 12.5 onto a belt; express 52.9 / 30.4 / 26.1; express bulk 136 / 38.2 / 32.0. Source and method: `v2/measured/measurements-v2.json`. Other inserter names fall back to 60 x rotation speed x 8 x 0.8.

## Tested on

The original component book (1 error: a missing belt; 2 side-loads; 59 one-lane fills) and the fixed book (0 errors, 0 side-loads, 0 one-lane fills, matching `blueprints/components/CHANGELOG-fixed-book.md`); all generated slices in `v2/gen/` and the hand-over modules in `v2/handover/`. Tests: `agent/tests/test_connect.py` (15 cases, including loaders, pipe-to-ground reach and lane overload).
