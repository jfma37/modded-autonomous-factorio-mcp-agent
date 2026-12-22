# Stage 2 smoke test, 10 game minutes

Gate: **passed**

- one electric network: yes
- no machine in no_power after minute 3: yes
- power below 2430 MW: yes
- every fluid network filled after 5 min: yes
- no machine in other status: yes
- first robot brains delivered: yes

## Ore, last minute (items/s per drill, one lane = 37.5)

| ore | drills | mean | min | max |
|---|---|---|---|---|
| creative-mod_infinite-bob-bauxite-ore | 4 | 15.04 | - | - |
| creative-mod_infinite-bob-gold-ore | 4 | 16.11 | - | - |
| creative-mod_infinite-bob-quartz | 6 | 18.87 | - | - |
| creative-mod_infinite-bob-rutile-ore | 2 | 15.93 | - | - |
| creative-mod_infinite-bob-silver-ore | 2 | 28.64 | - | - |
| creative-mod_infinite-bob-tin-ore | 20 | 19.86 | - | - |
| creative-mod_infinite-coal | 22 | 21.74 | - | - |
| creative-mod_infinite-copper-ore | 30 | 22.15 | - | - |
| creative-mod_infinite-iron-ore | 6 | 19.31 | - | - |
| creative-mod_infinite-stone | 6 | 20.89 | - | - |

## Power and coal

| minute | demand MW | production MW | coal sum / lowest per plant | brains |
|---|---|---|---|---|
| 1 | 622 | 622 | 20762 / 129; 12456 / 129; 4150 / 131 | 0 |
| 2 | 954 | 954 | 12791 / 69; 7684 / 69; 2577 / 75 | 0 |
| 3 | 1102 | 1102 | 3716 / 8; 2241 / 8; 766 / 11 | 0 |
| 4 | 1166 | 1166 | 1472 / 8; 884 / 8; 296 / 8 | 0 |
| 5 | 1130 | 1130 | 1459 / 8; 879 / 8; 299 / 8 | 0 |
| 6 | 1037 | 1037 | 1618 / 7; 973 / 7; 328 / 7 | 1 |
| 7 | 1142 | 1142 | 1656 / 8; 990 / 8; 324 / 8 | 2 |
| 8 | 1324 | 1324 | 1578 / 7; 948 / 7; 318 / 7 | 4 |
| 9 | 1530 | 1530 | 1564 / 7; 934 / 7; 304 / 8 | 16 |
| 10 | 1584 | 1584 | 1479 / 7; 888 / 7; 297 / 7 | 33 |

## Dry fluid inputs at minute 5: 0 of 1079

Not counted: 6 idle void pumps behind an overflow valve.

