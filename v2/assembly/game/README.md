# Factory-only game test

One maintained set of scripts for running `../final.txt` in the v2 test world. The world identity check, backup, import, tick stepping with the 120 s stall limit and the entity comparison are the stage 2 ones (`../../stage2/game/`). Older run folders under `../../measured/` are records.

Start the server with `testworld.py serve` from this checkout, then, with `v2/merged.json` built (`python3 v2/tools/build_merged.py data/all-items.json v2/merged.json`):

| Step | Script | What it does |
|---|---|---|
| 0 | `ends.py` | Belt ends and block positions of the committed design (no game needed) |
| 1 | `world.py` | Backup save, terrain check, clears the factory area. Stops before clearing if anything stands outside it (`--wipe-surface`) or if there is water in it (`--replace-water`) |
| 2 | `import_bp.py` | Imports and revives; stops on a partial build; records blueprint SHA-256, git commit and active mods in the world |
| 3 | `fidelity.py` | Compares every entity with the blueprint; exit code 1 on an unexpected difference |
| 4 | `smoke.py` | Starts the boilers, 10 game minutes |
| 5 | `run.py` | Warm-up, then 120 windows of 60 s. A shorter, stalled or interrupted run is written but not accepted |

Results go to `v2/measured/factory/`; set `FACTORY_OUT` to give each run its own folder. `FACTORY_DESIGN=candidate/final` imports and measures a rebuild in `v2/assembly/candidate/` that is not published yet (`v2/handover/` must be the one it was built from). To publish a run, point `DELIVERABLES` in `export/build_export.py` at its `run.json`.

Status: tested with stand-ins (`agent/tests/test_factory_game.py`), and once in the game with a 3-minute trial run (2026-12-22, [verification record](../../../agent/docs/verification.md)). A full 120-window run with them has not been made yet.
