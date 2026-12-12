# Retest of lane packer 5, 4 + 4 fast inserters (2026-12-12)

Harness `v2/handover/pack5_harness.txt` (commit 55f8e02) in the v2 world, top left corner at (570, 412). Real game, speed 1. Warm-up 60 game s, then ten 60 s windows, 2,360 samples, counted as in [results.md](results.md).

## Result: FAIL

| Lane | Item | Need /s | Mean /s | Lowest window | Highest window | Gate |
|---|---|---|---|---|---|---|
| P | basic electronic components | 28.17 | 35.85 | 35.84 | 35.87 | pass |
| Q | electronic components | 28.17 | **23.42** | 23.39 | 23.43 | **fail** (-16.9%) |

With three Q inserters the same lane gave 25.14 /s. The fourth inserter made the Q lane slower by 1.73 /s, while the fourth P inserter raised the P lane from 30.73 to 35.85 /s.

## Waiting for room in the destination (share of samples)

Inserters listed from upstream (y = 0.5) to downstream (y = 3.5).

| y | P side | Q side |
|---|---|---|
| 0.5 | 19.4% | 22.4% |
| 1.5 | 19.3% | 33.7% |
| 2.5 | 24.8% | 75.3% |
| 3.5 | 60.9% | 85.3% |

Every other sample was `working`. So the two downstream Q inserters are mostly idle. Why the Q side fills up sooner than the P side is not established. Adding Q inserters in this layout does not help; the packer needs a different arrangement, not yet designed.

## Fidelity and notes

- 29 of 29 entities, 0 differences in positions, directions, inserter pickup and drop, and filters; 0 missing wires. The mod adds 2 hidden loader chests.
- The harness poles were too far from the plant's substations to wire directly, so one `bob-substation-4` was added at (567, 411) by script (test only).
- The pulse counter (one combinator) was removed after the run. The harness and the substation stay in the world.

Data: `pack5_retest.json`. Script: `pack5_retest.py`.
