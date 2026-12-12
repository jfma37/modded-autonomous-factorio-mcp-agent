# Lane packer 5, round 3: the sink (2026-12-12)

Harness `v2/handover/pack5_variants3_harness.txt` (MD5 0460c2792b1f5c31d0ea1803ae950f15) in the v2 world, top left corner at (520, 446), below the round 2 harness. Real game, speed 1. Warm-up 60 game s, then five 60 s windows, as in [pack5_variants.md](pack5_variants.md). P = basic electronic components (east lane), Q = electronic components (west lane), counted on the last packed-belt tile above the splitter. Gate per lane: at least 28.17 /s on average.

## Result: packer 5 passes. The earlier failure was the test sink

| Packer | Inserters | Sinks | P /s | Q /s | Both lanes | Sink 1 total | Sink 2 total | Result |
|---|---|---|---|---|---|---|---|---|
| S1 | 3 + 3 fast (as first built) | 2 (splitter) | 30.73 | 30.73 | 61.45 | 30.73 | 30.73 | **pass** |
| S2 | 4 + 4 fast | 2 (splitter) | 35.85 | 35.85 | 71.70 | 35.86 | 35.86 | **pass** |
| S3 (control) | 3 + 3 fast | 1 | 30.73 | **25.61** | 56.33 | | | fail (Q) |

Each sink gets half of each lane. S3 reproduces the earlier failure with the same inserters as S1.

## Waiting for room in the destination (share of samples)

| Packer | P, upstream to downstream | Q, upstream to downstream |
|---|---|---|
| S1 | 19.4, 19.7, 19.6% | 19.4, 19.7, 19.6% |
| S2 | 19.2, 19.3, 24.3, 61.0% | 19.2, 19.3, 24.3, 61.0% |
| S3 | 19.4, 19.7, 19.6% | 19.4, 26.8, 52.5% |

## Last two packed-belt tiles (30 game s)

Items on the tile as mean (min to max), then speed as a share of belt speed.

| Packer | Tile | East lane | West lane |
|---|---|---|---|
| S1 | second last | 2.90 (1 to 4), 100% | 2.90 (1 to 4), 100% |
| S1 | last | 3.29 (1 to 4), 100% | 3.29 (1 to 4), 100% |
| S2 | second last | 3.72 (2 to 5), 99% | 3.72 (2 to 5), 99% |
| S2 | last | 3.83 (2 to 4), 100% | 3.83 (2 to 4), 100% |
| S3 | second last | 2.90 (1 to 4), 100% | 3.42 (0 to 5), 71% |
| S3 | last | 3.29 (1 to 4), 100% | 3.81 (0 to 4), 68% |

## What this shows

- With two sinks both lanes run freely and are equal. The same packer with one sink backs up on the west lane.
- One `mdrn-ultimate-loader` + void chest took 56 to 59 /s from one belt in every packer run, and the west lane got what was left.
- So the failures in `results.md`, `pack5_retest.md`, `pack5_variants.md` and `pack5_variants2.md` were a limit of the test rig, not of the packer. No packer change is needed: the first build (3 + 3) passes.
- Not established: why the loader takes less than the belt can carry (75 /s). Any place in the factory that feeds one belt carrying more than about 56 /s into a single loader of this kind would hit the same limit.

## Fidelity and notes

- 86 of 86 entities, 0 differences in positions, directions, inserter pickup and drop, filters and loader types; 0 missing wires. The mod adds 6 hidden loader chests.
- All 5 harness poles were on the plant's network once built; nothing had to be added.
- The seven pulse counters were removed after the run. The harness stays in the world.

Data: `pack5_variants3.json`. Script: `pack5_variants3.py`.
