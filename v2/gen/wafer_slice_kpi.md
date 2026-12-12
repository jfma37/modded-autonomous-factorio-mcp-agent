# Slice 3 KPI (silicon powder + silicon wafers, generated and validated)

Layout (`gen_wafer_slice.py`): all machines are bob-assembling-machine-6 (3x3). A pair block is 13 tiles wide and mirrors two machine columns around one silicon plate belt (x: 0 out belt, 1 inserter, 2-4 machines, 5 inserter, 6 plate belt, 7 inserter, 8-10 machines, 11 inserter, 12 out belt). Machines sit every 3 tiles, one fast inserter feeds plates in (0.7 plates/s per machine) and one fast inserter puts wafers (or powder) on the outer belt, alternating far and near lane. Poles at x = 5.5 every 12 rows. 5 wafer pairs of 2 x 11 machines (110 wafer machines) and 1 powder pair of 11 + 10 machines (21). Validators (collisions, power with bob-medium-electric-pole-4, connections and inserter capacity at 100% machine speed): 0 errors, 0 warnings; mutation tests: removed plate belt, removed output inserter and removed pole were caught.

| KPI | Built | Need at 1.0/s |
|---|---|---|
| Machines | 131 (110 wafer + 21 powder) | 129 (108 + 21; wafer count rounds up to fill whole columns) |
| Machine tiles | 1,179 | 1,161 |
| Bounding box | 78 x 33 = 2,574 tiles | strip model 2,859 |
| Belt tiles | 594 | |
| Inserters | 262 fast | |
| Poles | 18 | |
| Machine MW | 62.88 | 61.9 |
| Wafers out | 616.0 /s on 10 belts of 61.6 /s | 603.2 |
| Silicon powder out | 14.7 /s | 14.4 |
| Silicon plate in | 91.7 /s | 89.8 (75.4 for wafers + 14.4 for powder) |

Lane load on a wafer out belt: far lane 6 x 5.6 = 33.6 /s, near lane 5 x 5.6 = 28.0 /s, both under the 37.5 /s lane limit of an Ultimate belt (75 /s).
Bounding box over strip area: 0.90 (slice 1a 1.68, 1b 2.34, slice 2 1.44). Over the four built slices the factor is 1.32; this is what the floorplan now uses for the unbuilt blocks.
Open: plate distribution from the two wall belts to the six internal plate belts; the 10 wafer belts must be merged or split to the consumers (EC 4, IE 4, PE 2 belts in the floorplan); the validator reports a one-lane belt only as info, so lane loads were checked by hand; game import untested.

Validator note (2026-12-12): `connect.check` now warns when output inserters put more than 80% of a lane on a belt. Here the far lanes of the 10 wafer belts get 33.6 /s (90%), which is the 10 warnings in `wafer_slice_report.json`. The game test measured 615.0 /s of 616 (one machine at 87.5%), above the gate, so the slice stays as built; new slices keep lanes at or below 80%.
