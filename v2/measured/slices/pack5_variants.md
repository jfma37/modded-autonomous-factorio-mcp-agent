# Lane packer 5: four variants for the electronic-components side (2026-12-12)

Harness `v2/handover/pack5_variants_harness.txt` (MD5 0420b664fa262863b7fb82209b4db211) in the v2 world, top left corner at (570, 431), below the packer 5 harness. Real game, speed 1. Warm-up 60 game s, then five 60 s windows, 1,099 samples, counted as in [results.md](results.md). P = basic electronic components (from the west), Q = electronic components (from the east). The belts flow south. Gate per lane: at least 28.17 /s on average.

## Result: no variant passes

| Variant | Change | P lane | P /s | Q lane | Q /s | Result |
|---|---|---|---|---|---|---|
| V1 | swap lanes (near-lane drops), 3 + 3 fast | west | **25.61** (-9.1%) | east | 30.73 | fail (P) |
| V2 | Q: 3 fast on every second row | east | 30.73 | west | **27.32** (-3.0%) | fail (Q) |
| V3 | Q: 2 express; P: 3 fast | east | 30.73 | west | **26.34** (-6.5%) | fail (Q) |
| V4 | Q drop [-1.3, 0], 3 + 3 fast | east | 30.73 | west | **25.61** (-9.1%) | fail (Q) |

Every window is within 0.03 /s of the mean. Earlier runs with the default drops: Q (west) 25.14 /s with three fast inserters on adjacent rows, 23.42 /s with four; P (east) 30.73 with three, 35.85 with four.

## Waiting for room in the destination (share of samples)

Rows from upstream to downstream; every other sample was `working`.

| Variant | Side | Waiting per inserter (row y: share) |
|---|---|---|
| V1 | P (west lane) | 2.5: 20.5%, 3.5: 28.4%, 4.5: 52.0% |
| V1 | Q (east lane) | 2.5: 19.7%, 3.5: 19.7%, 4.5: 19.4% |
| V2 | P (east lane) | 0.5: 19.3%, 1.5: 19.4%, 2.5: 18.7% |
| V2 | Q (west lane) | 0.5: 19.7%, 2.5: 19.9%, 4.5: 46.6% |
| V3 | P (east lane) | 2.5: 19.7%, 3.5: 19.7%, 4.5: 19.4% |
| V3 | Q (west lane) | 2.5: 41.7%, 3.5: 70.9% |
| V4 | P (east lane) | 2.5: 19.7%, 3.5: 19.7%, 4.5: 19.4% |
| V4 | Q (west lane) | 2.5: 20.5%, 3.5: 28.4%, 4.5: 52.0% |

## What this shows

- **The shortfall goes with the west lane, not with the item or the side the inserters stand on.** In V1, P on the west lane gets 25.61 /s, the same window by window as Q on the west lane in V4, and Q moved to the east lane gets the full 30.73 /s. So swapping lanes moves the problem to P.
- With three fast inserters on the west lane: spacing them on every second row gives the most (27.32 /s), the drop at -1.3 gives a little (25.61 against 25.14 earlier), two express inserters give 26.34 /s.
- Why the west lane takes less is not established.
- Not tested: V2's spacing combined with V4's drop, more than three spaced inserters, or a layout where both packed items are loaded from the side that fills the east lane.

## Fidelity and notes

- 100 of 100 entities, 0 differences in positions, directions, inserter pickup and drop, filters and loader types; 0 missing wires. The mod adds 8 hidden loader chests.
- All 7 harness poles were on the plant's network once built; nothing had to be added.
- The four pulse counters (combinators) were removed after the run. The harness stays in the world.

Data: `pack5_variants.json`. Script: `pack5_variants.py`.
