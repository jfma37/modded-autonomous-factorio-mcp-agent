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
| 1 | 244.3 | 244.3 | 7 | 0 | 1648 | 3296 | 4329 | 0 | 211 | 0 | 0 |
| 2 | 370.4 | 370.4 | 7 | 0 | 1445 | 5149 | 1948 | 0 | 739 | 0 | 0 |
| 3 | 438.2 | 438.2 | 7 | 1 | 1324 | 6089 | 1093 | 0 | 654 | 0 | 0 |
| 4 | 456.6 | 456.6 | 7 | 16 | 1332 | 6336 | 885 | 0 | 615 | 0 | 0 |
| 5 | 449.1 | 449.1 | 7 | 27 | 1343 | 6203 | 876 | 0 | 757 | 0 | 0 |
| 6 | 438.2 | 438.2 | 7 | 28 | 1364 | 6117 | 771 | 0 | 948 | 0 | 0 |
| 7 | 445.0 | 445.0 | 7 | 31 | 1392 | 6230 | 587 | 0 | 1019 | 0 | 0 |
| 8 | 457.6 | 457.6 | 7 | 37 | 1372 | 6410 | 482 | 0 | 944 | 0 | 0 |
| 9 | 467.7 | 467.7 | 7 | 40 | 1359 | 6565 | 400 | 0 | 871 | 0 | 0 |
| 10 | 463.3 | 463.3 | 7 | 44 | 1373 | 6499 | 335 | 0 | 1002 | 0 | 0 |

Status columns are machine samples (1306 machines x 6 samples per minute).
