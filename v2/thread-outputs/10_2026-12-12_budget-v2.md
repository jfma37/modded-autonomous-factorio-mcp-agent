# Port and belt budget v2

Measured inserter rates /s (pickup from belt, drop onto belt, kW at full duty): fast-inserter 12.4 / 12.5 / 24.3, bob-express-inserter 30.4 / 26.1 / 90.7, bob-express-bulk-inserter 38.2 / 32.0 / 226.5
Inserters, one set per machine (lower bound, shared ports not merged): {'fast-inserter': 4023, 'bob-express-inserter': 197}; inserter power at the design duty 35.0 MW
Ports needing more than one inserter: 0; recipes whose inserters exceed the machine perimeter: 0

## Boundary wall
| Item | Rate /s | Ultimate belts | Pipes at cap |
|---|---|---|---|
| petroleum-gas | 2172.0 |  | 3 |
| bob-chlorine | 1086.0 |  | 2 |
| heavy-oil | 889.0 |  | 1 |
| copper-plate | 821.67 | 11 |  |
| bob-ferric-chloride-solution | 660.0 |  | 1 |
| bob-tin-plate | 540.39 | 8 |  |
| sulfuric-acid | 520.0 |  | 1 |
| water | 227.0 |  | 1 |
| bob-nitrogen | 180.0 |  | 1 |
| iron-plate | 104.0 | 2 |  |
| bob-silicon-plate | 89.8 | 2 |  |
| bob-gold-plate | 80.0 | 2 |  |
| bob-aluminium-plate | 64.0 | 1 |  |
| bob-silver-plate | 54.47 | 1 |  |
| coal | 45.4 | 1 |  |
| bob-titanium-plate | 32.0 | 1 |  |
| bob-quartz | 25.0 | 1 |  |
| bob-nitric-acid | 10.0 |  | 1 |
| steel-plate | 1.0 | 1 |  |

## Item belts (dedicated belt = one item on both lanes)
| Item | Used /s | Dedicated belts | Lanes | Splitter taps | Consumers |
|---|---|---|---|---|---|
| copper-cable | 1334.4 | 18 | 36 | 3 | 4 |
| bob-basic-electronic-components | 908.0 | 13 | 25 | 3 | 4 |
| bob-tinned-copper-cable | 822.4 | 11 | 22 | 2 | 3 |
| copper-plate | 821.67 | 11 | 22 | 4 | 5 |
| bob-electronic-components | 620.0 | 9 | 17 | 2 | 3 |
| bob-silicon-wafer | 603.2 | 9 | 17 | 2 | 3 |
| bob-tin-plate | 540.39 | 8 | 15 | 2 | 3 |
| bob-integrated-electronics | 336.0 | 5 | 9 | 1 | 2 |
| bob-solder | 309.0 | 5 | 9 | 4 | 5 |
| bob-solder-alloy | 247.2 | 4 | 7 | 0 | 1 |
| plastic-bar | 217.2 | 3 | 6 | 3 | 4 |
| wood | 177.8 | 3 | 5 | 2 | 3 |
| electronic-circuit | 104.0 | 2 | 3 | 1 | 2 |
| cp-electronic-circuit-board | 104.0 | 2 | 3 | 0 | 1 |
| iron-plate | 104.0 | 2 | 3 | 0 | 1 |
| bob-basic-circuit-board | 104.0 | 2 | 3 | 0 | 1 |
| bob-wooden-board | 104.0 | 2 | 3 | 0 | 1 |
| bob-resin | 93.8 | 2 | 3 | 1 | 2 |
| carbon | 90.8 | 2 | 3 | 0 | 1 |
| bob-silicon-plate | 89.8 | 2 | 3 | 1 | 2 |
| bob-gold-plate | 80.0 | 2 | 3 | 2 | 3 |
| bob-processing-electronics | 72.0 | 1 | 2 | 0 | 1 |
| bob-gilded-copper-cable | 72.0 | 1 | 2 | 0 | 1 |
| cp-advanced-circuit-board | 64.0 | 1 | 2 | 0 | 1 |
| bob-aluminium-plate | 64.0 | 1 | 2 | 0 | 1 |
| bob-circuit-board | 64.0 | 1 | 2 | 0 | 1 |
| bob-phenolic-board | 64.0 | 1 | 2 | 0 | 1 |
| bob-silver-plate | 54.47 | 1 | 2 | 1 | 2 |
| bob-fibreglass-board | 50.0 | 1 | 2 | 1 | 2 |
| coal | 45.4 | 1 | 2 | 0 | 1 |
| advanced-circuit | 32.0 | 1 | 1 | 0 | 1 |
| cp-processing-board | 32.0 | 1 | 1 | 0 | 1 |
| bob-titanium-plate | 32.0 | 1 | 1 | 0 | 1 |
| bob-superior-circuit-board | 32.0 | 1 | 1 | 0 | 1 |
| bob-glass | 25.0 | 1 | 1 | 0 | 1 |
| bob-quartz | 25.0 | 1 | 1 | 0 | 1 |
| cp-advanced-processing-board | 18.0 | 1 | 1 | 0 | 1 |
| bob-multi-layer-circuit-board | 18.0 | 1 | 1 | 0 | 1 |
| bob-silicon-nitride | 14.4 | 1 | 1 | 0 | 1 |
| bob-silicon-powder | 14.4 | 1 | 1 | 0 | 1 |
| processing-unit | 8.0 | 1 | 1 | 1 | 2 |
| bob-advanced-processing-unit | 2.0 | 1 | 1 | 0 | 1 |
| bob-module-case | 1.0 | 1 | 1 | 0 | 1 |
| steel-plate | 1.0 | 1 | 1 | 0 | 1 |
| bob-robot-brain-4 | 0.0 | 0 | 0 | 0 | 0 |

## Ports above one inserter or one fast inserter
| Recipe | Port item | Rate /s per machine | Inserters |
|---|---|---|---|

## Per machine: inserters vs perimeter tiles
| Recipe | Machines | Inserters per machine | Perimeter tiles |
|---|---|---|---|
| bob-robot-brain-4 | 5 | 5 | 8 |
| processing-unit | 20 | 4 | 8 |
| advanced-circuit | 48 | 5 | 8 |
| electronic-circuit | 13 | 3 | 8 |
| cp-electronic-circuit-board | 26 | 4 | 8 |
| bob-basic-electronic-components | 91 | 3 | 8 |
| bob-tinned-copper-cable | 35 | 3 | 8 |
| copper-cable | 84 | 2 | 8 |
| carbon | 23 | 2 | 12 |
| bob-solder | 31 | 3 | 8 |
| bob-solder-alloy | 40 | 4 | 12 |
| bob-resin-wood | 27 | 2 | 12 |
| bob-synthetic-wood | 26 | 1 | 12 |
| bob-basic-circuit-board | 26 | 3 | 8 |
| bob-wooden-board | 7 | 2 | 8 |
| cp-advanced-circuit-board | 80 | 5 | 8 |
| bob-circuit-board | 80 | 4 | 8 |
| bob-phenolic-board | 4 | 3 | 8 |
| bob-electronic-components | 109 | 4 | 8 |
| plastic-bar | 32 | 1 | 12 |
| bob-silicon-wafer | 108 | 2 | 12 |
| cp-processing-board | 40 | 6 | 8 |
| bob-superior-circuit-board | 40 | 4 | 8 |
| bob-fibreglass-board | 4 | 3 | 8 |
| bob-glass | 20 | 2 | 12 |
| bob-integrated-electronics | 84 | 4 | 8 |
| bob-advanced-processing-unit | 8 | 5 | 8 |
| cp-advanced-processing-board | 23 | 7 | 8 |
| bob-multi-layer-circuit-board | 23 | 4 | 8 |
| bob-processing-electronics | 26 | 4 | 8 |
| bob-gilded-copper-cable | 3 | 3 | 8 |
| bob-silicon-nitride | 27 | 2 | 12 |
| bob-silicon-powder | 21 | 2 | 12 |
| bob-module-case | 3 | 3 | 8 |
