# Milestone 41: resource gathering

Replaces every temporary infinity chest and infinity pipe that fed the smelting and chemicals blueprints with real mining and pumping. Method, routing and lessons: [blueprints/resource-gathering/README.md](../../blueprints/resource-gathering/README.md).

| KPI | Value |
|---|---|
| Ore arrays | 11 (copper, iron, coal, stone, tin, lead, gold, quartz, silver, bauxite, rutile), each 72 x `bob-mining-drill-4` = 792 drills |
| Fluid arrays | water: 192 x `offshore-pump` (1 output); crude oil: 64 x `bob-pumpjack-3` (1 output) |
| Fed inputs | 34 ore inputs (each carries only its ore) and 5 fluid inputs (3 water, 2 oil) |
| Routing | about 13,600 belt, underground and splitter entities; 1,276 oil and 1,613 water pipe entities; 14 inline `bob-pump-4` |
| Supply vs demand | Ore supply exceeds demand in every case (belts back up, drills wait); no blueprint starves |
| Fed blueprints | All 734 working machines of the factory keep working; fluid production matches consumption |
| Blueprints | `blueprints/resource-gathering/` (`ore drilling.txt`, `water pumps.txt`, `crude oil pumpjacks.txt`) |
| Game | 2.1.25 (`factorio-testworld`) |
| Completed | 2026-12-09 |

## Ore results

| Array | Result |
|---|---|
| copper | 198.9 ore/s, 206.1 plate/s |
| iron | 35.0 plate/s |
| coal | 56.0 carbon/s |
| stone | 42.0 limestone/s |
| tin | 125.4 ore/s, 125.0 plate/s |
| lead | 50.0 plate/s |
| gold | 27.5 plate/s |
| quartz | 36.2 quartz/s, 26.3 silicon plate/s |
| silver | 10.0 plate/s |
| bauxite | 19.9 ore/s |
| rutile | 8.8 ore/s, 8.7 plate/s |

## Process in short

1. Paint the infinite ore patch, place the 72-drill array blueprint and insert the 8 modules per drill in the same step.
2. Arrays sit 300 tiles north of the factory on one row, 59 tiles apart, ordered so feed lines cross as little as possible.
3. Power: one super substation per array plus a trunk chain to the factory network.
4. Feed lines: one array belt per group of inputs, a splitter per input except the last, rows 8 tiles apart, undergrounds only at obstacles.
5. Fluids: continuous pipe, `pipe-to-ground` only at obstacles, a `bob-pump-4` at most every 200 tiles.
6. Check each input carries only the right resource and every consumer is working.
