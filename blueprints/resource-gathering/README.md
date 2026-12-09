# Resource gathering arrays

Replaces the temporary infinity chests that fed the smelting and chemicals blueprints with real mining. Everything is built in `factorio-testworld` (Editor Extensions scenario). Done so far: copper, iron, coal, stone, tin, lead, gold, quartz, silver, bauxite, rutile.

## The array blueprint

`ore drilling.txt`: 72 `bob-mining-drill-4` ("Electric mining drill 5": speed 8, 5x5 area, 8 module slots) in 4 columns of 18, two drills per belt tile row, 4 `bob-ultimate-transport-belt` outputs on the east edge. Footprint about 29 x 33 tiles. Each drill holds 8 `creative-mod_super-speed-module` (+2000% speed).

## Method (same for every ore)

1. **Patch:** paint the ore's *infinite* variant (`creative-mod_infinite-<ore>`), square brush 30, intensity 8000 (amount 8000 per tile), a little larger than the array.
2. **Array:** top-left of the first array is **300 tiles north** and 90 tiles west of the top-left corner of "bobs copper plates-ores" (x -82, y -335). Each next array sits 30 tiles further west on the same row (pitch 59): copper x -82, iron -141, coal -200, stone -259, tin -318, lead -377, gold -436, quartz -495, silver -554, bauxite -613, rutile -672. (The first version had the arrays 90 tiles north, y -125.)
3. **Modules:** importing a blueprint by script does not fill its module requests, so the 8 modules are inserted into each drill in the same step as the import.
4. **Power:** one super substation per array at (left x + 44, y -312), plus a trunk chain along x -50 (y -102, -156, -210, -264) to the factory network (single infinity accumulator).
5. **Feed lines:** one array belt (75 items/s) per group of inputs that fits in it, with a `bob-ultimate-splitter` in front of each input except the last: the splitter takes half of the flow into a branch that drops to its input, the other half continues to the next input. Inputs are demand-limited, so every input stays full. Lines are 8 tiles apart (rows and legs). Undergrounds hop only real obstacles (2 tiles, under a leg of another line) or the blueprint edge at a side entry. The old chest and loader at each input is replaced by two belts.
   - *North bus* (inputs on the top row): the belt turns north in the gap east of its array and runs east above all arrays on rows y -343.5 (iron plates), -351.5 (tin 74/86), -359.5 (tin 89/101), -367.5 (lead), -375.5 (rutile), -383.5 (quartz), then drops straight down at its inputs. Rows are ordered by input x (farthest east on the northmost row), so no row passes over a drop. Only the rutile row hops, under the quartz leg.
   - *Copper* (nearest array): three belts descend in the gap east of the array to rows y -58.5, -66.5 and -74.5 above the first row (two inputs each), the fourth goes to y 67.5 for the two copper oxide inputs.
   - *West corridor* (inputs of the lower rows): the belt turns south in the gap east of its array and runs east in the free bands: y 43.5 quartz (second row), 51.5 silver, 59.5 bauxite (2 inputs), 67.5 copper oxide, 224.5 gold (2), 232.5 iron to ferric chloride (2, side entries), 388.5 coal (2, side entries), 400.5 stone (4). These rows hop under the legs they cross (5 hops for the three second-row rows, 3 for gold, none for the others).
6. **Check:** every input carries only its ore, every furnace/plant of the fed blueprint is working, and the production rate equals the blueprint's nominal rate.

## Results

| Array | Ore | Feeds | Result |
|---|---|---|---|
| copper | copper-ore | copper plates-ores (6 inputs, 3 belts), copper plates-oxide (2 inputs, 1 belt) | 198.9 ore/s, 206.1 plate/s |
| iron | iron-ore | iron plates (2 inputs, 1 belt), ferric chloride (2 inputs, 1 belt) | 35.0 plate/s |
| coal | coal | carbon (2 inputs, 1 belt) | 56.0 carbon/s |
| stone | stone | carbon dioxide and limestone (4 inputs, 1 belt) | 42.0 limestone/s |
| tin | bob-tin-ore | tin plates (4 inputs, 2 belts) | 125.4 ore/s, 125.0 plate/s |
| lead | bob-lead-ore | lead plates (2 inputs, 1 belt) | 50.0 plate/s |
| gold | bob-gold-ore | gold plates (2 inputs, 1 belt) | 27.5 plate/s |
| quartz | bob-quartz | silicon plates (2 inputs, 1 belt) and silver and glass (1 input, 1 belt) | 36.2 quartz/s, 26.3 silicon plate/s |
| silver | bob-silver-ore | silver and glass (1 input) | 10.0 plate/s |
| bauxite | bob-bauxite-ore | alumina (2 inputs, 1 belt) | 19.9 ore/s |
| rutile | bob-rutile-ore | titanium plates (2 inputs, 1 belt) | 8.8 ore/s, 8.7 plate/s |

All 34 inputs carry only the right ore and every consumer is working. Supply exceeds demand in every case (belts back up, many drills wait), so no blueprint starves. Total: about 16,000 belt, underground and splitter entities.

## Lessons

- Do not route lines with a path-search tool: it produced short underground hops everywhere and ran between blueprints. Plan rows and legs by hand and use undergrounds only at obstacles.
- Check each input before replacing it: some chests have pipes directly above them (ferric chloride, carbon), so those inputs are entered from the side.
- Substations placed by `place_power` include trunk extras; keep only those that cover the arrays and keep the network wired.
- Lines 4 tiles apart looked too tight, and one belt per input made the 34-tile bands between rows impossible to widen. One belt per group of inputs plus a splitter per input solved both.
- A tap splitter reserves two tiles of the row (the row tile and the one below it); the branch starts on the tile below the splitter's second output.
