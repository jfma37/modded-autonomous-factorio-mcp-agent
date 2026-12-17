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
| creative-mod_infinite-bob-bauxite-ore | 4 | 17.29 | - | - |
| creative-mod_infinite-bob-gold-ore | 4 | 19.3 | - | - |
| creative-mod_infinite-bob-quartz | 6 | 20.02 | - | - |
| creative-mod_infinite-bob-rutile-ore | 2 | 17.75 | - | - |
| creative-mod_infinite-bob-silver-ore | 2 | 28.57 | - | - |
| creative-mod_infinite-bob-tin-ore | 20 | 25.21 | - | - |
| creative-mod_infinite-coal | 20 | 25.74 | - | - |
| creative-mod_infinite-copper-ore | 30 | 25.71 | - | - |
| creative-mod_infinite-iron-ore | 6 | 21.47 | - | - |
| creative-mod_infinite-stone | 6 | 21.59 | - | - |

## Power and coal

| minute | demand MW | production MW | coal sum / lowest per plant | brains |
|---|---|---|---|---|
| 1 | 1504 | 1504 | 971 / 7; 971 / 7; 971 / 7 | 10 |
| 2 | 1569 | 1569 | 987 / 7; 987 / 7; 987 / 7 | 24 |
| 3 | 1625 | 1625 | 854 / 7; 854 / 7; 854 / 7 | 32 |
| 4 | 1674 | 1674 | 953 / 7; 953 / 7; 953 / 7 | 38 |
| 5 | 1685 | 1685 | 977 / 7; 977 / 7; 977 / 7 | 50 |
| 6 | 1686 | 1686 | 1024 / 7; 1024 / 7; 1024 / 7 | 46 |
| 7 | 1689 | 1689 | 1046 / 7; 1046 / 7; 1046 / 7 | 46 |
| 8 | 1691 | 1691 | 1065 / 7; 1065 / 7; 1065 / 7 | 53 |
| 9 | 1687 | 1687 | 1120 / 7; 1120 / 7; 1120 / 7 | 52 |
| 10 | 1690 | 1690 | 770 / 7; 770 / 7; 770 / 7 | 53 |

## Dry fluid inputs at minute 5: 6 of 1064

- void-bob-chlorine needs bob-chlorine at (86, 316)
- void-bob-chlorine needs bob-chlorine at (86, 318)
- void-bob-chlorine needs bob-chlorine at (86, 316)
- void-bob-oxygen needs bob-oxygen at (298, 298)
- void-bob-oxygen needs bob-oxygen at (300, 300)
- void-bob-oxygen needs bob-oxygen at (298, 300)
