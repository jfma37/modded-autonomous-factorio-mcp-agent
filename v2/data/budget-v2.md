# Port and belt budget v2

Measured inserter rates /s (pickup from belt, drop onto belt, kW at full duty): fast-inserter 12.4 / 12.5 / 24.3, bob-express-inserter 30.4 / 26.1 / 90.7, bob-express-bulk-inserter 38.2 / 32.0 / 226.5
Inserters, one set per machine (lower bound, shared ports not merged): {'fast-inserter': 4234, 'bob-express-inserter': 212}; inserter power at the design duty 36.9 MW
Ports needing more than one inserter: 0; recipes whose inserters exceed the machine perimeter: 0

## Boundary wall
| Item | Rate /s | Ultimate belts | Pipes at cap |
|---|---|---|---|
| petroleum-gas | 2280.6 |  | 3 |
| bob-chlorine | 1140.3 |  | 2 |
| heavy-oil | 933.45 |  | 1 |
| copper-plate | 862.76 | 12 |  |
| bob-ferric-chloride-solution | 693.0 |  | 1 |
| bob-tin-plate | 567.41 | 8 |  |
| sulfuric-acid | 546.0 |  | 1 |
| water | 238.35 |  | 1 |
| bob-nitrogen | 189.0 |  | 1 |
| iron-plate | 109.2 | 2 |  |
| bob-silicon-plate | 94.29 | 2 |  |
| bob-gold-plate | 84.0 | 2 |  |
| bob-aluminium-plate | 67.2 | 1 |  |
| bob-silver-plate | 57.2 | 1 |  |
| coal | 47.67 | 1 |  |
| bob-titanium-plate | 33.6 | 1 |  |
| bob-quartz | 26.25 | 1 |  |
| bob-nitric-acid | 10.5 |  | 1 |
| steel-plate | 1.05 | 1 |  |

## Item belts (dedicated belt = one item on both lanes)
| Item | Used /s | Dedicated belts | Lanes | Splitter taps | Consumers |
|---|---|---|---|---|---|
| copper-cable | 1401.12 | 19 | 38 | 3 | 4 |
| bob-basic-electronic-components | 953.4 | 13 | 26 | 3 | 4 |
| bob-tinned-copper-cable | 863.52 | 12 | 24 | 2 | 3 |
| copper-plate | 862.76 | 12 | 24 | 4 | 5 |
| bob-electronic-components | 651.0 | 9 | 18 | 2 | 3 |
| bob-silicon-wafer | 633.36 | 9 | 17 | 2 | 3 |
| bob-tin-plate | 567.41 | 8 | 16 | 2 | 3 |
| bob-integrated-electronics | 352.8 | 5 | 10 | 1 | 2 |
| bob-solder | 324.45 | 5 | 9 | 4 | 5 |
| bob-solder-alloy | 259.56 | 4 | 7 | 0 | 1 |
| plastic-bar | 228.06 | 4 | 7 | 3 | 4 |
| wood | 186.69 | 3 | 5 | 2 | 3 |
| electronic-circuit | 109.2 | 2 | 3 | 1 | 2 |
| cp-electronic-circuit-board | 109.2 | 2 | 3 | 0 | 1 |
| iron-plate | 109.2 | 2 | 3 | 0 | 1 |
| bob-basic-circuit-board | 109.2 | 2 | 3 | 0 | 1 |
| bob-wooden-board | 109.2 | 2 | 3 | 0 | 1 |
| bob-resin | 98.49 | 2 | 3 | 1 | 2 |
| carbon | 95.34 | 2 | 3 | 0 | 1 |
| bob-silicon-plate | 94.29 | 2 | 3 | 1 | 2 |
| bob-gold-plate | 84.0 | 2 | 3 | 2 | 3 |
| bob-processing-electronics | 75.6 | 2 | 3 | 0 | 1 |
| bob-gilded-copper-cable | 75.6 | 2 | 3 | 0 | 1 |
| cp-advanced-circuit-board | 67.2 | 1 | 2 | 0 | 1 |
| bob-aluminium-plate | 67.2 | 1 | 2 | 0 | 1 |
| bob-circuit-board | 67.2 | 1 | 2 | 0 | 1 |
| bob-phenolic-board | 67.2 | 1 | 2 | 0 | 1 |
| bob-silver-plate | 57.2 | 1 | 2 | 1 | 2 |
| bob-fibreglass-board | 52.5 | 1 | 2 | 1 | 2 |
| coal | 47.67 | 1 | 2 | 0 | 1 |
| advanced-circuit | 33.6 | 1 | 1 | 0 | 1 |
| cp-processing-board | 33.6 | 1 | 1 | 0 | 1 |
| bob-titanium-plate | 33.6 | 1 | 1 | 0 | 1 |
| bob-superior-circuit-board | 33.6 | 1 | 1 | 0 | 1 |
| bob-glass | 26.25 | 1 | 1 | 0 | 1 |
| bob-quartz | 26.25 | 1 | 1 | 0 | 1 |
| cp-advanced-processing-board | 18.9 | 1 | 1 | 0 | 1 |
| bob-multi-layer-circuit-board | 18.9 | 1 | 1 | 0 | 1 |
| bob-silicon-nitride | 15.12 | 1 | 1 | 0 | 1 |
| bob-silicon-powder | 15.12 | 1 | 1 | 0 | 1 |
| processing-unit | 8.4 | 1 | 1 | 1 | 2 |
| bob-advanced-processing-unit | 2.1 | 1 | 1 | 0 | 1 |
| bob-module-case | 1.05 | 1 | 1 | 0 | 1 |
| steel-plate | 1.05 | 1 | 1 | 0 | 1 |
| bob-robot-brain-4 | 0.0 | 0 | 0 | 0 | 0 |

## Ports above one inserter or one fast inserter
| Recipe | Port item | Rate /s per machine | Inserters |
|---|---|---|---|

## Per machine: inserters vs perimeter tiles
| Recipe | Machines | Inserters per machine | Perimeter tiles |
|---|---|---|---|
| bob-robot-brain-4 | 6 | 5 | 8 |
| processing-unit | 21 | 4 | 8 |
| advanced-circuit | 51 | 5 | 8 |
| electronic-circuit | 14 | 3 | 8 |
| cp-electronic-circuit-board | 28 | 4 | 8 |
| bob-basic-electronic-components | 96 | 3 | 8 |
| bob-tinned-copper-cable | 36 | 3 | 8 |
| copper-cable | 88 | 2 | 8 |
| carbon | 24 | 2 | 12 |
| bob-solder | 33 | 3 | 8 |
| bob-solder-alloy | 42 | 4 | 12 |
| bob-resin-wood | 29 | 2 | 12 |
| bob-synthetic-wood | 27 | 1 | 12 |
| bob-basic-circuit-board | 28 | 3 | 8 |
| bob-wooden-board | 7 | 2 | 8 |
| cp-advanced-circuit-board | 84 | 5 | 8 |
| bob-circuit-board | 84 | 4 | 8 |
| bob-phenolic-board | 5 | 3 | 8 |
| bob-electronic-components | 114 | 4 | 8 |
| plastic-bar | 33 | 1 | 12 |
| bob-silicon-wafer | 114 | 2 | 12 |
| cp-processing-board | 42 | 6 | 8 |
| bob-superior-circuit-board | 42 | 4 | 8 |
| bob-fibreglass-board | 4 | 3 | 8 |
| bob-glass | 21 | 2 | 12 |
| bob-integrated-electronics | 89 | 4 | 8 |
| bob-advanced-processing-unit | 8 | 5 | 8 |
| cp-advanced-processing-board | 24 | 7 | 8 |
| bob-multi-layer-circuit-board | 24 | 4 | 8 |
| bob-processing-electronics | 27 | 4 | 8 |
| bob-gilded-copper-cable | 4 | 3 | 8 |
| bob-silicon-nitride | 29 | 2 | 12 |
| bob-silicon-powder | 22 | 2 | 12 |
| bob-module-case | 3 | 3 | 8 |
