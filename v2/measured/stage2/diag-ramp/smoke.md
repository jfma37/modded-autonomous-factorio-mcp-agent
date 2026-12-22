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
| creative-mod_infinite-bob-bauxite-ore | 4 | 16.02 | - | - |
| creative-mod_infinite-bob-gold-ore | 4 | 16.52 | - | - |
| creative-mod_infinite-bob-quartz | 6 | 18.84 | - | - |
| creative-mod_infinite-bob-rutile-ore | 2 | 15.72 | - | - |
| creative-mod_infinite-bob-silver-ore | 2 | 28.63 | - | - |
| creative-mod_infinite-bob-tin-ore | 20 | 21.1 | - | - |
| creative-mod_infinite-coal | 22 | 22.48 | - | - |
| creative-mod_infinite-copper-ore | 30 | 24.67 | - | - |
| creative-mod_infinite-iron-ore | 6 | 21.88 | - | - |
| creative-mod_infinite-stone | 6 | 20.87 | - | - |

## Power and coal

| minute | demand MW | production MW | coal sum / lowest per plant | brains |
|---|---|---|---|---|
| 1 | 612 | 612 | 20836 / 129; 12500 / 129; 4164 / 132 | 0 |
| 2 | 947 | 947 | 12936 / 70; 7771 / 70; 2606 / 76 | 0 |
| 3 | 1091 | 1091 | 3855 / 7; 2328 / 7; 801 / 12 | 0 |
| 4 | 1187 | 1187 | 1464 / 7; 875 / 7; 286 / 7 | 0 |
| 5 | 1132 | 1132 | 1452 / 7; 877 / 7; 302 / 8 | 0 |
| 6 | 1077 | 1077 | 1752 / 7; 1049 / 7; 346 / 8 | 2 |
| 7 | 1171 | 1171 | 1558 / 7; 936 / 7; 314 / 7 | 4 |
| 8 | 1411 | 1411 | 1486 / 7; 888 / 7; 290 / 7 | 9 |
| 9 | 1589 | 1589 | 1346 / 7; 809 / 7; 272 / 7 | 26 |
| 10 | 1629 | 1629 | 1736 / 7; 1041 / 7; 346 / 7 | 47 |

## Dry fluid inputs at minute 5: 0 of 1075

Not counted: 6 idle void pumps behind an overflow valve.

