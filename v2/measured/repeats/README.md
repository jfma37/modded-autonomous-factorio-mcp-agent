# Repeated runs of the two final blueprints

One run says what a factory did once. These runs say how much that figure moves when the same blueprint is built and started again. Every figure in the tables is read from the committed `run.json` files by `python v2/tools/repeats.py`; nothing is typed by hand.

## How the runs were made

- Both blueprints were frozen first (SHA-256, git commit, mod list and game version below). If one of them changed, its series would have to start again, and the script refuses a run of any other blueprint.
- Every run is one call of `v2/tools/run_series.py`: it copies the same base save over the served world, clears the building area, imports the blueprint, compares every built entity with the file, waits the extra start delay, runs the 10-minute smoke test and the warm-up, and then measures 120 windows of 60 game seconds. The result has its own folder here.
- The run is the unit. The 120 windows inside one run depend on each other, so they are not 120 samples. The confidence interval uses the t-distribution over the runs.
- Every run is listed. A run may leave the statistics only for a technical reason that its own files show (missing windows, wrong blueprint, failed comparison), never because it is low.

## Results

<!-- repeats:begin -->
Written by `python v2/tools/repeats.py` from the committed run files; do not edit between the markers.

Frozen for the whole series: git commit `3727ad3`, Factorio 2.1.25, mods and settings as pinned in [`data/modpack/`](../../../data/modpack/README.md) (`275c8d270f60`).

### Factory, fed at its boundary

`v2/assembly/final.txt`, SHA-256 `8d528d2648cf817bcf4d30d76c3243a436f11c4989bf6238a47344375ea32531`. 3 different runs of 5 planned, 2 more listed but not counted.

| Per run | Extra start delay, s | Robot brains /s | Lowest 10-window block /s | Mean power, MW | MW per robot brain /s | Idle share of the machines | Gates failed | Counted |
|---|---|---|---|---|---|---|---|---|
| [factory-1](../../../v2/measured/repeats/factory-1/run.md) | 0 | 1.0007 | 0.9917 | 524.8 | 524.4 | 0.0569 | none | yes |
| [factory-2](../../../v2/measured/repeats/factory-2/run.md) | 7 | 0.9986 | 0.9883 | 524.1 | 524.8 | 0.0579 | none | yes |
| [factory-3](../../../v2/measured/repeats/factory-3/run.md) | 13 | 1.0006 | 0.9950 | 524.8 | 524.5 | 0.0566 | none | yes |
| [factory-4](../../../v2/measured/repeats/factory-4/run.md) | 23 | 1.0006 | 0.9950 | 524.8 | 524.5 | 0.0566 | none | no: same run as factory-3 |
| [factory-5](../../../v2/measured/repeats/factory-5/run.md) | 37 | 1.0006 | 0.9950 | 524.8 | 524.5 | 0.0566 | none | no: same run as factory-3 |

| Over the runs | n | Mean | Sample SD | Minimum | Maximum | 95% confidence interval of the mean |
|---|---|---|---|---|---|---|
| Robot brains /s | 3 | 1.0000 | 0.0012 | 0.9986 | 1.0007 | 0.9970 to 1.0029 |
| Lowest 10-window block /s | 3 | 0.9917 | 0.0034 | 0.9883 | 0.9950 | 0.9833 to 1.0000 |
| Mean power, MW | 3 | 524.57 | 0.40 | 524.1 | 524.8 | 523.56 to 525.57 |
| MW per robot brain /s | 3 | 524.58 | 0.22 | 524.4 | 524.8 | 524.04 to 525.13 |
| Idle share of the machines | 3 | 0.0571 | 0.0007 | 0.0566 | 0.0579 | 0.0554 to 0.0588 |

A start delay that gives the same 120 window counts as an earlier run is that run again, so it counts once. With the copies counted too, robot brains would be 1.0002 /s with a sample SD of 0.0009 over 5 runs.

<!-- repeats:end -->
