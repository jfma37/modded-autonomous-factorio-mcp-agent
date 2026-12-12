# Slice 2 KPI (solder alloy + solder, generated and validated)

Layout (`gen_solder_slice.py`): one column = 5 alloy furnaces (bob-electric-chemical-mixing-furnace-2, 3x3) and 4 solder machines (bob-electronics-machine-3, 2x2) stacked F S F S F S F S F, alloy by direct insertion (one fast inserter above and one below every solder machine). A pair block mirrors two columns around two shared input belts (tin, copper+silver); resin comes on one belt per column, solder leaves on the outer-most belt of each column (alternating far/near lane, 40 /s on one belt). 4 pair blocks. Validators (collisions, power with bob-medium-electric-pole-4, connections and inserter capacity at 100% machine speed): 0 errors, 0 warnings; seven seeded defects (missing inserter, missing belt, flipped inserter, missing poles, reversed belt) were all caught.

| KPI | Built | Need at 1.0/s |
|---|---|---|
| Machines | 72 (40 furnaces + 32 solder) | 71 (39.3 + 30.9 exact, 40 + 31 whole) |
| Machine tiles | 488 | 484 |
| Bounding box | 64 x 31 = 1,984 tiles | strip model 1,380 |
| Belt tiles | 744 | |
| Inserters | 208 (136 fast + 72 long-fast, the long ones for solder out and copper+silver) | |
| Poles | 24 | |
| Machine MW | 23.52 | 23.2 |
| Alloy made / used | 251.4 / 256 per s at 100% | 247.2 |
| Solder out | 314.3 /s (alloy-limited) | 309 |
| Inputs | tin 205.7, copper 22.9, silver 22.9, resin 62.9 per s | 202.3, 22.5, 22.5, 61.8 |

Bounding box over strip area: 1.44 (slice 1a 1.68, slice 1b 2.34). Together with the cable slices the built/strip factor is 1.68.
Open: eight solder belts at about 39 /s each leave the slice (the floorplan needs 5 belts of 62 /s), so a merge step is needed at the block edge; furnaces share their alloy between two neighbours, so the real split depends on inserter timing (a column's 5 furnaces make 31.4 alloy/s for 4 solder machines that can use 32, so the solder machines average 98%); game import still untested.
