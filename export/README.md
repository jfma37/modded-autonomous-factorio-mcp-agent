# Export package

What this folder is: the index, KPI table and checks for the two deliverable designs. The blueprint files stay where the generators write them, so nothing is stored twice in git. The JSON form of a blueprint is not committed; `python3 v2/tools/blueprint_json.py` writes it from the string.

| Deliverable | Importable blueprint string (`0eN...`) | KPI table | Picture |
|---|---|---|---|
| Factory (boundary-fed, 1.0 robot brain 4 /s) | [v2/assembly/final.txt](../v2/assembly/final.txt) | [final_kpi.md](../v2/assembly/final_kpi.md) | [final.png](../v2/assembly/final.png) |
| Whole network (ore, water and crude oil in, robot brain out) | [v2/stage2/final_s2.txt](../v2/stage2/final_s2.txt) | [final_s2_kpi.md](../v2/stage2/final_s2_kpi.md) | [final_s2.png](../v2/stage2/final_s2.png) (with legend) |

Also here:

- [KPI.md](KPI.md) and [kpi.csv](kpi.csv): one comparison table (throughput, machine counts, tiles squared, belt, pipe and inserter counts).
- [MANIFEST.json](MANIFEST.json): md5 and size of every deliverable, plus the counts.
- [build_export.py](build_export.py): regenerates the three files above and the build size figures in the main README from the blueprints and measurement files. It stops if a KPI file or a measured run belongs to another blueprint (SHA-256 of the string). `--check` only reports stale files; `--zip tesi-export.zip` also writes one archive that works on its own: this folder, the deliverables, the measured runs and the files linked from here, at their repository paths. Run it from a repository checkout.

## Validation result (run 2026-12-22)

`agent/tools/run_check.py` runs the complete offline suite (`agent/tesi/suite.py`): layout (unknown prototypes, duplicate numbers, collisions, inserter ends, loaders), connectivity (belts, pipes, inserters, underground pairing, fluid mixing; rules in [agent/docs/connect-validator.md](../agent/docs/connect-validator.md)), pole wires and power coverage. It exits 1 if any check finds an error. The MCP tool `validate_blueprint` calls the same suite.

| Blueprint | Entities | Errors | Warnings |
|---|---|---|---|
| Factory `final.txt` | 51,890 | **0** | 399 |
| Whole network `final_s2.txt` | 134,620 | **0** | 517 |

The warnings are packer inserters that move belt to belt, belt tails after the last pickup inside a lane packer, splitter-meets-splitter notes in the balancer distributors, and 2 lane load notes per blueprint (each lane on its own, splitters divide the flow): belts at 85% of a lane, see [v2/assembly/README.md](../v2/assembly/README.md).

The generators also write their own errors-and-checks list into `final_report.json` and `final_s2_report.json`, which adds checks that need the design data (belts fed only by their own net, drill and pump outputs).

Command, from `agent/tools/`:

```
python3 run_check.py ../../v2/assembly/final.txt --all-items ../../data/all-items.json --merged ../../v2/merged.json --sheet ../../v2/data/linesheet-v2.json --strict
```

`--all-items` is required. `--merged` can be left out (the same data is then merged in memory). Without `--sheet` the inserter rate and lane load checks are skipped, and the output says so. `--strict` is for a whole factory: a blueprint with no poles then fails the power check.

`v2/merged.json` is not committed; build it first with `python3 v2/tools/build_merged.py data/all-items.json v2/merged.json`.

## How to import

1. Copy the whole `0eN...` string from the `.txt` file (434 KB for the factory, 1.1 MB for the whole network).
2. In Factorio: Import string, paste, place. Strings this size are heavy for the game's text box, so the project imported them with a script (`raise_built`, then a fidelity check that compares every built entity with the blueprint: 0 differences in the game runs). The setup steps are in [v2/plan/final-assembly-setup.md](../v2/plan/final-assembly-setup.md) and [v2/plan/stage2-setup.md](../v2/plan/stage2-setup.md).
3. The whole network needs its world prepared first: ore patches, crude-oil spots and water strips from [final_s2_setup.json](../v2/stage2/final_s2_setup.json), and after the import the speed modules (8 in every drill, 5 in every pumpjack), because a script import leaves module slots empty and the poles unwired.
4. Required mods: Factorio 2.1 with the owner's 75-mod list (Bob's mods, Editor Extensions 2.7.1, Creative Mod items), see section 4.2 of the main README. The infinity entities come from Editor Extensions and are used only by the test setup, not by the factory design itself.

## What the measured numbers mean

These are the runs of the exported files:

- **Factory 1.0007 /s, 525 MW:** four distributors regrouped, regroup run 2 of 2026-12-22. Every gate passed.
- **Whole network 1.0003 /s, 1,745 MW:** ramp-fix run of 2026-12-22, cold start, fed from the ground. The mean and power gates passed; the 10-window block check (0.972, gate 0.98) and the recipe check (four recipes, lowest 0.984) failed.
- **Repeated runs:** both files were built and started again from different start states, five different factory runs and three of the whole network. [KPI.md](KPI.md) has the mean and the spread, [measured/repeats](../v2/measured/repeats/README.md) every run and the limits. The factory passed every gate each time, the whole network missed the block and recipe checks each time (lowest block 0.967).
- **Crude oil was topped up by script** in all stage 2 runs (main README, section 4.7).

Runs of older builds, which are **not** the exported files: factory 1.000 /s (first layout, run 5), 0.9961 /s (balancer layout before the regrouping, run 2) and 0.9982 /s (first regrouped build), whole network 1.0047 /s with the crude top-up (first layout, stage 2 run 7), whole network 0.9900 /s (10 coal belts, ferric run) and 0.9957 /s (11 coal belts, the export before the start-up fix, rebuild run).

The design is sized for 1.05 /s and delivers about 1.0 /s. A test with 31 more machines delivered less (0.9471 /s), see section 5, step 15 of the main README.

## Reproducing the files

- Factory: `cd v2/assembly && FLUID_CACHE=/tmp/fcache python3 assemble.py --channel 10 --side-gap 3 --stall-from 24` (about 13 minutes; the output was checked byte-identical to the committed file on 2026-12-22), then `python3 kpi.py`.
- Whole network: `cd v2/stage2`, then `gen_stage2.py`, `assemble2.py`, `kpi2.py` (about 45 minutes the first time).
- Compare `md5sum` of the outputs with [MANIFEST.json](MANIFEST.json).
