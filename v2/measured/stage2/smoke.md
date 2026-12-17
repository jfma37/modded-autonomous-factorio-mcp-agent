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
| creative-mod_infinite-bob-bauxite-ore | 4 | 17.06 | - | - |
| creative-mod_infinite-bob-gold-ore | 4 | 19.08 | - | - |
| creative-mod_infinite-bob-quartz | 6 | 20.19 | - | - |
| creative-mod_infinite-bob-rutile-ore | 2 | 17.16 | - | - |
| creative-mod_infinite-bob-silver-ore | 2 | 28.57 | - | - |
| creative-mod_infinite-bob-tin-ore | 20 | 25.32 | - | - |
| creative-mod_infinite-coal | 20 | 25.83 | - | - |
| creative-mod_infinite-copper-ore | 30 | 25.96 | - | - |
| creative-mod_infinite-iron-ore | 6 | 21.58 | - | - |
| creative-mod_infinite-stone | 6 | 21.64 | - | - |

## Power and coal

| minute | demand MW | production MW | coal sum / lowest per plant | brains |
|---|---|---|---|---|
| 1 | 1449 | 1449 | 936 / 7; 936 / 7; 936 / 7 | 9 |
| 2 | 1509 | 1509 | 858 / 7; 858 / 7; 858 / 7 | 24 |
| 3 | 1566 | 1566 | 961 / 7; 961 / 7; 961 / 7 | 21 |
| 4 | 1642 | 1642 | 968 / 7; 968 / 7; 968 / 7 | 31 |
| 5 | 1666 | 1666 | 857 / 7; 857 / 7; 857 / 7 | 44 |
| 6 | 1682 | 1682 | 917 / 7; 917 / 7; 917 / 7 | 48 |
| 7 | 1693 | 1693 | 964 / 7; 964 / 7; 964 / 7 | 47 |
| 8 | 1700 | 1700 | 935 / 7; 935 / 7; 935 / 7 | 53 |
| 9 | 1701 | 1701 | 960 / 7; 960 / 7; 960 / 7 | 57 |
| 10 | 1700 | 1700 | 1009 / 7; 1009 / 7; 1009 / 7 | 55 |

## Dry fluid inputs at minute 5: 6 of 1068

- void-bob-chlorine needs bob-chlorine at (86, 316)
- void-bob-chlorine needs bob-chlorine at (86, 318)
- void-bob-chlorine needs bob-chlorine at (86, 316)
- void-bob-oxygen needs bob-oxygen at (298, 298)
- void-bob-oxygen needs bob-oxygen at (300, 300)
- void-bob-oxygen needs bob-oxygen at (298, 300)
