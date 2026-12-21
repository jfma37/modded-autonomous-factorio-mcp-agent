# Experiment: does the factory reach 1.05 /s with real spare machines? (2026-12-18)

Tests the hypothesis in [`../../plan/gap-1.0-vs-1.05.md`](../../plan/gap-1.0-vs-1.05.md): the chain from circuit board to robot brain has 0 to 1% machine spare over the 1.05 /s design rate, so it settles at about 1.0 /s.

**Only machine counts change.** Layout code, router settings and every hand-over rule are the same as the tested balancer build on `main`. The tested build (`v2/assembly/final.*`) stays as it is until the run decides.

## What changed (`generators.patch`, +31 machines, 1,306 to 1,337)

| Recipe | Machines | Spare over 1.05 /s design |
|---|---|---|
| processing-unit | 21 to 22 | 0% to 4.8% |
| cp-advanced-circuit-board | 84 to 87 | 0% to 3.6% |
| bob-circuit-board | 84 to 87 | 0% to 3.6% |
| cp-processing-board | 42 to 44 | 0% to 4.8% |
| bob-superior-circuit-board | 42 to 44 | 0% to 4.8% |
| bob-glass | 21 to 22 | 0% to 4.8% |
| bob-tinned-copper-cable | 36 to 38 | 0.06% to 5.6% |
| bob-electronic-components | 114 to 118 | 0.06% to 3.6% |
| copper-cable | 88 to 91 | 0.49% to 3.9% |
| carbon | 24 to 25 | 0.67% to 4.9% |
| bob-basic-electronic-components | 96 to 99 | 0.69% to 3.8% |
| bob-silicon-wafer | 114 to 117 | 0.80% to 3.5% |
| bob-integrated-electronics | 89 to 91 | 0.91% to 3.2% |
| advanced-circuit | 51 to 52 | 1.19% to 3.2% |

The pair blocks become longer columns, except for basic electronic components (8 pair blocks of 6 + 6 plus a new 2 + 1 block, because 7-machine columns go over the belt and inserter limits). The cable slice gets a 10th run with one cell (3 copper cable + 2 tinned). The wafer slice goes from 10,10;10,10;10,10;9,9;9,9;9,9 to 10,10;10,10;10,10;10,10;10,9;9,9.

## Build (offline, 0 errors)

`final.json` / `final.txt` (md5 18420fd8124270dd978fe3a53d7b4ddd): 341 x 400 = 136,400 tiles (+1.1% against 339 x 398), 53,313 entities, 0 validate, connect, pairing, wire and power errors, 437 connect warnings (443 before). KPI: `final_kpi.md`.

Routing note: with `--side-gap 3` the belt router left 1 to 4 tiles over-used (adjacent distributor outputs crossing at their first tile) in 4 tries. `--side-gap 4 --channel 10` routed cleanly. Rebuild: apply the patch, run the slice generators and `gen_handover.py`, then `assemble.py --channel 10 --side-gap 4` (about 7 min with a filled `FLUID_CACHE`).

## Game run (needs Joseph's typed go)

Same procedure as balancer factory run 2 (`v2/measured/balancers/run2/`, scripts there):
1. Save as `factorio-testworld-v2-before-gap-105`.
2. In a worktree of this branch, copy `final.txt` and `final_kpi.json` from this folder over `v2/assembly/`, then run `python3 v2/tools/blueprint_json.py v2/assembly/final.txt` (the measurement scripts read `final.json`).
3. Clear, import, fidelity, plant start, smoke test, warm-up, then 120 windows of 60 s, as in `final-assembly-setup.md`.
4. Results go to `v2/measured/gap105/`. Save as `factorio-testworld-v2-gap-105`.

How to read it: if output rises towards 1.05 /s and the starvation share of processing unit, cp advanced circuit board, advanced circuit and advanced processing unit falls, the hypothesis holds. If it stays at about 1.0 /s, the cap is in distribution, and the next step is a per-machine status trace on that branch.
