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
| creative-mod_infinite-bob-bauxite-ore | 4 | 15.84 | - | - |
| creative-mod_infinite-bob-gold-ore | 4 | 16.27 | - | - |
| creative-mod_infinite-bob-quartz | 6 | 18.82 | - | - |
| creative-mod_infinite-bob-rutile-ore | 2 | 15.68 | - | - |
| creative-mod_infinite-bob-silver-ore | 2 | 28.94 | - | - |
| creative-mod_infinite-bob-tin-ore | 20 | 21.11 | - | - |
| creative-mod_infinite-coal | 20 | 24.6 | - | - |
| creative-mod_infinite-copper-ore | 30 | 24.68 | - | - |
| creative-mod_infinite-iron-ore | 6 | 21.93 | - | - |
| creative-mod_infinite-stone | 6 | 20.83 | - | - |

## Power and coal

| minute | demand MW | production MW | coal sum / lowest per plant | brains |
|---|---|---|---|---|
| 1 | 618 | 618 | 23286 / 129; 12463 / 129; 1640 / 132 | 0 |
| 2 | 949 | 949 | 14390 / 70; 7702 / 70; 1014 / 77 | 0 |
| 3 | 1090 | 1090 | 4353 / 8; 2328 / 8; 303 / 13 | 0 |
| 4 | 1187 | 1187 | 1642 / 8; 884 / 8; 126 / 8 | 0 |
| 5 | 1131 | 1131 | 1627 / 7; 876 / 7; 125 / 8 | 0 |
| 6 | 1080 | 1080 | 1940 / 7; 1031 / 7; 122 / 7 | 2 |
| 7 | 1173 | 1173 | 1716 / 7; 920 / 7; 124 / 7 | 5 |
| 8 | 1412 | 1412 | 1590 / 7; 848 / 7; 106 / 7 | 8 |
| 9 | 1590 | 1590 | 1483 / 7; 802 / 7; 121 / 7 | 26 |
| 10 | 1628 | 1628 | 1869 / 7; 1003 / 7; 137 / 8 | 47 |

## Dry fluid inputs at minute 5: 6 of 1075

- void-bob-chlorine needs bob-chlorine at (92, 254)
- void-bob-chlorine needs bob-chlorine at (94, 256)
- void-bob-chlorine needs bob-chlorine at (92, 256)
- void-bob-oxygen needs bob-oxygen at (298, 238)
- void-bob-oxygen needs bob-oxygen at (298, 240)
- void-bob-oxygen needs bob-oxygen at (300, 238)
