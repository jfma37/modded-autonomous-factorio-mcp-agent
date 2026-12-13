# Slice 1 (tinned copper cable) KPI, generated + validated

Layout: cell = C1 T1 C2 T2 C3 column (3 copper-cable + 2 tinned machines, cable by direct insertion); run = 3 cells; slice = 6 runs. Validators: tesi.validate (collisions), validate_power (bob-medium-electric-pole-4), connect.check (belts, lanes, inserter capacity at 100% machine speed): 0 errors, 0 warnings.

| KPI | 1 run | slice (6 runs) | Need at 1.0/s |
|---|---|---|---|
| Machines | 15 | 90 | 35 T + 52 C exact |
| of which tinned | 6 | 36 | 35 (34.27 exact) |
| Machine tiles | 60 | 360 |  |
| Bounding box tiles² | 360 | 2385 |  |
| Belt tiles | 180 | 1080 |  |
| Inserters | 39 | 234 |  |
| Poles (bob-medium-electric-pole-4) | 6 | 36 |  |
| Machine power MW | 5.4 | 32.4 |  |
| Tinned cable out /s | 144.0 | 864.0 | 822.4 |
| Copper plate in /s | 72.0 | 432.0 | (plain cable rows add more) |
| Tin plate in /s | 48.0 | 288.0 | 274.1 |

Per output belt: 72/s of 75 (96%), 36/s per lane; per copper belt 72/s of 75.
Footprint: machines are 15% of the bounding box (360 of 2,385 tiles); belts and inserter columns take the rest. Compaction is step 11.
Not in this slice: 32 plain copper-cable machines for the other cable consumers (gilded, basic components, ...). Wire connections between poles are made by the game on import, not in the JSON. Import into the game is not tested yet (step 7/8).
