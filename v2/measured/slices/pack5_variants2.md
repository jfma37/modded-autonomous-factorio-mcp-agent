# Lane packer 5, second round: four Q-side arrangements and a west-lane diagnostic (2026-12-12)

Harness `v2/handover/pack5_variants2_harness.txt` (MD5 e32e145d9c7c11cac4ac9210ca6f8083) in the v2 world, top left corner at (520, 431), 50 tiles west of the first variants harness. Real game, speed 1. Warm-up 60 game s, then five 60 s windows, 1,099 samples, as in [pack5_variants.md](pack5_variants.md). P as built (3 adjacent fast inserters, east lane), Q on the west lane, belts flow south. Gate per lane: at least 28.17 /s on average.

## Result: no arrangement passes

| Variant | Q inserters | P /s (east) | Q /s (west) | Result |
|---|---|---|---|---|
| W1 | 4 fast, every second row | 30.73 | 26.34 (-6.5%) | fail |
| W2 | 3 fast, every third row | 30.73 | 25.61 (-9.1%) | fail |
| W3 | 3 express, every second row | 30.74 | 26.34 (-6.5%) | fail |
| W4 | as W1, drop [-1.3, 0] | 30.73 | 26.34 (-6.5%) | fail |

The best west-lane result of both rounds stays V2 (3 fast on every second row): 27.32 /s.

## Waiting for room in the destination (share of samples)

| Variant | Q inserters, upstream to downstream (row y: share) | P inserters |
|---|---|---|
| W1 | 0.5: 19.9%, 2.5: 20.2%, 4.5: 53.8%, 6.5: 100% | 19.3 to 26.4% |
| W2 | 0.5: 19.6%, 3.5: 19.5%, 6.5: 60.0% | 19.3 to 26.4% |
| W3 | 2.5: 36.8%, 4.5: 75.1%, 6.5: 100% | 19.7 to 24.6% |
| W4 | 0.5: 19.9%, 2.5: 20.2%, 4.5: 53.8%, 6.5: 100% | 19.3 to 26.4% |

## Diagnostic: the west lane backs up from downstream

30 game s, 451 samples, the last two packed-belt tiles before the sink loader. Speed is per item, as a share of the belt speed.

| Belt | Tile | Lane | Items on the tile, mean (min to max) | Speed |
|---|---|---|---|---|
| round 1 V2 | second last | east | 3.27 (1 to 4) | 100% |
| round 1 V2 | second last | west | 3.45 (1 to 4) | 75% |
| round 1 V2 | last | east | 3.27 (1 to 4) | 100% |
| round 1 V2 | last | west | 3.85 (2 to 4) | 73% |
| W1 | second last | east | 3.24 (1 to 4) | 100% |
| W1 | second last | west | 4.00 (4 to 4) | 66% |
| W1 | last | east | 3.29 (1 to 4) | 100% |
| W1 | last | west | 3.99 (3 to 4) | 67% |

- The east lane runs at full speed. The west lane is nearly or completely full and crawls (never fully stopped). So on the west lane the limit is downstream of the inserters, at the sink end: the inserters wait because the lane is backed up, not because their drop points are badly placed.
- **This puts the test rig in doubt.** Every run of this packer used the same kind of sink (mdrn loader into a void chest). The Q "shortfall" may be that sink draining the west lane slowly, not a fault of the packer. In the real factory the packed belt does not end in this loader.
- Not established: why the sink takes the west lane more slowly, and why the rate then differs between arrangements (25.61, 26.34, 27.32 /s).
- Suggested next test (not run): the same packer with a different sink, for example a longer belt ending in two sinks or the real consumers, or the loader turned or moved.

## Fidelity and notes

- 142 of 142 entities, 0 differences in positions, directions, inserter pickup and drop, filters and loader types; 0 missing wires. The mod adds 8 hidden loader chests.
- The harness was out of wire reach of the plant's network, so one `bob-medium-electric-pole-4` was added by script at (559.5, 435.5) (test only).
- The pulse counters were removed after the run. Both variant harnesses stay in the world.

Data: `pack5_variants2.json`. Scripts: `pack5_variants2.py`, `pack5_lane_diag.py`.
