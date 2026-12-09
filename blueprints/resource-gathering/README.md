# Resource gathering arrays

Replaces the temporary infinity chests that fed the smelting and chemicals blueprints with real mining. Everything is built in `factorio-testworld` (Editor Extensions scenario). Done so far: copper, iron, coal, stone, tin, lead, gold, quartz, silver, bauxite, rutile.

## The array blueprint

`ore drilling.txt`: 72 `bob-mining-drill-4` ("Electric mining drill 5": speed 8, 5x5 area, 8 module slots) in 4 columns of 18, two drills per belt tile row, 4 `bob-ultimate-transport-belt` outputs on the east edge. Footprint about 29 x 33 tiles. Each drill holds 8 `creative-mod_super-speed-module` (+2000% speed).

## Method (same for every ore)

1. **Patch:** paint the ore's *infinite* variant (`creative-mod_infinite-<ore>`), square brush 30, intensity 8000 (amount 8000 per tile), a little larger than the array.
2. **Array:** top-left of the first array is 90 tiles north and 90 tiles west of the top-left corner of "bobs copper plates-ores" (x -82, y -125). Each next array sits 30 tiles further west on the same row (pitch 59): copper x -82, iron -141, coal -200, stone -259, tin -318, lead -377, gold -436, quartz -495, silver -554, bauxite -613, rutile -672.
3. **Modules:** importing a blueprint by script does not fill its module requests, so the 8 modules are inserted into each drill in the same step as the import.
4. **Power:** Editor Extensions super substations in the gaps between arrays, wired to the one network (single infinity accumulator).
5. **Feed lines:** the 4 output belts leave east. The bottom belt turns south first, the next one a few tiles later, and so on (staircase), so lines never cross. Lines then run as rows with 4 tiles between parallel lines, and drop to the input points as vertical legs. The farthest target takes the upper row, so legs do not cross either. Undergrounds are used only to hop real obstacles (the copper trunk, or a blueprint edge at an input). The old chest and loader at each input is replaced by belts.
6. **Check:** every furnace/plant of the fed blueprint is working, the production rate equals the blueprint's nominal rate, and the belts at the inputs carry only the right ore.

## Results

| Array | Ore | Feeds | Result |
|---|---|---|---|
| copper | copper-ore | copper plates-ores (6 inputs), copper plates-oxide (2 inputs) via 4 splitters | 198 ore/s, 206 plate/s |
| iron | iron-ore | iron plates (2 inputs), ferric chloride (2 inputs) | 35.0 plate/s |
| coal | coal | carbon (2 inputs, 2 of the 4 array belts used) | 56.0 carbon/s |
| stone | stone | carbon dioxide and limestone (4 inputs) | 42.0 limestone/s |
| tin | bob-tin-ore | tin plates (4 inputs, one array belt each) | 125 ore/s, 124.95 plate/s |
| lead | bob-lead-ore | lead plates (2 inputs, 2 of the 4 array belts used) | 49.7 ore/s, 50.0 plate/s |
| gold | bob-gold-ore | gold plates (2 inputs, 2 of the 4 array belts used) | 27.8 ore/s, 27.5 plate/s |
| quartz | bob-quartz | quartz inputs (2 on the first row via the north bus, 1 on the second row via the band; 3 of the 4 array belts used) | 36.6 quartz/s, all consumers working |
| silver | bob-silver-ore | silver ore (1 input of the second row, 1 of the 4 array belts used) | 10.2 ore/s, furnaces working |
| bauxite | bob-bauxite-ore | bauxite ore (2 inputs of the second row, 2 of the 4 array belts used) | 20.1 ore/s, furnaces working |
| rutile | bob-rutile-ore | rutile ore (2 first-row inputs, 2 of the 4 array belts used) | 8.7 ore/s, consumers working |

Supply exceeds demand in every case (belts back up, many drills wait), so no blueprint starves.

### Tin: north bus
Farther-west arrays send their lines over the north instead of down the west side: each output belt turns north in the gap east of the array (legs 4 tiles apart, leftmost leg farthest north), runs east along rows y -131.5 to -143.5 above every other array, and drops straight down at its input x. No undergrounds were needed. Lead uses the same bus with its rows (y -147.5 and -151.5) north of the tin rows, so lines of different arrays never cross.

### Gold: west corridor
Gold feeds a mid-factory blueprint, so its two lines go down the west side (legs 4 tiles apart) and east along the free band at rows y 224.5 and 228.5, above the ferric rows. Each row hops under the stone, coal and ferric legs it has to cross (3 hops per row, each one underground pair); these are real crossings, not distance hops. The rows then drop into the two gold inputs from the north.

### Quartz and rutile: north bus, second tier
Quartz and rutile also take the north bus, on rows above lead (y -155.5 to -167.5). Rows are ordered by the x of their input, not by array, so no row passes over a leg that drops at a smaller x: q187 -167.5, q171 -163.5, r164 -159.5, r148 -155.5. The two rutile rows therefore have to cross the two quartz legs: one underground pair per row covers both legs (real crossing, 6 tiles).

### Silver and bauxite: west corridor, band rows
Silver and bauxite feed the second smelting row, so their lines go down the west side and east along the free band under the first row at rows y 43.5 (the third quartz line, farthest input at x 111.5), 47.5 (silver), 51.5 and 55.5 (bauxite). Row y 40.5 and above is blocked by the tin and lead furnaces at x 74 to 108, so the band starts at 43.5. Each row hops once under each of the gold, stone, coal, iron and copper leg groups it crosses (5 hops per row, real crossings), then drops to its input at y 70.5.

## Lessons

- Do not route lines with a path-search tool: it produced short underground hops everywhere and ran between blueprints. Plan rows and legs by hand and use undergrounds only at obstacles.
- Check each input before replacing it: some chests have pipes directly above them (ferric chloride, carbon), so those inputs are entered from the side.
- Substations placed by `place_power` include trunk extras; keep only those that cover the arrays and keep the network wired.
