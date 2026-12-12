# Slice 3 game test (2026-12-12)

Result and tables: [results.md](results.md). Numbers per window and per belt: `results.json`. Scripts that took the measurement: `s3_*.py`, `sample.lua`, `rc.py` (reads the RCON password from the repo root file, which is not committed).

Notes on what is stored here:

- `raw_samples.json` is stored compressed (`raw_samples.json.gz`, 10.8 MB uncompressed). Run `gunzip -k raw_samples.json.gz` before `s3_analyse.py`.
- `built_entities.json` and `fidelity.json` are the import check (1,041 of 1,041 entities, 0 differences).
- The script that wired the poles (`link3.lua` in the report) was not kept. It is not needed any more: the slice 4 blueprints carry their pole wires, and `v2/tools/add_wires.py` adds them to the older ones.
- `boilers.lua`, `q1.lua`, `ins_probe.lua`, `power_break.lua` are small probes used while checking the plant and the one slow wafer machine.
- The server start log was left out (it only holds local paths).
