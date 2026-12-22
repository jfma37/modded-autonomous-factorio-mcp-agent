# v2: a new test world designed from scratch for 1.0 robot brain 4/s

The first world (milestones 1 to 93) copies the project owner's blueprints and reaches 0.22/s for one module. v2 asks a different question: what is the best layout for 1.0/s when the factory is designed from the recipe table, with plates, wafer inputs and fluids supplied at a boundary wall, and judged on footprint, belt and pipe length, power and idle machines? It runs in its own world, `factorio-testworld-v2`, which never touches the first one. Everything is designed and validated offline first, then tested in the game slice by slice with test harnesses (infinite sources and sinks).

Step table and decisions: [plan/new-testworld-foundation.md](plan/new-testworld-foundation.md). Current layout and numbers: [plan/floorplan-reconciled-v3.md](plan/floorplan-reconciled-v3.md).

## Where it stands

| Step | State |
|---|---|
| Chain at 1.0/s from the registry | 1,237 machines (913 electronics machine 3, 156 assembling machine 6, 110 mixing furnaces, 58 chemical plants), 6,568 machine tiles, 464 MW machine power, 19 boundary items. [data/](data/) |
| Line sheet and port budget | Done: machines per recipe, belts and inserters per port. [data/linesheet-v2.md](data/linesheet-v2.md), [data/budget-v2.md](data/budget-v2.md) |
| Connectivity validator | Done: [agent/tesi/connect.py](../agent/tesi/connect.py), [docs](../agent/docs/connect-validator.md) |
| In-game measurements (inserters, loaders, power plant, pipes) | Done on the PC, factual results in [measured/](measured/) |
| Floorplan and boundary wall | Done offline: 18 blocks in 3 columns, wall in an inner gap, 270 x 233 = 62,910 tiles with every block at its real generated size. Wall: 35 item belts and 12 fluid lines. [floorplan/](floorplan/), [gen/wall_v3.txt](gen/wall_v3.txt) |
| Build slices, generated and validated (0 errors) | All 8: 1a tinned copper cable, 1b plain and gilded cable, 2 solder, 3 silicon powder and wafers (**tested in the game: 615 wafers /s, [results](measured/slice3/results.md)**), 4 resin, synthetic wood, plastic, glass, silicon nitride, carbon, 5 components (310 machines), 6 boards (353), 7 circuits and processing units (89), 8 robot brain and module case (8). 1,244 machines at 1.0 /s (exact need 1,237; the rest are whole cells and pairs); since 2026-12-13 sized for 1.05 /s (about 5% spare): 1,306 machines. [gen/](gen/) |
| Hand-overs between slices | Designed offline: 32 splitter distributors (max-flow checked) and 13 kinds of lane packers for the 46 two-item belts. [handover/handover-plan.md](handover/handover-plan.md) |
| Game tests of every slice | **Passed 2026-12-12**: all 33 recipes of slices 1a to 8 at or above need in ten 60 s windows, robot brain 4 at 1.00 /s, 16,352 entities imported without a difference, about 486 MW. All 26 lane packer lanes pass (packer 5 first failed because one test sink, a loader into a void chest, takes only about 58 /s; with two sinks it gives 30.7 /s per lane). Pipe lines: 320 tiles per axis, then a `bob-pump-4`. [measured/slices/results.md](measured/slices/results.md) |
| Final assembly | **Done offline 2026-12-12**: all 26 blocks, 32 distributors, 46 lane packers, boundary sources, 810 MW plant and poles in one blueprint, 563 nets routed (534 belts, 29 pipes), 0 collisions, 0 connection errors, one power network. Factory 311 x 442 = 137,462 tiles, 28,719 entities, 1,244 machines, about 534 MW. Whole-chain runs: 0.696 /s (resin distributor), then 0.923 /s after rebuilding the distributors to pass a splitter simulation (lane packer 7 too slow); packers re-rated at 7.5 /s per fast inserter: 0.947 /s. Rebuilt 2026-12-13 with about 5% spare machines (every recipe sized for 1.05 /s): factory 339 x 445 = 150,855 tiles, 1,306 machines, 967 splitters, 0 errors; then every second lane packer copy mirrored so both belt lanes are used: 29,789 entities, 0 errors. [assembly/](assembly/), KPI [assembly/final_kpi.md](assembly/final_kpi.md) |
| Setup in the v2 world, whole-chain run | **First run 2026-12-13**: built exactly (all entities, one power network), smoke test passed, 2 game hours at 1,379 UPS: **0.696 robot brains /s**, limited by the resin distributor. Distributors rebuilt to pass a splitter simulation: **0.923 /s** in the second run, limited by lane packer 7 (fast inserters reach about 8.5 /s belt to belt in the factory); packers re-rated at 7.5 /s: **0.947 /s** in the third run (most recipes at 94 to 95% of need, no single bottleneck left). Rebuilt with about 5% spare machines (every recipe sized for 1.05 /s): **0.963 /s** in the fourth run, limited by a lane imbalance (the four lane packer 9 copies drew almost only from one lane). Every second packer copy mirrored: **1.000 /s in the fifth run, every gate passed** (all 34 recipes at or above need, 525 MW, idle 5.8%). Results [measured/final4/](measured/final4/run.md), [measured/final5/](measured/final5/run.md). Stage 2 sizing (extraction from infinite patches): [extraction/size.md](extraction/size.md). [plan/final-assembly-setup.md](plan/final-assembly-setup.md) |
| Stage 2: supply from ore, water and oil | **Done and measured in the game**: the factory unchanged, its wall sources replaced by 10 infinite ore fields (102 `bob-mining-drill-4`, 8 super speed modules each), 5 `bob-pumpjack-3`, 21 offshore pumps, 2,000 max tier processing machines (a linear program plus 7 added against start-up shortages) and 3 coal-fired steam plants; ore fields on the north edge, processing bands, factory south, plants west. 572 x 809 = 462,748 tiles, 134,620 entities, 0 errors in every check; 1.0003 /s and 1,745 MW over 2 game hours ([run](measured/stage2/ramp-fix/run.md)). [stage2/README.md](stage2/README.md), KPI [stage2/final_s2_kpi.md](stage2/final_s2_kpi.md) |
| Optimisation, export | Not started |

## Folders

| Folder | What is in it |
|---|---|
| `data/` | Registry, line sheet and port budget for the chain (JSON and readable tables) |
| `tools/` | `build_merged.py` (item export to the prototype table the generators read), `linesheet.py`, `budget.py`, `add_wires.py` (adds the copper pole wires to a finished blueprint; a script import does not connect poles) |
| `plan/` | Step table, floorplan write-ups (v3 is current, `floorplan-blocks-v2.md` is the first estimate, `floorplan-and-wall-v2.md` is the strip floorplan from the measuring session), token plan |
| `floorplan/` | Block floorplan search (`floorplan.py`), strip construction (`strips.py`), block areas (`areas.py`), pictures and tables |
| `gen/` | Blueprint generators and their outputs: build slices (`gen_*_slice*.py` for 1 to 4, `gen_slices.py` + `celllib.py` for 5 to 8), test harnesses (`harness.py` + `harnesslib.py`, `*_harness.txt`), boundary wall (`gen_wall.py`), power plant feed (`gen_plant.py`), each with a `.txt` importable string, `.json`, validation report and KPI file; `test_expect.py` writes the expected game test numbers |
| `assembly/` | Final assembly: placement, belt and pipe router, power, checks, KPI table and picture; the whole factory as `final.txt` |
| `extraction/` | Stage 2 sizing and the recipe plan by linear program (`lp.py` -> `lp.md`) |
| `stage2/` | Stage 2 blocks, assembly with the factory, checks, KPI table and picture (`final_s2.*`) |
| `handover/` | Item flows between slices (`flows.py`), splitter distributors checked by a splitter simulation (`splitsim.py`) and lane packers (`gen_handover.py`, modules in `modules/`), lane packer test harness (`pack_harness.py`) |
| `measured/` | Measurements taken in the game (inserter and loader rates, power plant, pipe tests), the scripts that took them, and the strip floorplan of the measuring session |
| `thread-outputs/` | Every file delivered in the v2 work thread, numbered in delivery order with its date, each with a link to its current version ([index](thread-outputs/README.md)) |
| `token-tools/` | Small tools and rules to keep the cost of long sessions down |

## Rebuilding

From the repo root, with Python 3 and the repo's `data/all-items.json`:

```
python v2/tools/build_merged.py data/all-items.json v2/merged.json      # not committed
cd v2/tools
python linesheet.py ../data/registry-v2.json ../merged.json --out ../data/linesheet-v2
python budget.py ../data/linesheet-v2.json ../data/registry-v2.json ../merged.json --out ../data/budget-v2
cd ../gen
python gen_wafer_slice.py --all-items ../../data/all-items.json --merged ../merged.json --tesi-path ../../agent --out wafer_slice
python gen_slices.py --all-items ../../data/all-items.json --merged ../merged.json --tesi-path ../../agent             # slices 5 to 8 + harnesses (--selftest: 9 seeded defects)
cd ../handover
python gen_handover.py --all-items ../../data/all-items.json --merged ../merged.json --tesi-path ../../agent
cd ../floorplan
python flows.py
cd ../extraction
python lp.py                                                          # needs scipy
```

The design scale (1.05 robot brains/s) and the measured ore-belt rate (58 /s from 2 drills) are set once, in [data/design.json](data/design.json). `linesheet.py` uses that scale by default (`--scale` overrides it), and `flows.py` and `lp.py` stop if the line sheet was built for another one.

The other generators take the same arguments (their usage line is at the top of each file). The floorplan rebuild commands are in [plan/floorplan-reconciled-v3.md](plan/floorplan-reconciled-v3.md). All generated files in `data/`, `floorplan/` and `gen/` were rebuilt from this layout and came out identical (the `params` field of the data files records the command line; `flows.py` now sorts its items so repeated runs agree).

Notes: `floorplan/floorplan-v2-explained.html` is a frozen picture of the first estimate; `render_explained.py --tag v3` produces the current one and writes the PNG through Playwright. `measured/scripts/` write their scratch files next to themselves and read the RCON password from the repo root, which is not committed.
