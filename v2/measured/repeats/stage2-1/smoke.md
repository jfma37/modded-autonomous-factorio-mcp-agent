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
| creative-mod_infinite-bob-bauxite-ore | 4 | 15.25 | - | - |
| creative-mod_infinite-bob-gold-ore | 4 | 16.11 | - | - |
| creative-mod_infinite-bob-quartz | 6 | 18.8 | - | - |
| creative-mod_infinite-bob-rutile-ore | 2 | 15.41 | - | - |
| creative-mod_infinite-bob-silver-ore | 2 | 28.64 | - | - |
| creative-mod_infinite-bob-tin-ore | 20 | 19.94 | - | - |
| creative-mod_infinite-coal | 22 | 21.69 | - | - |
| creative-mod_infinite-copper-ore | 30 | 22.25 | - | - |
| creative-mod_infinite-iron-ore | 6 | 19.46 | - | - |
| creative-mod_infinite-stone | 6 | 20.86 | - | - |

## Power and coal

| minute | demand MW | production MW | coal sum / lowest per plant | brains |
|---|---|---|---|---|
| 1 | 621 | 621 | 20764 / 129; 12457 / 129; 4150 / 131 | 0 |
| 2 | 959 | 959 | 12781 / 69; 7678 / 69; 2575 / 75 | 0 |
| 3 | 1103 | 1103 | 3640 / 7; 2195 / 7; 750 / 10 | 0 |
| 4 | 1166 | 1166 | 1455 / 7; 874 / 7; 293 / 8 | 0 |
| 5 | 1130 | 1130 | 1440 / 7; 868 / 7; 296 / 8 | 0 |
| 6 | 1037 | 1037 | 1629 / 7; 976 / 7; 323 / 7 | 2 |
| 7 | 1142 | 1142 | 1546 / 7; 924 / 7; 302 / 7 | 2 |
| 8 | 1327 | 1327 | 1526 / 7; 918 / 7; 310 / 7 | 4 |
| 9 | 1528 | 1528 | 1463 / 7; 873 / 7; 283 / 7 | 14 |
| 10 | 1589 | 1589 | 1392 / 7; 839 / 7; 286 / 7 | 33 |

## Dry fluid inputs at minute 5: 0 of 1079

Not counted: 6 idle void pumps behind an overflow valve.

