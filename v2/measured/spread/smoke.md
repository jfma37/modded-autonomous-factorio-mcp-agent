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
| 1 | 232.1 | 232.1 | 7 | 0 | 1513 | 3162 | 4475 | 0 | 199 | 0 | 0 |
| 2 | 359.1 | 359.1 | 7 | 0 | 1489 | 4921 | 2073 | 0 | 842 | 0 | 0 |
| 3 | 414.6 | 414.6 | 7 | 1 | 1370 | 5712 | 1196 | 0 | 928 | 0 | 0 |
| 4 | 415.4 | 415.4 | 7 | 14 | 1373 | 5796 | 964 | 0 | 1076 | 0 | 0 |
| 5 | 451.4 | 451.4 | 7 | 26 | 1372 | 6302 | 784 | 0 | 750 | 0 | 0 |
| 6 | 464.1 | 464.1 | 7 | 34 | 1263 | 6482 | 635 | 0 | 719 | 0 | 0 |
| 7 | 467.8 | 467.8 | 7 | 31 | 1257 | 6547 | 513 | 0 | 776 | 0 | 0 |
| 8 | 463.8 | 463.8 | 7 | 37 | 1300 | 6514 | 488 | 0 | 834 | 0 | 0 |
| 9 | 466.3 | 466.3 | 7 | 43 | 1232 | 6559 | 452 | 0 | 825 | 0 | 0 |
| 10 | 472.9 | 472.9 | 7 | 43 | 1200 | 6627 | 383 | 0 | 826 | 0 | 0 |

Status columns are machine samples (1306 machines x 6 samples per minute).
