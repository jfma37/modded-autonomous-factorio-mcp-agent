# Whole-chain run, 120 windows of 60 game seconds

Gates: **NOT all passed**

- robot brain mean >= 0.995 /s: yes
- no block of 10 windows below 0.98 /s: yes
- every recipe at or above need (0.5% tolerance): NO
- no machine in no_power: yes
- power below 805 MW: yes

## Numbers

- Warm-up: 3 game min (0.98 /s reached), after the 10 min smoke test.
- Robot brain 4: mean 0.9961 /s, lowest window 0.9167, highest 1.05, lowest 10-window block 0.9867; 7172 delivered.
- Power demand: mean 523.1 MW, min 509.2, max 531.9; lowest coal in any boiler 7.
- UPS: 1248 ticks per real second (21x real time), slowest window 1092.8; 370 s wall clock for warm-up and run; most players connected: 0.

## Recipes

| recipe | need crafts/s | mean | mean/need | windows below 99.5% | first such window |
|---|---|---|---|---|---|
| bob-basic-circuit-board | 104.000 | 102.858 | 0.9890 | 112 | 1 |
| bob-wooden-board | 52.000 | 51.468 | 0.9898 | 101 | 1 |
| cp-electronic-circuit-board | 104.000 | 102.956 | 0.9900 | 116 | 1 |
| bob-solder-alloy | 22.473 | 22.308 | 0.9927 | 68 | 1 |
| bob-solder | 61.800 | 61.352 | 0.9928 | 61 | 1 |
| bob-basic-electronic-components | 90.800 | 90.153 | 0.9929 | 84 | 1 |
| copper-cable | 667.200 | 662.938 | 0.9936 | 54 | 1 |
| bob-gilded-copper-cable | 24.000 | 23.854 | 0.9939 | 60 | 1 |
| bob-processing-electronics | 14.400 | 14.312 | 0.9939 | 53 | 1 |
| cp-advanced-processing-board | 18.000 | 17.896 | 0.9942 | 49 | 1 |
| bob-integrated-electronics | 67.200 | 66.852 | 0.9948 | 53 | 1 |
| bob-tinned-copper-cable | 274.133 | 272.722 | 0.9949 | 45 | 1 |
| bob-silicon-wafer | 75.400 | 75.025 | 0.9950 | 50 | 1 |
| electronic-circuit | 104.000 | 103.556 | 0.9957 | 71 | 3 |
| bob-electronic-components | 124.000 | 123.484 | 0.9958 | 48 | 1 |
| cp-processing-board | 32.000 | 31.870 | 0.9959 | 48 | 1 |
| bob-robot-brain-4 | 1.000 | 0.996 | 0.9961 | 53 | 1 |
| plastic-bar | 108.600 | 108.216 | 0.9965 | 29 | 1 |
| bob-advanced-processing-unit | 2.000 | 1.993 | 0.9966 | 50 | 3 |
| advanced-circuit | 32.000 | 31.905 | 0.9970 | 38 | 2 |
| cp-advanced-circuit-board | 64.000 | 63.807 | 0.9970 | 40 | 2 |
| processing-unit | 8.000 | 7.976 | 0.9970 | 41 | 3 |
| carbon | 45.400 | 45.307 | 0.9980 | 32 | 2 |
| bob-superior-circuit-board | 32.000 | 32.081 | 1.0025 | 25 | 42 |
| bob-synthetic-wood | 88.900 | 89.147 | 1.0028 | 44 | 55 |
| bob-circuit-board | 64.000 | 64.194 | 1.0030 | 28 | 2 |
| bob-resin-wood | 93.800 | 94.199 | 1.0043 | 36 | 52 |
| bob-multi-layer-circuit-board | 18.000 | 18.248 | 1.0138 | 41 | 43 |
| bob-phenolic-board | 32.000 | 32.456 | 1.0142 | 33 | 2 |
| bob-fibreglass-board | 25.000 | 25.443 | 1.0177 | 37 | 52 |
| bob-glass | 25.000 | 25.518 | 1.0207 | 3 | 71 |
| bob-silicon-nitride | 14.400 | 14.858 | 1.0318 | 0 | - |
| bob-silicon-powder | 14.400 | 15.400 | 1.0694 | 0 | - |
| bob-module-case | 1.000 | 1.200 | 1.2000 | 0 | - |

Idle time over all machines: 6.1%.

## Idle time per machine

| machine | not working | why |
|---|---|---|
| bob-chemical-plant-4 | 7.2% | full_output 7.2% |
| bob-electronics-machine-3 | 6.2% | full_output 4.2%, item_ingredient_shortage 2.0% |
| bob-assembling-machine-6 | 5.4% | full_output 5.1%, item_ingredient_shortage 0.3% |
| bob-electric-chemical-mixing-furnace-2 | 5.1% | full_output 4.2%, item_ingredient_shortage 0.9% |

## Idle time per recipe

| recipe | not working | why |
|---|---|---|
| bob-phenolic-board | 31.8% | full_output 25.3%, item_ingredient_shortage 6.5% |
| bob-gilded-copper-cable | 25.5% | full_output 24.2%, item_ingredient_shortage 1.3% |
| bob-fibreglass-board | 20.2% | full_output 11.2%, item_ingredient_shortage 8.9% |
| bob-robot-brain-4 | 16.9% | item_ingredient_shortage 16.9% |
| bob-solder | 9.9% | full_output 6.9%, item_ingredient_shortage 3.0% |
| plastic-bar | 9.1% | full_output 9.1% |
| bob-basic-circuit-board | 8.2% | full_output 7.2%, item_ingredient_shortage 1.1% |
| bob-wooden-board | 7.8% | full_output 5.4%, item_ingredient_shortage 2.4% |
| cp-electronic-circuit-board | 7.5% | item_ingredient_shortage 6.8%, full_output 0.7% |
| electronic-circuit | 7.3% | item_ingredient_shortage 5.3%, full_output 2.0% |
| bob-resin-wood | 7.2% | full_output 6.7%, item_ingredient_shortage 0.5% |
| bob-advanced-processing-unit | 7.1% | item_ingredient_shortage 7.1% |
| bob-processing-electronics | 7.1% | full_output 6.9%, item_ingredient_shortage 0.2% |
| bob-solder-alloy | 7.0% | full_output 6.3%, item_ingredient_shortage 0.8% |
| cp-advanced-processing-board | 6.8% | full_output 5.4%, item_ingredient_shortage 1.4% |
| bob-basic-electronic-components | 6.3% | full_output 5.9%, item_ingredient_shortage 0.3% |
| bob-integrated-electronics | 6.1% | full_output 6.0%, item_ingredient_shortage 0.1% |
| advanced-circuit | 6.0% | item_ingredient_shortage 6.0% |
| bob-silicon-wafer | 6.0% | full_output 5.7%, item_ingredient_shortage 0.2% |
| copper-cable | 5.9% | full_output 4.5%, item_ingredient_shortage 1.4% |
| carbon | 5.6% | full_output 5.2%, item_ingredient_shortage 0.4% |
| bob-tinned-copper-cable | 5.4% | full_output 4.7%, item_ingredient_shortage 0.7% |
| bob-electronic-components | 5.2% | full_output 4.3%, item_ingredient_shortage 0.9% |
| processing-unit | 5.1% | item_ingredient_shortage 5.1% |
| cp-advanced-circuit-board | 5.1% | item_ingredient_shortage 5.1% |
| cp-processing-board | 5.0% | full_output 3.8%, item_ingredient_shortage 1.2% |
| bob-multi-layer-circuit-board | 4.9% | full_output 4.6%, item_ingredient_shortage 0.3% |
| bob-synthetic-wood | 4.9% | full_output 4.9% |
| bob-superior-circuit-board | 4.6% | full_output 4.2%, item_ingredient_shortage 0.3% |
| bob-circuit-board | 4.5% | full_output 4.2%, item_ingredient_shortage 0.3% |
| bob-silicon-nitride | 3.5% | item_ingredient_shortage 2.3%, full_output 1.2% |
| bob-glass | 2.8% | full_output 2.8%, item_ingredient_shortage 0.0% |
| bob-module-case | 0.0% |  |
| bob-silicon-powder | 0.0% |  |

## Machines more than 2 points below the utilisation their recipe needs

189 of 1306. Grouped by block and recipe:

| block | recipe | machines | lowest utilisation | needed |
|---|---|---|---|---|
| 3:wafer_slice | bob-silicon-wafer | 15 | 0.010 | 0.945 |
| 5:basic_components | bob-basic-electronic-components | 13 | 0.429 | 0.946 |
| 5:electronic_components | bob-electronic-components | 11 | 0.000 | 0.952 |
| 6:cp_advanced_board | cp-advanced-circuit-board | 11 | 0.209 | 0.952 |
| 6:circuit_board | bob-circuit-board | 9 | 0.002 | 0.952 |
| 2:solder_slice | bob-solder-alloy | 9 | 0.361 | 0.936 |
| 2:solder_slice | bob-solder | 9 | 0.414 | 0.909 |
| 5:integrated_electronics | bob-integrated-electronics | 8 | 0.005 | 0.944 |
| 7:advanced_circuit | advanced-circuit | 8 | 0.193 | 0.941 |
| 1a:cable_slice_slice | copper-cable | 8 | 0.576 | 0.948 |
| 6:cp_processing_board | cp-processing-board | 8 | 0.602 | 0.952 |
| 1a:cable_slice_slice | bob-tinned-copper-cable | 7 | 0.632 | 0.952 |
| 6:cp_electronic_board | cp-electronic-circuit-board | 7 | 0.669 | 0.929 |
| 4:slice4 | plastic-bar | 6 | 0.054 | 0.913 |
| 1b:cable_slice_1b | copper-cable | 6 | 0.539 | 0.948 |
| 6:superior_board | bob-superior-circuit-board | 4 | 0.092 | 0.952 |
| 4:slice4 | bob-resin-wood | 4 | 0.139 | 0.924 |
| 5:processing_electronics | bob-processing-electronics | 4 | 0.267 | 0.933 |
| 6:basic_circuit_board | bob-basic-circuit-board | 4 | 0.332 | 0.929 |
| 4:slice4 | bob-synthetic-wood | 4 | 0.494 | 0.941 |
| 6:cp_advanced_processing_board | cp-advanced-processing-board | 4 | 0.584 | 0.937 |
| 7:electronic_circuit | electronic-circuit | 4 | 0.640 | 0.929 |
| 6:multi_layer_board | bob-multi-layer-circuit-board | 4 | 0.667 | 0.937 |
| 6:wooden_board | bob-wooden-board | 4 | 0.861 | 0.929 |
| 6:phenolic_board | bob-phenolic-board | 3 | 0.015 | 0.667 |
| 4:slice4 | carbon | 3 | 0.407 | 0.946 |
| 4:slice4 | bob-silicon-nitride | 3 | 0.469 | 0.931 |
| 7:processing_unit | processing-unit | 2 | 0.286 | 0.952 |
| 1b:cable_slice_1b | bob-gilded-copper-cable | 2 | 0.490 | 0.750 |
| 7:advanced_processing_unit | bob-advanced-processing-unit | 2 | 0.735 | 0.938 |
| 8:robot_brain_4 | bob-robot-brain-4 | 1 | 0.117 | 0.833 |
| 4:slice4 | bob-glass | 1 | 0.435 | 0.952 |
| 6:fibreglass_board | bob-fibreglass-board | 1 | 0.597 | 0.781 |

## Distributor outputs: belt tile in front of the consumer

238 outputs, 720 samples each (every 10 s). Empty in more than 1% of samples: 22.

| distributor | consumer | port | mean items on the tile (max 8) | samples empty |
|---|---|---|---|---|
| dist:bob-silicon-powder | 4:slice4 | in118 | 0.00 | 100.0% |
| dist:bob-advanced-processing-unit | pack15@8:robot_brain_4:7 | Q | 0.04 | 96.0% |
| dist:bob-circuit-board | pack3@6:cp_advanced_board:28 | P | 0.09 | 94.7% |
| dist:cp-advanced-circuit-board | pack12@7:advanced_circuit:0 | P | 0.26 | 75.3% |
| dist:cp-advanced-circuit-board | pack12@7:advanced_circuit:13 | P | 0.37 | 66.0% |
| dist:cp-advanced-circuit-board | pack12@7:advanced_circuit:14 | P | 0.58 | 43.8% |
| dist:processing-unit | 7:advanced_processing_unit | in15 | 0.75 | 38.6% |
| dist:plastic-bar | 5:electronic_components | in41 | 1.32 | 34.4% |
| dist:processing-unit | 7:advanced_processing_unit | in2 | 0.72 | 29.4% |
| dist:plastic-bar | 5:electronic_components | in28 | 2.33 | 20.6% |
| dist:advanced-circuit | 7:processing_unit | in8 | 2.45 | 15.3% |
| dist:bob-circuit-board | pack3@6:cp_advanced_board:0 | P | 3.44 | 7.8% |
| dist:bob-silicon-powder | 4:slice4 | in131 | 4.96 | 6.8% |
| dist:bob-silicon-powder | 4:slice4 | in128 | 3.74 | 6.5% |
| dist:bob-circuit-board | pack3@6:cp_advanced_board:42 | P | 0.95 | 5.4% |
| dist:bob-fibreglass-board | 6:superior_board | in15 | 3.31 | 5.0% |
| dist:bob-wooden-board | 6:basic_circuit_board | in54 | 1.80 | 4.9% |
| dist:bob-fibreglass-board | 6:superior_board | in2 | 3.20 | 4.6% |
| dist:bob-resin | 6:phenolic_board | in6 | 2.18 | 3.9% |
| dist:bob-phenolic-board | 6:circuit_board | in2 | 3.45 | 3.2% |
| dist:bob-phenolic-board | 6:circuit_board | in15 | 3.58 | 2.4% |
| dist:cp-electronic-circuit-board | 7:electronic_circuit | in17 | 2.34 | 1.1% |
