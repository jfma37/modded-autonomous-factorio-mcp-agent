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
| creative-mod_infinite-bob-bauxite-ore | 4 | 15.11 | - | - |
| creative-mod_infinite-bob-gold-ore | 4 | 15.89 | - | - |
| creative-mod_infinite-bob-quartz | 6 | 18.86 | - | - |
| creative-mod_infinite-bob-rutile-ore | 2 | 15.68 | - | - |
| creative-mod_infinite-bob-silver-ore | 2 | 28.63 | - | - |
| creative-mod_infinite-bob-tin-ore | 20 | 20.08 | - | - |
| creative-mod_infinite-coal | 22 | 21.7 | - | - |
| creative-mod_infinite-copper-ore | 30 | 22.33 | - | - |
| creative-mod_infinite-iron-ore | 6 | 19.4 | - | - |
| creative-mod_infinite-stone | 6 | 20.86 | - | - |

## Power and coal

| minute | demand MW | production MW | coal sum / lowest per plant | brains |
|---|---|---|---|---|
| 1 | 622 | 622 | 20761 / 129; 12455 / 129; 4149 / 131 | 0 |
| 2 | 955 | 955 | 12786 / 69; 7681 / 69; 2576 / 75 | 0 |
| 3 | 1102 | 1102 | 3714 / 8; 2240 / 8; 766 / 11 | 0 |
| 4 | 1165 | 1165 | 1472 / 8; 884 / 8; 296 / 8 | 0 |
| 5 | 1129 | 1129 | 1459 / 8; 879 / 8; 299 / 8 | 0 |
| 6 | 1038 | 1038 | 1614 / 7; 971 / 7; 328 / 7 | 2 |
| 7 | 1143 | 1143 | 1650 / 8; 986 / 8; 322 / 8 | 2 |
| 8 | 1324 | 1324 | 1576 / 7; 947 / 7; 318 / 7 | 4 |
| 9 | 1530 | 1530 | 1515 / 7; 905 / 7; 295 / 7 | 15 |
| 10 | 1587 | 1587 | 1397 / 7; 841 / 7; 285 / 7 | 33 |

## Dry fluid inputs at minute 5: 0 of 1079

Not counted: 6 idle void pumps behind an overflow valve.

