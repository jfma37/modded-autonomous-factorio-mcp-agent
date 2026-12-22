# Repeated runs of the two final blueprints

One run says what a factory did once. These runs say how much that figure moves when the same blueprint is built and started again. Every figure in the tables is read from the committed `run.json` files by `python v2/tools/repeats.py`; nothing is typed by hand.

## How the runs were made

- Both blueprints were frozen first (SHA-256, git commit, mod list and game version below). If one of them changed, its series would have to start again, and the script refuses a run of any other blueprint.
- Every run is one call of `v2/tools/run_series.py`: it copies the same base save over the served world, clears the building area, imports the blueprint, compares every built entity with the file, waits the extra start delay, runs the 10-minute smoke test and the warm-up, and then measures 120 windows of 60 game seconds. The result has its own folder here.
- The run is the unit. The 120 windows inside one run depend on each other, so they are not 120 samples. The confidence interval uses the t-distribution over the runs.
- Every run is listed. A run may leave the statistics only for a technical reason that its own files show (missing windows, wrong blueprint, failed comparison), never because it is low.

- A run that equals an earlier one in all 120 window counts is that run again. It stays in the table, marked as a copy, and counts once. The rule looks at equality only, not at the value.

## What was varied: sensitivity to the start state

The game is deterministic. The first factory run here gave the same 120 window counts as the run that was already published for this blueprint ([regroup/run2](../regroup/run2/run.md)), so repeating the same start only repeats the same numbers. The start was therefore varied in one documented way: extra game seconds between the import and the start of the plants. The result is a **sensitivity to the start state**, not random measurement noise.

- Factory: 0, 7, 13, 23 and 37 seconds were planned. During the delay the factory has no power, because its plant has no coal yet, so only the boundary belts fill. After at most 13 seconds nothing changes any more, and the delays of 13, 23 and 37 seconds gave one and the same run. Two more delays inside the first 13 seconds (3 and 10 seconds) were added to reach the five different runs that were planned. That rule was set before they were measured, and nothing was left out.
- Whole network: 0, 7 and 13 seconds gave three different runs. Here the build also starts a few game ticks earlier or later each time (19 ticks between the three runs), so even two runs without a delay differ: [stage2/ramp-fix](../stage2/ramp-fix/run.md), the run published before the freeze, had 1.0003 /s and a lowest block of 0.972. It is not part of the series.
- No run failed and none was repeated.

## Results

![Repeated runs of both blueprints](../../gallery/improvements/3_repeat-runs.png)

<!-- repeats:begin -->
Written by `python v2/tools/repeats.py` from the committed run files; do not edit between the markers.

Frozen for the whole series: git commit `3727ad3`, Factorio 2.1.25, mods and settings as pinned in [`data/modpack/`](../../../data/modpack/README.md) (`275c8d270f60`).

### Factory, fed at its boundary

`v2/assembly/final.txt`, SHA-256 `8d528d2648cf817bcf4d30d76c3243a436f11c4989bf6238a47344375ea32531`. 5 different runs of 5 planned, 2 more listed but not counted.

| Per run | Extra start delay, s | Robot brains /s | Lowest 10-window block /s | Mean power, MW | MW per robot brain /s | Idle share of the machines | Gates failed | Counted |
|---|---|---|---|---|---|---|---|---|
| [factory-1](../../../v2/measured/repeats/factory-1/run.md) | 0 | 1.0007 | 0.9917 | 524.8 | 524.4 | 0.0569 | none | yes |
| [factory-2](../../../v2/measured/repeats/factory-2/run.md) | 7 | 0.9986 | 0.9883 | 524.1 | 524.8 | 0.0579 | none | yes |
| [factory-3](../../../v2/measured/repeats/factory-3/run.md) | 13 | 1.0006 | 0.9950 | 524.8 | 524.5 | 0.0566 | none | yes |
| [factory-4](../../../v2/measured/repeats/factory-4/run.md) | 23 | 1.0006 | 0.9950 | 524.8 | 524.5 | 0.0566 | none | no: same run as factory-3 |
| [factory-5](../../../v2/measured/repeats/factory-5/run.md) | 37 | 1.0006 | 0.9950 | 524.8 | 524.5 | 0.0566 | none | no: same run as factory-3 |
| [factory-6](../../../v2/measured/repeats/factory-6/run.md) | 3 | 1.0001 | 0.9933 | 524.5 | 524.4 | 0.0574 | none | yes |
| [factory-7](../../../v2/measured/repeats/factory-7/run.md) | 10 | 0.9994 | 0.9917 | 524.3 | 524.6 | 0.0579 | none | yes |

| Over the runs | n | Mean | Sample SD | Minimum | Maximum | 95% confidence interval of the mean |
|---|---|---|---|---|---|---|
| Robot brains /s | 5 | 0.9999 | 0.0009 | 0.9986 | 1.0007 | 0.9988 to 1.0010 |
| Lowest 10-window block /s | 5 | 0.9920 | 0.0025 | 0.9883 | 0.9950 | 0.9889 to 0.9951 |
| Mean power, MW | 5 | 524.50 | 0.31 | 524.1 | 524.8 | 524.12 to 524.88 |
| MW per robot brain /s | 5 | 524.56 | 0.17 | 524.4 | 524.8 | 524.35 to 524.77 |
| Idle share of the machines | 5 | 0.0573 | 0.0006 | 0.0566 | 0.0579 | 0.0566 to 0.0581 |

A start delay that gives the same 120 window counts as an earlier run is that run again, so it counts once. With the copies counted too, robot brains would be 1.0001 /s with a sample SD of 0.0008 over 7 runs.

One further run of this blueprint would fall between 0.9972 and 1.0026 /s with 95% confidence. Earlier builds have one run each; assuming that they spread as much as this one:

| Earlier build | Robot brains /s, one run | Compared with that range |
|---|---|---|
| [before the regrouping (balancers run 2)](../../../v2/measured/balancers/run2/run.md) | 0.9961 | below: the difference is larger than the start explains |
| [first regrouped build (regroup run 1)](../../../v2/measured/regroup/run1/run.md) | 0.9982 | inside: the difference may come from the start alone |

### Whole network, fed from ore, water and crude oil (crude oil topped up by script)

`v2/stage2/final_s2.txt`, SHA-256 `f2d3b70a73827c069b44b1bd5ddc3fee3f352bb862514f835b5b6e0df9b3649e`. 3 different runs of 3 planned.

| Per run | Extra start delay, s | Robot brains /s | Lowest 10-window block /s | Mean power, MW | MW per robot brain /s | Idle share of the machines | Ramp-up time, game minutes from the cold start | Robot brains /s after the ramp-up | Gates failed | Counted |
|---|---|---|---|---|---|---|---|---|---|---|
| [stage2-1](../../../v2/measured/repeats/stage2-1/run.md) | 0 | 1.0014 | 0.9667 | 1746.3 | 1743.8 | 0.0524 | 42 | 0.9968 | no 10-window block below 0.98; every recipe at or above need (0.5% tolerance) | yes |
| [stage2-2](../../../v2/measured/repeats/stage2-2/run.md) | 7 | 1.0003 | 0.9667 | 1746.1 | 1745.6 | 0.0532 | 45 | 0.9959 | no 10-window block below 0.98; every recipe at or above need (0.5% tolerance) | yes |
| [stage2-3](../../../v2/measured/repeats/stage2-3/run.md) | 13 | 1.0011 | 0.9683 | 1746.0 | 1744.0 | 0.0527 | 43 | 0.9964 | no 10-window block below 0.98; every recipe at or above need (0.5% tolerance) | yes |

| Over the runs | n | Mean | Sample SD | Minimum | Maximum | 95% confidence interval of the mean |
|---|---|---|---|---|---|---|
| Robot brains /s | 3 | 1.0009 | 0.0006 | 1.0003 | 1.0014 | 0.9995 to 1.0024 |
| Lowest 10-window block /s | 3 | 0.9672 | 0.0010 | 0.9667 | 0.9683 | 0.9648 to 0.9696 |
| Mean power, MW | 3 | 1746.10 | 0.14 | 1746.0 | 1746.3 | 1745.76 to 1746.45 |
| MW per robot brain /s | 3 | 1744.49 | 0.97 | 1743.8 | 1745.6 | 1742.09 to 1746.89 |
| Idle share of the machines | 3 | 0.0528 | 0.0004 | 0.0524 | 0.0532 | 0.0517 to 0.0538 |
| Ramp-up time, game minutes from the cold start | 3 | 43.3 | 1.5 | 42 | 45 | 39.5 to 47.1 |
| Robot brains /s after the ramp-up | 3 | 0.9964 | 0.0004 | 0.9959 | 0.9968 | 0.9953 to 0.9974 |

One further run of this blueprint would fall between 0.9981 and 1.0038 /s with 95% confidence. Earlier builds have one run each; assuming that they spread as much as this one:

| Earlier build | Robot brains /s, one run | Compared with that range |
|---|---|---|
| [before the start-up fix (rebuild run)](../../../v2/measured/stage2/rebuild/run.md) | 0.9957 | below: the difference is larger than the start explains |

<!-- repeats:end -->

## What the tables say

- **Factory:** every run passes every gate, and the whole confidence interval of the mean lies above the gate of 0.995 /s. The target of 1.0 /s lies inside the interval, so the honest claim is "1.0 robot brains /s", not "more than 1.0".
- **Whole network:** the mean passes in every run. The lowest 10-window block misses 0.98 in every run and the interval lies fully below the gate, so the dip between measured minutes 20 and 31 (about 30 to 40 minutes after the cold start) belongs to the design and is not bad luck of one run. It is also a little deeper than the single published run showed (0.967 against 0.972). After the ramp-up the network makes slightly less than 1.0 /s: the interval ends below 1.0. The mean over the two hours is higher because the first 20 minutes run above 1.0 /s while the belts fill.
- **What causes the dip.** Measured in all three runs: in measured minutes 9 to 24 the machines of cp-advanced-circuit-board work at 0.95 of their need, and whenever one waits for items it misses bob-electronic-components. In the same minutes cp-processing-board, which uses the same component, runs at 1.05, and the component itself is made at 1.00. Processing units follow in minutes 25 to 32 with 0.97 to 0.99. Assumed, not measured: that the processing boards take exactly the parts the other boards miss.
- **Earlier builds.** They have one run each. The gain from the first factory build (0.9961) and from the previous whole network (0.9957) to the current ones is larger than the start state explains, if those builds spread as much as the current ones. The step from the first to the second regrouped factory is not.

## For the thesis

> Each final blueprint was built and started several times in the simulation, five different runs for the factory and three for the whole network, each measured over 120 game minutes. Because the simulation is deterministic, identical starts give identical results; the start state was therefore varied by delaying the start of the power plant by 0 to 13 game seconds. The reported spread is the sensitivity of the mean output to that start state. It is small: the sample standard deviation is about 0.1% of the output. The run, not the minute, is the statistical unit, and the confidence intervals use the t-distribution. The spread does not cover other sources of variation. All runs come from one computer, one game version and one set of mods; the delays were chosen, not drawn at random, so the intervals describe these starts rather than a random sample; with three and five runs the standard deviation itself is uncertain. The crude oil supply of the whole network was topped up by a script, and the environment is a simulation without breakdowns, operators or variable demand. The figures therefore support statements about the layout under ideal supply, not about a real plant.
