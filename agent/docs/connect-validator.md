# Connectivity validator

Offline check of a blueprint (0e string, book or JSON) before it goes into a world. It extends the old validator (`tesi/validate.py`: unknown entities, overlaps, inserter endpoints, power) with belt, pipe and inserter-capacity checks.

Files: `agent/tesi/connect.py` (checks), `agent/tests/test_connect.py` (11 tests), `agent/tools/run_check.py` (command line).

```
cd agent
python tools/run_check.py "../blueprints/components/components automation blueprint book.txt" \
    --all-items ../data/all-items.json --merged ../v2/merged.json --tesi-path . [--sheet ../v2/data/linesheet-v2.json] [-v]
```

`merged.json` is built from the item export: `python v2/tools/build_merged.py data/all-items.json v2/merged.json` (not committed).

## What it checks

- Inserter pickup and drop endpoints (default and custom vectors) hit something; inserters between two belts.
- Belts: head-on belts, belts entering an underground exit from behind, undergrounds without an exit, side-loads and merges (warning), dead ends without a pickup, belt groups that are picked from but never fed or filled but never emptied.
- One-lane fills (all inserter drops of a belt group on one lane) are reported as info only.
- Machine fluid ports without a pipe; one pipe network carrying two fluids.
- With `--sheet`: per-machine input and output inserter capacity against the recipe need.
- Entity types `boiler` and `generator` are known (power plant).

## Not checked

- Which item is on a belt (needs item labels from the generator).
- Pipe throughput. Long-inserter reach beyond 2 tiles of custom vectors on splitters.
- Lane overload: a belt lane that carries more than half the belt rate is not flagged; compute lane loads by hand (see `v2/gen/wafer_slice_kpi.md`).

## Capacity model

Inserter capacity comes from measured rates (items/s, Factorio 2.1.25): fast 17.8 chest to chest, 12.4 from a belt, 12.5 onto a belt; express 52.9 / 30.4 / 26.1; express bulk 136 / 38.2 / 32.0. Source and method: `v2/measured/measurements-v2.json`. Other inserter names fall back to 60 x rotation speed x 8 x 0.8.

## Tested on

The original component book (1 error: a missing belt; 2 side-loads; 59 one-lane fills) and the fixed book (0 errors, 0 side-loads, 0 one-lane fills, matching `blueprints/components/CHANGELOG-fixed-book.md`); all generated slices in `v2/gen/`.
