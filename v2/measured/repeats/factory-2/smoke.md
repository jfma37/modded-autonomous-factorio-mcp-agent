# Smoke test, 10 game minutes

Gate: **passed**

- one electric network: yes
- no machine in no_power: yes
- power below 805 MW: yes
- every fluid network filled after 5 min: yes
- no machine in other status: yes
- first robot brains delivered: yes

- boundary loaders with an empty belt in front at minute 5: 0 of 70
- first robot brain within 180 s of plant start
- robot brains in the last 60 s: 44

| minute | demand MW | production MW | lowest boiler coal | brains | UPS | working | item short | fluid short | full output | no power | other |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 245.8 | 245.8 | 7 | 0 | 1585 | 3279 | 4300 | 0 | 257 | 0 | 0 |
| 2 | 368.5 | 368.5 | 7 | 0 | 1387 | 5141 | 1931 | 0 | 764 | 0 | 0 |
| 3 | 438.8 | 438.8 | 7 | 1 | 1299 | 6055 | 1096 | 0 | 685 | 0 | 0 |
| 4 | 457.3 | 457.3 | 7 | 16 | 1250 | 6322 | 889 | 0 | 625 | 0 | 0 |
| 5 | 448.7 | 448.7 | 7 | 27 | 1293 | 6224 | 891 | 0 | 721 | 0 | 0 |
| 6 | 438.6 | 438.6 | 7 | 28 | 1284 | 6095 | 783 | 0 | 958 | 0 | 0 |
| 7 | 445.0 | 445.0 | 7 | 31 | 1269 | 6204 | 606 | 0 | 1026 | 0 | 0 |
| 8 | 459.0 | 459.0 | 7 | 37 | 1322 | 6479 | 451 | 0 | 906 | 0 | 0 |
| 9 | 467.6 | 467.6 | 7 | 41 | 1245 | 6552 | 396 | 0 | 888 | 0 | 0 |
| 10 | 461.8 | 461.8 | 7 | 44 | 1312 | 6482 | 361 | 0 | 993 | 0 | 0 |

Status columns are machine samples (1306 machines x 6 samples per minute).
