# Smoke test, 10 game minutes

Gate: **passed**

- one electric network: yes
- no machine in no_power: yes
- power below 805 MW: yes
- every fluid network filled after 5 min: yes
- no machine in other status: yes
- first robot brains delivered: yes

- boundary loaders with an empty belt in front at minute 5: 0 of 72
- first robot brain within 240 s of plant start
- robot brains in the last 60 s: 47

| minute | demand MW | production MW | lowest boiler coal | brains | UPS | working | item short | fluid short | full output | no power | other |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 235.2 | 235.2 | 7 | 0 | 1451 | 3202 | 4608 | 0 | 212 | 0 | 0 |
| 2 | 375.5 | 375.5 | 7 | 0 | 1470 | 5177 | 2047 | 0 | 798 | 0 | 0 |
| 3 | 454.3 | 454.3 | 7 | 0 | 1363 | 6338 | 1006 | 0 | 678 | 0 | 0 |
| 4 | 472.6 | 472.6 | 7 | 17 | 1348 | 6569 | 850 | 0 | 603 | 0 | 0 |
| 5 | 475.0 | 475.0 | 7 | 33 | 1386 | 6583 | 829 | 0 | 610 | 0 | 0 |
| 6 | 461.6 | 461.6 | 7 | 36 | 1395 | 6461 | 809 | 0 | 752 | 0 | 0 |
| 7 | 471.2 | 471.2 | 7 | 34 | 1356 | 6620 | 604 | 0 | 798 | 0 | 0 |
| 8 | 493.9 | 493.9 | 7 | 38 | 1309 | 6925 | 403 | 0 | 694 | 0 | 0 |
| 9 | 501.3 | 501.3 | 7 | 46 | 1327 | 7027 | 354 | 0 | 641 | 0 | 0 |
| 10 | 503.5 | 503.5 | 7 | 47 | 1368 | 7101 | 321 | 0 | 600 | 0 | 0 |

Status columns are machine samples (1337 machines x 6 samples per minute).
