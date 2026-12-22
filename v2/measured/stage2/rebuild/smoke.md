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
| creative-mod_infinite-bob-bauxite-ore | 4 | 15.99 | - | - |
| creative-mod_infinite-bob-gold-ore | 4 | 16.21 | - | - |
| creative-mod_infinite-bob-quartz | 6 | 18.85 | - | - |
| creative-mod_infinite-bob-rutile-ore | 2 | 15.3 | - | - |
| creative-mod_infinite-bob-silver-ore | 2 | 28.69 | - | - |
| creative-mod_infinite-bob-tin-ore | 20 | 20.94 | - | - |
| creative-mod_infinite-coal | 22 | 22.56 | - | - |
| creative-mod_infinite-copper-ore | 30 | 24.68 | - | - |
| creative-mod_infinite-iron-ore | 6 | 21.92 | - | - |
| creative-mod_infinite-stone | 6 | 20.88 | - | - |

## Power and coal

| minute | demand MW | production MW | coal sum / lowest per plant | brains |
|---|---|---|---|---|
| 1 | 612 | 612 | 20837 / 129; 12501 / 129; 4165 / 132 | 0 |
| 2 | 947 | 947 | 12938 / 70; 7772 / 70; 2606 / 76 | 0 |
| 3 | 1091 | 1091 | 3899 / 7; 2354 / 7; 809 / 12 | 0 |
| 4 | 1187 | 1187 | 1465 / 7; 876 / 7; 287 / 7 | 0 |
| 5 | 1132 | 1132 | 1454 / 7; 878 / 7; 302 / 8 | 0 |
| 6 | 1079 | 1079 | 1749 / 7; 1047 / 7; 345 / 7 | 2 |
| 7 | 1172 | 1172 | 1530 / 7; 921 / 7; 312 / 8 | 5 |
| 8 | 1411 | 1411 | 1434 / 7; 858 / 7; 282 / 7 | 8 |
| 9 | 1592 | 1592 | 1350 / 7; 812 / 7; 274 / 7 | 25 |
| 10 | 1629 | 1629 | 1760 / 7; 1054 / 7; 348 / 7 | 49 |

## Dry fluid inputs at minute 5: 0 of 1075

Not counted: 6 idle void pumps behind an overflow valve.

