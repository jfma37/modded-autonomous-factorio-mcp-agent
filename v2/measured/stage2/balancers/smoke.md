# Stage 2 smoke test, 10 game minutes

Gate: **FAILED**

- one electric network: yes
- no machine in no_power after minute 3: yes
- power below 2430 MW: yes
- every fluid network filled after 5 min: NO
- no machine in other status: yes
- first robot brains delivered: yes

## Ore, last minute (items/s per drill, one lane = 37.5)

| ore | drills | mean | min | max |
|---|---|---|---|---|
| creative-mod_infinite-bob-bauxite-ore | 4 | 15.31 | - | - |
| creative-mod_infinite-bob-gold-ore | 4 | 15.8 | - | - |
| creative-mod_infinite-bob-quartz | 6 | 11.81 | - | - |
| creative-mod_infinite-bob-rutile-ore | 2 | 8.8 | - | - |
| creative-mod_infinite-bob-silver-ore | 2 | 28.87 | - | - |
| creative-mod_infinite-bob-tin-ore | 20 | 15.57 | - | - |
| creative-mod_infinite-coal | 20 | 17.13 | - | - |
| creative-mod_infinite-copper-ore | 30 | 16.75 | - | - |
| creative-mod_infinite-iron-ore | 6 | 15.59 | - | - |
| creative-mod_infinite-stone | 6 | 11.53 | - | - |

## Power and coal

| minute | demand MW | production MW | coal sum / lowest per plant | brains |
|---|---|---|---|---|
| 1 | 618 | 618 | 24928 / 129; 12464 / 129 | 0 |
| 2 | 952 | 952 | 15398 / 70; 7699 / 70 | 0 |
| 3 | 1094 | 1094 | 4578 / 8; 2289 / 8 | 0 |
| 4 | 1184 | 1184 | 1752 / 7; 876 / 7 | 0 |
| 5 | 1109 | 1109 | 1858 / 7; 929 / 7 | 0 |
| 6 | 957 | 957 | 1802 / 7; 901 / 7 | 2 |
| 7 | 959 | 959 | 2068 / 7; 1034 / 7 | 5 |
| 8 | 1046 | 1046 | 1870 / 8; 935 / 8 | 7 |
| 9 | 1158 | 1158 | 1722 / 7; 861 / 7 | 15 |
| 10 | 1138 | 1138 | 1674 / 7; 837 / 7 | 32 |

## Dry fluid inputs at minute 5: 6 of 1072

- void-bob-chlorine needs bob-chlorine at (86, 254)
- void-bob-chlorine needs bob-chlorine at (88, 256)
- void-bob-chlorine needs bob-chlorine at (86, 256)
- void-bob-oxygen needs bob-oxygen at (298, 238)
- void-bob-oxygen needs bob-oxygen at (298, 240)
- void-bob-oxygen needs bob-oxygen at (300, 238)
