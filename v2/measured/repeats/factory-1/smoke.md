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
- robot brains in the last 60 s: 42

| minute | demand MW | production MW | lowest boiler coal | brains | UPS | working | item short | fluid short | full output | no power | other |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 234.4 | 234.4 | 7 | 0 | 1500 | 3204 | 4433 | 0 | 199 | 0 | 0 |
| 2 | 375.3 | 375.3 | 7 | 0 | 1351 | 5222 | 1931 | 0 | 683 | 0 | 0 |
| 3 | 440.6 | 440.6 | 7 | 1 | 1280 | 6094 | 1103 | 0 | 639 | 0 | 0 |
| 4 | 456.8 | 456.8 | 7 | 16 | 1292 | 6353 | 883 | 0 | 600 | 0 | 0 |
| 5 | 447.8 | 447.8 | 7 | 26 | 1302 | 6209 | 897 | 0 | 730 | 0 | 0 |
| 6 | 438.7 | 438.7 | 7 | 29 | 1261 | 6091 | 789 | 0 | 956 | 0 | 0 |
| 7 | 445.6 | 445.6 | 7 | 31 | 1203 | 6221 | 603 | 0 | 1012 | 0 | 0 |
| 8 | 460.5 | 460.5 | 7 | 36 | 1281 | 6473 | 437 | 0 | 926 | 0 | 0 |
| 9 | 467.7 | 467.7 | 7 | 42 | 1275 | 6528 | 389 | 0 | 919 | 0 | 0 |
| 10 | 463.1 | 463.1 | 7 | 42 | 1306 | 6502 | 330 | 0 | 1004 | 0 | 0 |

Status columns are machine samples (1306 machines x 6 samples per minute).
