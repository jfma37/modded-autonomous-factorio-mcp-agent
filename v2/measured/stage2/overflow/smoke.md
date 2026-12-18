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
| creative-mod_infinite-bob-bauxite-ore | 4 | 16.19 | - | - |
| creative-mod_infinite-bob-gold-ore | 4 | 16.82 | - | - |
| creative-mod_infinite-bob-quartz | 6 | 19.09 | - | - |
| creative-mod_infinite-bob-rutile-ore | 2 | 16.14 | - | - |
| creative-mod_infinite-bob-silver-ore | 2 | 28.9 | - | - |
| creative-mod_infinite-bob-tin-ore | 20 | 21.58 | - | - |
| creative-mod_infinite-coal | 20 | 24.76 | - | - |
| creative-mod_infinite-copper-ore | 30 | 24.62 | - | - |
| creative-mod_infinite-iron-ore | 6 | 21.5 | - | - |
| creative-mod_infinite-stone | 6 | 21.57 | - | - |

## Power and coal

| minute | demand MW | production MW | coal sum / lowest per plant | brains |
|---|---|---|---|---|
| 1 | 618 | 618 | 23286 / 129; 12463 / 129; 1640 / 132 | 0 |
| 2 | 949 | 949 | 14388 / 70; 7701 / 70; 1014 / 77 | 0 |
| 3 | 1091 | 1091 | 4348 / 8; 2325 / 8; 302 / 13 | 0 |
| 4 | 1184 | 1184 | 1644 / 8; 885 / 8; 126 / 8 | 0 |
| 5 | 1132 | 1132 | 1625 / 7; 875 / 7; 125 / 8 | 0 |
| 6 | 1108 | 1108 | 1765 / 7; 945 / 7; 125 / 7 | 2 |
| 7 | 1224 | 1224 | 1965 / 7; 1049 / 7; 133 / 8 | 5 |
| 8 | 1453 | 1453 | 1585 / 7; 848 / 7; 111 / 7 | 7 |
| 9 | 1603 | 1603 | 1770 / 7; 951 / 7; 132 / 7 | 31 |
| 10 | 1630 | 1630 | 1858 / 7; 992 / 7; 126 / 7 | 49 |

## Dry fluid inputs at minute 5: 6 of 1072

- void-bob-chlorine needs bob-chlorine at (92, 254)
- void-bob-chlorine needs bob-chlorine at (94, 256)
- void-bob-chlorine needs bob-chlorine at (92, 256)
- void-bob-oxygen needs bob-oxygen at (298, 238)
- void-bob-oxygen needs bob-oxygen at (298, 240)
- void-bob-oxygen needs bob-oxygen at (300, 238)
