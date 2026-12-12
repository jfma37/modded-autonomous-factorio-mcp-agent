# Floorplan v0 and boundary wall for 1.0 bob-robot-brain-4/s (2026-12-12)

Everything below comes from measurements in the empty v2 world (`v2/measured/measurements-v2.json`, scripts in `v2/measured/scripts/`) plus the line sheet and registry. Nothing is placed in the game yet. Rebuild with `python v2/measured/plan_numbers.py`, `floorplan.py`, `check_floorplan.py`.

## 1. What was measured (Factorio 2.1.25, iron plates, force bonuses inserter +6, bulk +17)

| Inserter | chest to chest /s | belt pickup /s | belt drop /s | power at full duty |
|---|---|---|---|---|
| fast-inserter | 17.8 | 12.4 | 12.5 | 24.3 kW |
| bob-express-inserter | 52.9 | 30.4 | 26.1 | 90.7 kW |
| bob-express-bulk-inserter | 136.0 | 38.2 | 32.0 | 226.5 kW |
| bulk-inserter | 44.5 | | | 69.0 kW |
| inserter / long-handed | 6.1 / 8.6 | | | 6.3 / 8.9 kW |
| bob-steam-inserter (both lengths) | does not run: status no_input_fluid (needs steam) | | | |

- Long variants move the same items/s as the short ones. With adjustable vectors, equal pickup and drop distances (1/1, 2/2, 3/3, 2/3) give the same rate; unequal 1/3 or 3/1 halves express and bulk and drops fast to 11.2.
- The old budget assumed fast 15.4 and express 38.4 per inserter. Measured on belts: fast 12.4, express 26 to 30. Those two numbers were the reason the 0.2/s module was inserter-bound.
- Steam plant (blueprint "810MW steam turbines (fixed)", 90 boilers, 90 turbines): served 100, 543 and 810 MW; a 900 MW load still gives 810. Coal at full load 201.7/s (4 MJ coal). The old 543 MW figure was demand, not a limit.
- Machines (max draw): electronics-machine-3 360 kW, assembling-machine-6 480 kW, mixing-furnace-2 300 kW, chemical-plant-4 480 kW.
- Pipes: tank to tank through 3 to 300 straight pipes (plain, titanium, copper-tungsten) equalised inside one tick in this game version. Pipe throughput is not length-limited, so one pipe per boundary fluid is enough. Only machines and pumps limit flow.
- Pipe-to-ground max gap (tiles between the two ends): pipe-to-ground 10, titanium 22, copper-tungsten 26 (= registry distance minus 1; checked at gap 26/27/28 and 22/23/24 and 10/11).
- Not measured: loaders. `mdrn-ultimate-loader` and `ee-infinity-loader` placed by script moved no items; boundary belt feeds must be tested separately.

## 2. Totals with measured inserter rates

| KPI | Value |
|---|---|
| Machines | 1,237 (913 electronics-3, 156 assembling-6, 110 mixing-furnace-2, 58 chemical-plant-4) |
| Machine tiles | 6,568 |
| Inserters (two items share one belt, one per lane) | 2,887 fast + 206 express + 38 express-bulk = 3,131 |
| Load, exact | 500.4 MW (460.6 machines + 39.7 inserters) |
| Load, all machines and inserters at max | 561.8 MW |
| Power plants | 1 x 810 MW (62% load, 10% margin kept) |
| Plant coal | 124.6/s; with carbon 45.4/s the wall needs 3 coal belts |
| Plant water | about 3,300/s at this load (separate wall pipe from the 227/s process water) |

## 3. Floorplan v0 (block level, 76 strips, 9 bands)

A strip is two rows of machines facing a centre of at most 3 belts or pipes: `[out belts][inserter][machine][inserter][centre][inserter][machine][inserter][out belts]`. The centre limit comes from the 3-tile adjustable inserter reach. Strips are capped at 60 tiles long. Bands go west to east in dependency order (deepest first), robot brain 4 last. Strip footprint 20,526 tiles, bounding box 266 x 444 (118,104 tiles) with trunk gaps, internal belts 7,569 tiles, estimated trunk belts 26,454 tiles.

| Band (depth) | x start | width | height | recipes | strips | belts leaving |
|---|---|---|---|---|---|---|
| 8 | 0 | 17 | 135 | 2 | 4 | 21 |
| 7 | 41 | 15 | 222 | 5 | 11 | 21 |
| 6 | 80 | 19 | 444 | 7 | 13 | 34 |
| 5 | 136 | 15 | 297 | 5 | 11 | 14 |
| 4 | 168 | 14 | 328 | 6 | 16 | 11 |
| 3 | 196 | 13 | 184 | 4 | 11 | 4 |
| 2 | 216 | 13 | 66 | 2 | 6 | 2 |
| 1 | 235 | 13 | 20 | 2 | 3 | 2 |
| 0 | 254 | 12 | 6 | 1 | 1 | 0 |

Validator (`check_floorplan.py`): 0 errors, 0 strip overlaps, every recipe holds exactly its line-sheet machine count, every strip within the 3-tile centre. Two warnings: cp-processing-board and cp-advanced-processing-board need a third input inserter and use the outer-face tile that the output leaves free.
Not checked yet (block level only): individual belt, pipe and inserter connections inside strips, and trunk routing. That needs the entity generator.

## 4. Boundary wall (west edge, 78 tiles tall, one port per 2 tiles)

| Item | /s | Port |
|---|---|---|
| petroleum-gas | 2172 | 1 pipe |
| bob-chlorine | 1086 | 1 pipe |
| heavy-oil | 889 | 1 pipe |
| copper-plate | 821.7 | 11 belts |
| bob-ferric-chloride-solution | 660 | 1 pipe |
| bob-tin-plate | 540.4 | 8 belts |
| sulfuric-acid | 520 | 1 pipe |
| water (process) | 227 | 1 pipe |
| bob-nitrogen | 180 | 1 pipe |
| iron-plate | 104 | 2 belts |
| bob-silicon-plate | 89.8 | 2 belts |
| bob-gold-plate | 80 | 2 belts |
| bob-aluminium-plate | 64 | 1 belt |
| bob-silver-plate | 54.5 | 1 belt |
| coal (process) | 45.4 | 1 belt |
| bob-titanium-plate | 32 | 1 belt |
| bob-quartz | 25 | 1 belt |
| bob-nitric-acid | 10 | 1 pipe |
| steel-plate | 1 | 1 belt |
| plant coal (added) | 124.6 | 2 belts |
| plant water (added) | about 3,300 | 1 pipe |

Totals: 33 belts and 9 pipes.

## 5. Open items
1. Loader or equivalent for the boundary belts (test in game).
2. Entity generator for strips and trunks, then the validator extended to belt, pipe and inserter connectivity.
3. Pipes: confirm with a real pump and consumers once chemical plants run (equalisation was measured with tanks only).
4. Machine power was taken at max draw; no modules assumed.
