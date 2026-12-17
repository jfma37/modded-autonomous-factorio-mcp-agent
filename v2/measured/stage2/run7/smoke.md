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
| creative-mod_infinite-bob-bauxite-ore | 4 | 16.91 | - | - |
| creative-mod_infinite-bob-gold-ore | 4 | 19.36 | - | - |
| creative-mod_infinite-bob-quartz | 6 | 19.85 | - | - |
| creative-mod_infinite-bob-rutile-ore | 2 | 17.43 | - | - |
| creative-mod_infinite-bob-silver-ore | 2 | 28.59 | - | - |
| creative-mod_infinite-bob-tin-ore | 20 | 25.1 | - | - |
| creative-mod_infinite-coal | 20 | 25.81 | - | - |
| creative-mod_infinite-copper-ore | 30 | 25.7 | - | - |
| creative-mod_infinite-iron-ore | 6 | 21.31 | - | - |
| creative-mod_infinite-stone | 6 | 21.51 | - | - |

## Power and coal

| minute | demand MW | production MW | coal sum / lowest per plant | brains |
|---|---|---|---|---|
| 1 | 1513 | 1513 | 922 / 7; 922 / 7; 922 / 7 | 11 |
| 2 | 1573 | 1573 | 927 / 7; 927 / 7; 927 / 7 | 23 |
| 3 | 1627 | 1627 | 961 / 7; 961 / 7; 961 / 7 | 31 |
| 4 | 1677 | 1677 | 832 / 7; 832 / 7; 832 / 7 | 42 |
| 5 | 1690 | 1690 | 892 / 7; 892 / 7; 892 / 7 | 48 |
| 6 | 1691 | 1691 | 936 / 7; 936 / 7; 936 / 7 | 47 |
| 7 | 1691 | 1691 | 937 / 7; 937 / 7; 937 / 7 | 45 |
| 8 | 1697 | 1697 | 956 / 7; 956 / 7; 956 / 7 | 52 |
| 9 | 1692 | 1692 | 976 / 7; 976 / 7; 976 / 7 | 53 |
| 10 | 1691 | 1691 | 1011 / 7; 1011 / 7; 1011 / 7 | 52 |

## Dry fluid inputs at minute 5: 6 of 1066

- void-bob-chlorine needs bob-chlorine at (86, 316)
- void-bob-chlorine needs bob-chlorine at (86, 318)
- void-bob-chlorine needs bob-chlorine at (86, 316)
- void-bob-oxygen needs bob-oxygen at (298, 298)
- void-bob-oxygen needs bob-oxygen at (300, 300)
- void-bob-oxygen needs bob-oxygen at (298, 300)
