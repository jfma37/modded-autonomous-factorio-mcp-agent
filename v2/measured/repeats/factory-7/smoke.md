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
- robot brains in the last 60 s: 43

| minute | demand MW | production MW | lowest boiler coal | brains | UPS | working | item short | fluid short | full output | no power | other |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 246.1 | 246.1 | 7 | 0 | 1667 | 3279 | 4306 | 0 | 251 | 0 | 0 |
| 2 | 368.0 | 368.0 | 7 | 0 | 1434 | 5132 | 1931 | 0 | 773 | 0 | 0 |
| 3 | 439.0 | 439.0 | 7 | 1 | 1363 | 6052 | 1108 | 0 | 676 | 0 | 0 |
| 4 | 456.8 | 456.8 | 7 | 16 | 1360 | 6327 | 880 | 0 | 629 | 0 | 0 |
| 5 | 448.9 | 448.9 | 7 | 27 | 1352 | 6223 | 896 | 0 | 717 | 0 | 0 |
| 6 | 438.0 | 438.0 | 7 | 28 | 1325 | 6095 | 782 | 0 | 959 | 0 | 0 |
| 7 | 445.2 | 445.2 | 7 | 31 | 1369 | 6242 | 604 | 0 | 990 | 0 | 0 |
| 8 | 458.7 | 458.7 | 7 | 38 | 1342 | 6461 | 468 | 0 | 907 | 0 | 0 |
| 9 | 467.4 | 467.4 | 7 | 41 | 1355 | 6565 | 388 | 0 | 883 | 0 | 0 |
| 10 | 463.7 | 463.7 | 7 | 43 | 1357 | 6503 | 352 | 0 | 981 | 0 | 0 |

Status columns are machine samples (1306 machines x 6 samples per minute).
