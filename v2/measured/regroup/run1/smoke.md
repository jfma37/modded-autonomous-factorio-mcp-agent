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
- robot brains in the last 60 s: 41

| minute | demand MW | production MW | lowest boiler coal | brains | UPS | working | item short | fluid short | full output | no power | other |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 233.5 | 233.5 | 7 | 0 | 1443 | 3189 | 4448 | 0 | 199 | 0 | 0 |
| 2 | 379.9 | 379.9 | 7 | 0 | 1308 | 5279 | 1928 | 0 | 629 | 0 | 0 |
| 3 | 434.7 | 434.7 | 7 | 1 | 1179 | 6051 | 1096 | 0 | 689 | 0 | 0 |
| 4 | 456.3 | 456.3 | 7 | 15 | 1005 | 6321 | 883 | 0 | 632 | 0 | 0 |
| 5 | 447.1 | 447.1 | 7 | 27 | 998 | 6166 | 901 | 0 | 769 | 0 | 0 |
| 6 | 434.2 | 434.2 | 7 | 29 | 1020 | 6022 | 797 | 0 | 1017 | 0 | 0 |
| 7 | 439.9 | 439.9 | 7 | 29 | 965 | 6174 | 611 | 0 | 1051 | 0 | 0 |
| 8 | 452.0 | 452.0 | 7 | 34 | 1166 | 6329 | 514 | 0 | 993 | 0 | 0 |
| 9 | 462.1 | 462.1 | 7 | 41 | 1140 | 6449 | 426 | 0 | 961 | 0 | 0 |
| 10 | 455.2 | 455.2 | 7 | 41 | 1204 | 6338 | 358 | 0 | 1140 | 0 | 0 |

Status columns are machine samples (1306 machines x 6 samples per minute).
