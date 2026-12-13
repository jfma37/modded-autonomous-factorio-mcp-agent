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
- robot brains in the last 60 s: 40

| minute | demand MW | production MW | lowest boiler coal | brains | UPS | working | item short | fluid short | full output | no power | other |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 221.8 | 221.8 | 7 | 0 | 1440 | 3050 | 4182 | 0 | 232 | 0 | 0 |
| 2 | 316.0 | 316.0 | 7 | 0 | 1423 | 4174 | 2396 | 0 | 894 | 0 | 0 |
| 3 | 275.8 | 275.8 | 7 | 0 | 1402 | 3651 | 1972 | 0 | 1841 | 0 | 0 |
| 4 | 233.2 | 233.2 | 7 | 3 | 1452 | 3134 | 1914 | 0 | 2416 | 0 | 0 |
| 5 | 239.2 | 239.2 | 7 | 4 | 1488 | 3378 | 1413 | 0 | 2673 | 0 | 0 |
| 6 | 349.9 | 349.9 | 7 | 14 | 1313 | 4981 | 744 | 0 | 1739 | 0 | 0 |
| 7 | 410.8 | 410.8 | 7 | 28 | 1232 | 5721 | 573 | 0 | 1170 | 0 | 0 |
| 8 | 376.4 | 376.4 | 7 | 39 | 1290 | 5244 | 709 | 0 | 1511 | 0 | 0 |
| 9 | 381.3 | 381.3 | 7 | 43 | 1259 | 5315 | 727 | 0 | 1422 | 0 | 0 |
| 10 | 374.7 | 374.7 | 7 | 40 | 1288 | 5222 | 742 | 0 | 1500 | 0 | 0 |

Status columns are machine samples (1,244 machines x 6 samples per minute).
