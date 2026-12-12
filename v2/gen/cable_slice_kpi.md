# Slice 1 (tinned copper cable) KPI, generated + validated

Layout: cell = C1 T1 C2 T2 C3 column (3 copper-cable + 2 tinned machines, cable by direct insertion); run = 2 cells; slice = 9 runs. Validators: tesi.validate (collisions), validate_power + validate_wires (bob-medium-electric-pole-4, copper wires stored in the blueprint), connect.check (belts, lanes, inserter capacity at 100% machine speed, lane load from output inserters): 0 errors, 0 warnings.

| KPI | 1 run | slice (9 runs) | Need at 1.0/s |
|---|---|---|---|
| Machines | 10 | 90 | 35 T + 52 C exact |
| of which tinned | 4 | 36 | 35 (34.27 exact) |
| Machine tiles | 40 | 360 |  |
| Bounding box tiles² | 240 | 2,400 |  |
| Belt tiles | 120 | 1,080 |  |
| Inserters | 26 | 234 |  |
| Poles (bob-medium-electric-pole-4) | 4 | 36 |  |
| Machine power MW | 3.6 | 32.4 |  |
| Tinned cable out /s | 96.0 | 864.0 | 822.4 |
| Copper plate in /s | 48.0 | 432.0 | (plain cable rows add more) |
| Tin plate in /s | 32.0 | 288.0 | 274.1 |

Per output belt: 48/s of 75 (64%), 24/s per lane; per copper belt 48/s of 75. Changed 2026-12-12 from 6 runs x 3 cells (2,385 tiles), which put 72/s on each output belt = 36/s per lane (96%): the slice 3 game test showed that the last inserters on a lane above ~90% wait for gaps, and the validator now warns above 80%. Same machines, belts and inserters; 18 output belts instead of 12.
Footprint: machines are 15% of the bounding box (360 of 2,400 tiles); belts and inserter columns take the rest.
Not in this slice: the plain copper-cable machines for the other cable consumers (slice 1b). Game test: harness `cable_slice_slice_harness.txt` (plan `v2/plan/slices-game-test.md`).
