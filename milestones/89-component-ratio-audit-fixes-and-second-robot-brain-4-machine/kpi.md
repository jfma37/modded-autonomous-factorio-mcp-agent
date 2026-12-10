# Milestone 89: component ratio audit fixes and second robot brain 4 machine

| KPI | Value |
|---|---|
| Kind | ratio audit and capacity fixes, checked in game |
| Entities placed | 124 x bob-ultimate-transport-belt, 43 x bob-express-inserter, 18 x bob-ultimate-underground-belt, 14 x long-bob-express-inserter, 13 x bob-ultimate-splitter, 4 x bob-electronics-machine-3, 3 x fast-inserter, 2 x long-fast-inserter |
| Entities removed | 90 (48 replaced inserters, 42 belts/splitters/undergrounds) |
| audit | per block: machine speed vs input inserters vs output inserters vs belt lanes (script model, inserter speeds measured on an in-world bench) and live machine status over 1000+ game seconds; no component was short of machines, every shortfall was inserters or belt lanes |
| research | inserter-capacity-bonus-8 one level: inserter stack bonus 6 -> 7 (hand 7 -> 8), bulk bonus 17 -> 20 |
| A | advanced processing board: 2 output inserters at (466.5,386.5) and (466.5,397.5) dropped boards on the solder belts; re-aimed to the output rows 382/393 |
| B | 48 inserters -> bob-express-inserter / long-bob-express-inserter at the same positions and vectors: tinned cable 30, gilded cable 3, copper cable outputs (rows y -32, -26, -20) 15 |
| C | third tinned cable row: 3 bob-electronics-machine-3 at (292..298,29); tin from the row B tin belt via x 304, cable from a splitter on the gilded cable belt at (305,37); output row 26 -> x 323 -> splitter merge into the x 334 trunk at (334,48); the old lane doubler at x 304..306 rows 26-31 removed |
| D | integrated electronics: merges of the x 373/x 372 columns cross under x 375 and side-load from the east (rows 115/119); solder: splitter linking both solder lines at (305..306,80); wafer: row 4 joins row 1 through a splitter at (324,124..125), row 3 crosses under x 318 (rows 128/129); basic electronic components: 8 splitters balance the five producer columns at x 365..369, rows -5..-2 |
| E | second robot brain 4 machine at (641,239), input belts extended (two undergrounds under the output column) |
| F | tinned rows A and B outputs balanced by a splitter at (306..307,21) |
| G | electronic components splitter at (374,59.5): output priority to x 373, the processing board line |
| measured | robot brain 4: 0.21/s (window 1325 game s) and 0.20/s (window 1318 game s); production statistics 0.213 and 0.207 per s (before: 0.15 live, 0.128 at milestone 88) |
| next limit | advanced processing board 3.39 and 3.69/s against 3.6: the third machine of each row (x 471, rows 388/399) waits for integrated electronics 59-85% of the time |
| Save | `factorio-testworld-component ratio audit fixes and second robot brain 4 machine` |
