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
| creative-mod_infinite-bob-bauxite-ore | 2 | 29.16 | - | - |
| creative-mod_infinite-bob-gold-ore | 4 | 18.6 | - | - |
| creative-mod_infinite-bob-quartz | 4 | 27.76 | - | - |
| creative-mod_infinite-bob-rutile-ore | 2 | 17.69 | - | - |
| creative-mod_infinite-bob-silver-ore | 2 | 28.77 | - | - |
| creative-mod_infinite-bob-tin-ore | 16 | 30.55 | - | - |
| creative-mod_infinite-coal | 16 | 31.54 | - | - |
| creative-mod_infinite-copper-ore | 24 | 31.38 | - | - |
| creative-mod_infinite-iron-ore | 4 | 32.35 | - | - |
| creative-mod_infinite-stone | 4 | 30.67 | - | - |

## Power and coal

| minute | demand MW | production MW | coal sum / lowest per plant | brains |
|---|---|---|---|---|
| 1 | 1485 | 1485 | 1055 / 7; 1055 / 7; 1055 / 7 | 25 |
| 2 | 1541 | 1541 | 964 / 7; 964 / 7; 964 / 7 | 19 |
| 3 | 1596 | 1596 | 905 / 7; 905 / 7; 905 / 7 | 30 |
| 4 | 1605 | 1605 | 811 / 7; 811 / 7; 811 / 7 | 40 |
| 5 | 1605 | 1605 | 1105 / 7; 1105 / 7; 1105 / 7 | 48 |
| 6 | 1610 | 1610 | 998 / 7; 998 / 7; 998 / 7 | 47 |
| 7 | 1622 | 1622 | 849 / 7; 849 / 7; 849 / 7 | 49 |
| 8 | 1628 | 1628 | 923 / 7; 923 / 7; 923 / 7 | 52 |
| 9 | 1636 | 1636 | 874 / 7; 874 / 7; 874 / 7 | 47 |
| 10 | 1628 | 1628 | 920 / 7; 920 / 7; 920 / 7 | 50 |

## Dry fluid inputs at minute 5: 6 of 1065

- void-bob-chlorine needs bob-chlorine at (86, 314)
- void-bob-chlorine needs bob-chlorine at (86, 316)
- void-bob-chlorine needs bob-chlorine at (86, 316)
- void-bob-oxygen needs bob-oxygen at (298, 298)
- void-bob-oxygen needs bob-oxygen at (298, 300)
- void-bob-oxygen needs bob-oxygen at (300, 298)
