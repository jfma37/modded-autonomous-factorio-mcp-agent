# Slice 1b KPI and slice 1 total (generated + validated)

1b layout: gilded column (cell A C G C G C + cell B C G C, direct insertion, gold plate by long inserter) + plain cable blocks (3 pair blocks of 8 + 1 half block of 4 copper-cable machines around shared copper belts; two lanes filled per output belt). Validators: collisions, power (bob-medium-electric-pole-4), connections + inserter capacity at 100% machine speed: 0 errors, 0 warnings.

| KPI | 1a tinned | 1b plain + gilded | Slice 1 total | Need at 1.0/s |
|---|---|---|---|---|
| Machines | 90 | 36 | 126 | 122 (83.4 cable + 34.3 tinned + 3 gilded, exact) |
| Machine tiles | 360 | 144 | 504 |  |
| Bounding box tiles² (sum of parts) | 2385 | 1224 | 3609 |  |
| Belt tiles | 1080 | 171 | 1251 |  |
| Inserters | 234 | 104 | 338 |  |
| Poles | 36 | 7 | 43 |  |
| Machine MW | 32.4 | 12.96 | 45.36 | 43.9 (122 x 0.36 MW) |

Cable made: 1a 864/s to tinned (need 822.4), 1b plain 448/s onto belts (need 440), gilded column 80/s made for 72/s need.
Gilded out 72.0/s (need 72), gold in 24.0/s (boundary 80/s total, rest feeds other recipes), copper plate in 696/s for the whole slice 1 (need 667 for cable).
Machine total 126 vs 122 exact: 4 spare because cable comes in whole cells (3:2 tinned, 3:2+2:1 gilded) and 4-machine plain columns.
Open: plain cable belts (7 of them, 64/s each) still have to be routed to their consumers; that is slice 5 and 7 geometry.
