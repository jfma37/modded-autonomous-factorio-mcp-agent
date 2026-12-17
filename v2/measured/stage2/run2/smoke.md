# Stage 2 smoke test, 10 game minutes

Gate: **FAILED**

- one electric network: yes
- no machine in no_power after minute 3: yes
- power below 2430 MW: yes
- every fluid network filled after 5 min: NO
- no machine in other status: NO
- first robot brains delivered: yes

## Ore, last minute (items/s per drill, one lane = 37.5)

| ore | drills | mean | min | max |
|---|---|---|---|---|
| creative-mod_infinite-bob-bauxite-ore | 2 | 18.77 | - | - |
| creative-mod_infinite-bob-gold-ore | 4 | 16.14 | - | - |
| creative-mod_infinite-bob-quartz | 4 | 23.82 | - | - |
| creative-mod_infinite-bob-rutile-ore | 2 | 13.01 | - | - |
| creative-mod_infinite-bob-silver-ore | 2 | 29.04 | - | - |
| creative-mod_infinite-bob-tin-ore | 16 | 23.82 | - | - |
| creative-mod_infinite-coal | 16 | 27.36 | - | - |
| creative-mod_infinite-copper-ore | 24 | 25.81 | - | - |
| creative-mod_infinite-iron-ore | 4 | 28.88 | - | - |
| creative-mod_infinite-stone | 4 | 22.85 | - | - |

## Power and coal

| minute | demand MW | production MW | coal sum / lowest per plant | brains |
|---|---|---|---|---|
| 1 | 598 | 598 | 12557 / 130; 12557 / 130; 12557 / 130 | 0 |
| 2 | 913 | 913 | 8004 / 73; 8004 / 73; 8004 / 73 | 0 |
| 3 | 1187 | 1187 | 2160 / 7; 2160 / 7; 2160 / 7 | 0 |
| 4 | 1174 | 1174 | 976 / 7; 976 / 7; 976 / 7 | 0 |
| 5 | 1111 | 1111 | 873 / 7; 873 / 7; 873 / 7 | 1 |
| 6 | 1014 | 1014 | 1017 / 7; 1017 / 7; 1017 / 7 | 2 |
| 7 | 1061 | 1061 | 852 / 7; 852 / 7; 852 / 7 | 1 |
| 8 | 1205 | 1205 | 1021 / 7; 1021 / 7; 1021 / 7 | 0 |
| 9 | 1343 | 1343 | 926 / 7; 926 / 7; 926 / 7 | 4 |
| 10 | 1384 | 1384 | 963 / 7; 963 / 7; 963 / 7 | 5 |

## Dry fluid inputs at minute 5: 4 of 1063

- bob-circuit-board needs bob-ferric-chloride-solution at (200, 732)
- bob-circuit-board needs bob-ferric-chloride-solution at (200, 735)
- bob-circuit-board needs bob-ferric-chloride-solution at (200, 738)
- bob-circuit-board needs bob-ferric-chloride-solution at (200, 741)
