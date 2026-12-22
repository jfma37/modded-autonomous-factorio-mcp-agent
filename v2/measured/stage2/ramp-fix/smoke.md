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
| creative-mod_infinite-bob-bauxite-ore | 4 | 15.21 | - | - |
| creative-mod_infinite-bob-gold-ore | 4 | 15.95 | - | - |
| creative-mod_infinite-bob-quartz | 6 | 18.77 | - | - |
| creative-mod_infinite-bob-rutile-ore | 2 | 15.95 | - | - |
| creative-mod_infinite-bob-silver-ore | 2 | 28.73 | - | - |
| creative-mod_infinite-bob-tin-ore | 20 | 19.95 | - | - |
| creative-mod_infinite-coal | 22 | 21.67 | - | - |
| creative-mod_infinite-copper-ore | 30 | 22.3 | - | - |
| creative-mod_infinite-iron-ore | 6 | 19.53 | - | - |
| creative-mod_infinite-stone | 6 | 20.84 | - | - |

## Power and coal

| minute | demand MW | production MW | coal sum / lowest per plant | brains |
|---|---|---|---|---|
| 1 | 621 | 621 | 20764 / 129; 12457 / 129; 4150 / 131 | 0 |
| 2 | 959 | 959 | 12781 / 69; 7678 / 69; 2575 / 75 | 0 |
| 3 | 1102 | 1102 | 3647 / 7; 2200 / 7; 753 / 11 | 0 |
| 4 | 1165 | 1165 | 1457 / 7; 875 / 7; 293 / 8 | 0 |
| 5 | 1130 | 1130 | 1444 / 7; 871 / 7; 298 / 8 | 0 |
| 6 | 1038 | 1038 | 1639 / 7; 981 / 7; 323 / 7 | 1 |
| 7 | 1143 | 1143 | 1546 / 7; 924 / 7; 302 / 7 | 3 |
| 8 | 1326 | 1326 | 1530 / 7; 921 / 7; 312 / 7 | 3 |
| 9 | 1531 | 1531 | 1461 / 7; 871 / 7; 281 / 7 | 15 |
| 10 | 1587 | 1587 | 1392 / 7; 839 / 7; 286 / 7 | 33 |

## Dry fluid inputs at minute 5: 0 of 1079

Not counted: 6 idle void pumps behind an overflow valve.

