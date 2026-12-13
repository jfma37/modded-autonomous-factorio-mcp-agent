# Smoke test, 10 game minutes

Gate: **passed**

- one electric network: yes
- no machine in no_power: yes
- power below 805 MW: yes
- every fluid network filled after 5 min: yes
- no machine in other status: yes
- first robot brains delivered: yes

- boundary loaders with an empty belt in front at minute 5: 0 of 68
- first robot brain within 240 s of plant start
- robot brains in the last 60 s: 38

| minute | demand MW | production MW | lowest boiler coal | brains | UPS | working | item short | fluid short | full output | no power | other |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 221.5 | 221.5 | 7 | 0 | 1453 | 3028 | 4259 | 0 | 177 | 0 | 0 |
| 2 | 350.4 | 350.4 | 7 | 0 | 1292 | 4742 | 2091 | 0 | 631 | 0 | 0 |
| 3 | 356.8 | 356.8 | 7 | 0 | 1276 | 4902 | 1364 | 0 | 1198 | 0 | 0 |
| 4 | 362.4 | 362.4 | 7 | 15 | 1323 | 4972 | 1063 | 0 | 1429 | 0 | 0 |
| 5 | 364.5 | 364.5 | 7 | 22 | 1302 | 5074 | 856 | 0 | 1534 | 0 | 0 |
| 6 | 408.2 | 408.2 | 7 | 17 | 1265 | 5782 | 391 | 0 | 1291 | 0 | 0 |
| 7 | 472.6 | 472.6 | 7 | 42 | 1194 | 6693 | 148 | 0 | 623 | 0 | 0 |
| 8 | 496.4 | 496.4 | 7 | 46 | 1159 | 6949 | 150 | 0 | 365 | 0 | 0 |
| 9 | 474.9 | 474.9 | 7 | 48 | 1158 | 6606 | 322 | 0 | 536 | 0 | 0 |
| 10 | 462.2 | 462.2 | 7 | 38 | 1153 | 6466 | 320 | 0 | 678 | 0 | 0 |

Status columns are machine samples (1,244 machines x 6 samples per minute).
