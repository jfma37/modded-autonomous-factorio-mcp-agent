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
| creative-mod_infinite-bob-bauxite-ore | 4 | 14.75 | - | - |
| creative-mod_infinite-bob-gold-ore | 4 | 15.47 | - | - |
| creative-mod_infinite-bob-quartz | 6 | 11.66 | - | - |
| creative-mod_infinite-bob-rutile-ore | 2 | 9.03 | - | - |
| creative-mod_infinite-bob-silver-ore | 2 | 28.95 | - | - |
| creative-mod_infinite-bob-tin-ore | 20 | 15.45 | - | - |
| creative-mod_infinite-coal | 20 | 17.11 | - | - |
| creative-mod_infinite-copper-ore | 30 | 16.83 | - | - |
| creative-mod_infinite-iron-ore | 6 | 15.17 | - | - |
| creative-mod_infinite-stone | 6 | 11.42 | - | - |

## Power and coal

| minute | demand MW | production MW | coal sum / lowest per plant | brains |
|---|---|---|---|---|
| 1 | 617 | 617 | 24932 / 129; 12466 / 129 | 0 |
| 2 | 947 | 947 | 15530 / 70; 7765 / 70 | 0 |
| 3 | 1092 | 1092 | 4656 / 8; 2328 / 8 | 0 |
| 4 | 1183 | 1183 | 1758 / 7; 879 / 7 | 0 |
| 5 | 1122 | 1122 | 1884 / 8; 942 / 8 | 0 |
| 6 | 971 | 971 | 2052 / 7; 1026 / 7 | 2 |
| 7 | 993 | 993 | 1824 / 8; 912 / 8 | 3 |
| 8 | 1064 | 1064 | 2170 / 7; 1085 / 7 | 7 |
| 9 | 1158 | 1158 | 2084 / 7; 1042 / 7 | 11 |
| 10 | 1137 | 1137 | 1996 / 7; 998 / 7 | 23 |

## Dry fluid inputs at minute 5: 6 of 1072

- void-bob-chlorine needs bob-chlorine at (86, 254)
- void-bob-chlorine needs bob-chlorine at (88, 256)
- void-bob-chlorine needs bob-chlorine at (86, 256)
- void-bob-oxygen needs bob-oxygen at (298, 238)
- void-bob-oxygen needs bob-oxygen at (298, 240)
- void-bob-oxygen needs bob-oxygen at (300, 238)
