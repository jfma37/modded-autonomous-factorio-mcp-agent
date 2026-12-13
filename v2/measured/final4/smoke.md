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
- robot brains in the last 60 s: 40

| minute | demand MW | production MW | lowest boiler coal | brains | UPS | working | item short | fluid short | full output | no power | other |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 225.3 | 225.3 | 7 | 0 | 1600 | 3057 | 4580 | 0 | 199 | 0 | 0 |
| 2 | 355.9 | 355.9 | 7 | 0 | 1460 | 4874 | 2214 | 0 | 748 | 0 | 0 |
| 3 | 407.4 | 407.4 | 7 | 0 | 1371 | 5596 | 1245 | 0 | 995 | 0 | 0 |
| 4 | 415.2 | 415.2 | 7 | 15 | 1396 | 5800 | 922 | 0 | 1114 | 0 | 0 |
| 5 | 434.0 | 434.0 | 7 | 31 | 1376 | 6035 | 786 | 0 | 1015 | 0 | 0 |
| 6 | 460.5 | 460.5 | 7 | 35 | 1351 | 6440 | 634 | 0 | 762 | 0 | 0 |
| 7 | 469.9 | 469.9 | 7 | 37 | 1345 | 6547 | 573 | 0 | 716 | 0 | 0 |
| 8 | 451.0 | 451.0 | 7 | 37 | 1364 | 6260 | 586 | 0 | 990 | 0 | 0 |
| 9 | 456.9 | 456.9 | 7 | 41 | 1353 | 6393 | 480 | 0 | 963 | 0 | 0 |
| 10 | 453.1 | 453.1 | 7 | 40 | 1369 | 6315 | 418 | 0 | 1103 | 0 | 0 |

Status columns are machine samples (1306 machines x 6 samples per minute).
