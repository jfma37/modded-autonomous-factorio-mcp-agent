# Export package

What this folder is: the index, KPI table and checks for the two deliverable designs. The blueprint files stay where the generators write them, so nothing is stored twice in git.

| Deliverable | Validated JSON | Importable blueprint string (`0eN...`) | KPI table | Picture |
|---|---|---|---|---|
| Factory (boundary-fed, 1.0 robot brain 4 /s) | [v2/assembly/final.json](../v2/assembly/final.json) | [v2/assembly/final.txt](../v2/assembly/final.txt) | [final_kpi.md](../v2/assembly/final_kpi.md) | [final.png](../v2/assembly/final.png) |
| Whole network (ore, water and crude oil in, robot brain out) | [v2/stage2/final_s2.json](../v2/stage2/final_s2.json) | [v2/stage2/final_s2.txt](../v2/stage2/final_s2.txt) | [final_s2_kpi.md](../v2/stage2/final_s2_kpi.md) | [final_s2.png](../v2/stage2/final_s2.png) (with legend) |

Also here:

- [KPI.md](KPI.md) and [kpi.csv](kpi.csv): one comparison table (throughput, machine counts, tiles squared, belt, pipe and inserter counts).
- [MANIFEST.json](MANIFEST.json): md5 and size of every deliverable, plus the counts.
- [build_export.py](build_export.py): regenerates the three files above from the blueprints; `python3 export/build_export.py --zip tesi-export.zip` also writes one zip with everything.

## Validation result (run 2026-12-18)

The connectivity validator (`agent/tools/run_check.py`, rules in [agent/docs/connect-validator.md](../agent/docs/connect-validator.md)) checks bounding-box collisions, belt, pipe and inserter connections, underground pairing, fluid mixing, lane loads and power:

| Blueprint | Entities | Errors | Warnings |
|---|---|---|---|
| Factory `final.txt` | 52,319 | **0** | 401 |
| Whole network `final_s2.txt` | 134,019 | **0** | 517 |

The warnings are of three kinds, all known and by design: packer inserters that move belt to belt, belt tails after the last pickup inside a lane packer, and splitter-meets-splitter notes in the balancer distributors. The generators write the same errors-and-checks list into `final_report.json` and `final_s2_report.json` (collisions, connections, underground pairing, pole wires, unpowered consumers, belts fed only by their own net, drill and pump outputs).

Command, from `agent/tools/`:

```
python3 run_check.py ../../v2/assembly/final.txt --all-items ../../data/all-items.json --merged ../../v2/merged.json --tesi-path ../
```

`v2/merged.json` is not committed; build it first with `python3 v2/tools/build_merged.py data/all-items.json v2/merged.json`.

## How to import

1. Copy the whole `0eN...` string from the `.txt` file (434 KB for the factory, 1.1 MB for the whole network).
2. In Factorio: Import string, paste, place. Strings this size are heavy for the game's text box, so the project imported them with a script (`raise_built`, then a fidelity check that compares every built entity with the blueprint: 0 differences in the game runs). The setup steps are in [v2/plan/final-assembly-setup.md](../v2/plan/final-assembly-setup.md) and [v2/plan/stage2-setup.md](../v2/plan/stage2-setup.md).
3. The whole network needs its world prepared first: ore patches, crude-oil spots and water strips from `final_s2_setup.json`, and after the import the speed modules (8 in every drill, 5 in every pumpjack), because a script import leaves module slots empty and the poles unwired.
4. Required mods: Factorio 2.1 with the owner's 75-mod list (Bob's mods, Editor Extensions 2.7.1, Creative Mod items), see section 4.2 of the main README. The infinity entities come from Editor Extensions and are used only by the test setup, not by the factory design itself.

## What the measured numbers mean

- **Factory 0.9961 /s, 523 MW:** balancer layout, run 2. The mean, 10-window block and power gates passed; the every-recipe-at-need check missed by up to 1.1% on 12 recipes. The first layout measured 1.000 /s (run 5).
- **Whole network 1.0047 /s, 1,736 MW:** stage 2 run 7 on the first-layout build, fed from the ground. The current balancer-layout stage 2 reaches 1.005 /s in steady state only after a 75-minute start-up.
- **Crude oil was topped up by script** in all stage 2 runs (main README, section 4.7).
- **1.05 /s design vs about 1.0 /s delivered:** [v2/plan/gap-1.0-vs-1.05.md](../v2/plan/gap-1.0-vs-1.05.md) (hypothesis, not confirmed).

## Reproducing the files

- Factory: `cd v2/assembly && FLUID_CACHE=/tmp/fcache python3 assemble.py --channel 10 --side-gap 3` (about 13 minutes; the output was checked byte-identical to the committed files on 2026-12-18), then `python3 kpi.py`.
- Whole network: `cd v2/stage2`, then `gen_stage2.py`, `assemble2.py`, `kpi2.py` (about 45 minutes the first time).
- Compare `md5sum` of the outputs with [MANIFEST.json](MANIFEST.json).
