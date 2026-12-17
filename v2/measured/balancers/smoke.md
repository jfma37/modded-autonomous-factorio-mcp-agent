# Smoke test, 10 game minutes

Gate: **passed**

- one electric network: yes
- no machine in no_power: yes
- power below 805 MW: yes
- every fluid network filled after 5 min: yes
- no machine in other status: yes
- first robot brains delivered: yes

- boundary loaders with an empty belt in front at minute 5: 0 of 70
- first robot brain within 240 s of plant start
- robot brains in the last 60 s: 51

| minute | demand MW | production MW | lowest boiler coal | brains | UPS | working | item short | fluid short | full output | no power | other |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 235.4 | 235.4 | 7 | 0 | 1582 | 3227 | 4410 | 0 | 199 | 0 | 0 |
| 2 | 365.6 | 365.6 | 7 | 0 | 1332 | 5007 | 1974 | 0 | 855 | 0 | 0 |
| 3 | 444.2 | 444.2 | 7 | 0 | 1275 | 6186 | 1024 | 0 | 626 | 0 | 0 |
| 4 | 460.2 | 460.2 | 7 | 12 | 1304 | 6413 | 819 | 0 | 604 | 0 | 0 |
| 5 | 446.3 | 446.3 | 7 | 23 | 1306 | 6150 | 903 | 0 | 783 | 0 | 0 |
| 6 | 437.9 | 437.9 | 7 | 23 | 1203 | 6097 | 804 | 0 | 935 | 0 | 0 |
| 7 | 439.8 | 439.8 | 7 | 25 | 1306 | 6108 | 624 | 0 | 1104 | 0 | 0 |
| 8 | 452.1 | 452.1 | 7 | 30 | 1343 | 6364 | 456 | 0 | 1016 | 0 | 0 |
| 9 | 455.8 | 455.8 | 7 | 37 | 1369 | 6396 | 387 | 0 | 1053 | 0 | 0 |
| 10 | 460.2 | 460.2 | 7 | 51 | 1385 | 6466 | 375 | 0 | 995 | 0 | 0 |

Status columns are machine samples (1306 machines x 6 samples per minute).
