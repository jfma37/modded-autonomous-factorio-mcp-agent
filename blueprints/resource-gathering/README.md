# Resource gathering arrays

Replaces the temporary infinity chests that fed the smelting and chemicals blueprints with real mining. Everything is built in `factorio-testworld` (Editor Extensions scenario). Done so far: copper, iron, coal, stone, tin, lead, gold, quartz, silver, bauxite, rutile.

## The array blueprint

`ore drilling.txt`: 72 `bob-mining-drill-4` ("Electric mining drill 5": speed 8, 5x5 area, 8 module slots) in 4 columns of 18, two drills per belt tile row, 4 `bob-ultimate-transport-belt` outputs on the east edge. Footprint about 29 x 33 tiles. Each drill holds 8 `creative-mod_super-speed-module` (+2000% speed).

## Method (same for every ore)

1. **Patch:** paint the ore's *infinite* variant (`creative-mod_infinite-<ore>`), square brush 30, intensity 8000 (amount 8000 per tile), a little larger than the array.
2. **Array:** top-left of the first array is **300 tiles north** and 90 tiles west of the top-left corner of "bobs copper plates-ores" (x -82, y -335). Each next array sits 30 tiles further west on the same row (pitch 59). The order west of copper is chosen so lines cross as little as possible: quartz -141, rutile -200, lead -259, tin -318, iron -377, silver -436, bauxite -495, gold -554, coal -613, stone -672 (arrays whose inputs are deep in the factory sit furthest west, arrays for the top row sit in ascending order of their input x). The first version had the arrays 90 tiles north (y -125).
3. **Modules:** importing a blueprint by script does not fill its module requests, so the 8 modules are inserted into each drill in the same step as the import.
4. **Power:** one super substation per array at (left x + 44, y -312), plus a trunk chain along x -50 (y -102, -156, -210, -264) to the factory network (single infinity accumulator).
5. **Feed lines:** all routing sits in the space below the arrays; nothing wraps around the north. One array belt (75 items/s) per group of inputs, with a `bob-ultimate-splitter` in front of every input except the last (the splitter sends half into a branch that drops to its input, the rest continues; inputs are demand-limited so each stays full). Belts leave the array east, turn south in the gap east of it (legs 8 tiles apart) and run as rows 8 tiles apart. Undergrounds are only 2-tile hops under a leg or drop of another line (about 40 in total), plus 1-tile hops at the ferric chloride and carbon side entries. The old chest and loader at each input is replaced by two belts.
   - *Rows just above the first smelting row* (inputs on the top row), south to north: copper y -66.5/-74.5/-82.5 (two inputs each), iron plates -90.5, tin -98.5 and -106.5 (two inputs each), lead -114.5, rutile -122.5, quartz -130.5. Copper is south-most so the other rows pass over its three legs instead of its six drops; the other rows are ordered by input x so no row passes over a drop.
   - *Lower rows* (the belt keeps descending in the west gap, then runs east in the free bands): y 43.5 quartz (second row), 51.5 silver, 59.5 bauxite (2 inputs), 67.5 copper oxide (2 inputs), 224.5 gold (2), 232.5 iron to ferric chloride (2, side entries), 388.5 coal (2, side entries), 400.5 stone (4). Their legs sit west of every top-row line except quartz, iron and copper.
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

All 34 inputs carry only the right ore and every consumer is working. Supply exceeds demand in every case (belts back up, many drills wait), so no blueprint starves. Total: about 13,600 belt, underground and splitter entities for the routing.

## Water and crude oil

Blueprints: `water pumps.txt` (192 `offshore-pump` on 16 painted water blocks, one `bob-pump-4` output) and `crude oil pumpjacks.txt` (64 `bob-pumpjack-3` on one `crude-oil` resource each, one `bob-pump-4` output).

- **Placement.** The water array stands where the blueprint was saved: x -747..-704, y -338..-297, exactly 30 tiles west of the stone patch and on the same row as the ore arrays. The oil array is 30 tiles west of the water array (x -810..-777, y -338..-309), shifted from its saved position (x -1030) to keep the same spacing and row.
- **Painting.** Water: the 7x7 interior of each 10x10 pump block (784 `water` tiles); the pumps stand on land at the block edges and face the water. Oil: one `crude-oil` resource (amount 300000, 100% yield) under each pumpjack centre. Pipes and pumps come from the blueprints.
- **Power.** One super substation per array (water pump at x -687, oil at x -793), chained by hand with two more in between; a chain of 21 more along x -741 and y 203 powers the inline pumps.
- **Pipes.** Continuous `pipe` everywhere; `pipe-to-ground` only where a belt or pipe is in the way (a hop is only allowed when the next tile is an obstacle and the whole obstructed run is skipped). The old infinity pipes at the five inputs are replaced by plain pipes.
  - Oil, 1,276 entities: down x -778 (468 tiles), east along y 159 (4 one-tile hops under the stone, coal, gold and iron legs) to the refinery input at (8.5, 159.5), then 31 tiles east along y 158 to the second input (38.5, 159.5).
  - Water, 1,613 entities: down x -705 (one hop under the oil row), east along y 248 (2 hops under legs) to (8.5, 248.5); a branch down x -2 (one hop under the coal row) and east along y 399/400 to (45.5, 413.5); a second branch east along y 410 (one hop under a coal drop) to (199.5, 413.5).
- **Pump 4 every 200 tiles.** At most 189 pipe entities (an underground pair counts two) between pumps. Oil: 6 inline pumps (x -777.5 at y -118 and 72, then y 159.5 at x -675, -482, -291, -101). Water: 8 inline pumps (x -704.5 at y -107 and 83, then y 248.5 at x -677, -485, -295, -105, then (-1.5, 335) and (114, 410.5) on the branches).
- **Check.** Crude oil or water arrives at every input pipe, all 14 inline pumps and both array pumps work, all 734 working machines of the factory keep working, and fluid production matches consumption.

## Lessons

- Do not route lines with a path-search tool: it produced short underground hops everywhere and ran between blueprints. Plan rows and legs by hand and use undergrounds only at obstacles.
- Check each input before replacing it: some chests have pipes directly above them (ferric chloride, carbon), so those inputs are entered from the side.
- Substations placed by `place_power` include trunk extras; keep only those that cover the arrays and keep the network wired.
- Lines 4 tiles apart looked too tight, and one belt per input made the 34-tile bands between rows impossible to widen. One belt per group of inputs plus a splitter per input solved both.
- A tap splitter reserves two tiles of the row (the row tile and the one below it); the branch starts on the tile below the splitter's second output.
