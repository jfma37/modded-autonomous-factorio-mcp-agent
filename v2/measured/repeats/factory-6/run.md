# Whole-chain run, 120 of 120 windows of 60 game seconds

Gates: **all passed**

- all 120 measurement windows completed: yes
- robot brain mean >= 0.995 /s: yes
- no block of 10 windows below 0.98 /s: yes
- every recipe at or above need (0.5% tolerance): yes
- no machine in no_power: yes
- power below 805 MW: yes

## Numbers

- Warm-up: 4 game min (0.98 /s reached), after the 10 min smoke test.
- Robot brain 4: mean 1.0001 /s, lowest window 0.95, highest 1.05, lowest 10-window block 0.9933; 7201 delivered.
- Power demand: mean 524.5 MW, min 514.7, max 535.4; lowest coal in any boiler 7.
- UPS: 1325 ticks per real second (22x real time), slowest window 1285.7; 350 s wall clock for warm-up and run; most players connected: 0.

## Recipes

| recipe | need crafts/s | mean | mean/need | windows below 99.5% | first such window |
|---|---|---|---|---|---|
| cp-processing-board | 32.000 | 31.916 | 0.9974 | 20 | 1 |
| bob-integrated-electronics | 67.200 | 67.054 | 0.9978 | 33 | 1 |
| bob-silicon-wafer | 75.400 | 75.249 | 0.9980 | 24 | 1 |
| bob-gilded-copper-cable | 24.000 | 23.960 | 0.9983 | 43 | 1 |
| bob-processing-electronics | 14.400 | 14.376 | 0.9983 | 42 | 1 |
| bob-solder | 61.800 | 61.702 | 0.9984 | 33 | 1 |
| bob-solder-alloy | 22.473 | 22.437 | 0.9984 | 28 | 1 |
| bob-electronic-components | 124.000 | 123.811 | 0.9985 | 13 | 1 |
| bob-tinned-copper-cable | 274.133 | 273.731 | 0.9985 | 22 | 1 |
| cp-advanced-processing-board | 18.000 | 17.974 | 0.9986 | 48 | 1 |
| copper-cable | 667.200 | 666.381 | 0.9988 | 23 | 1 |
| bob-basic-circuit-board | 104.000 | 103.886 | 0.9989 | 38 | 1 |
| bob-wooden-board | 52.000 | 51.943 | 0.9989 | 36 | 1 |
| plastic-bar | 108.600 | 108.475 | 0.9989 | 11 | 1 |
| bob-basic-electronic-components | 90.800 | 90.768 | 0.9996 | 23 | 1 |
| bob-robot-brain-4 | 1.000 | 1.000 | 1.0002 | 44 | 2 |
| advanced-circuit | 32.000 | 32.011 | 1.0003 | 14 | 2 |
| cp-advanced-circuit-board | 64.000 | 64.019 | 1.0003 | 10 | 2 |
| bob-advanced-processing-unit | 2.000 | 2.001 | 1.0004 | 46 | 3 |
| cp-electronic-circuit-board | 104.000 | 104.041 | 1.0004 | 37 | 3 |
| electronic-circuit | 104.000 | 104.043 | 1.0004 | 31 | 3 |
| processing-unit | 8.000 | 8.003 | 1.0004 | 22 | 3 |
| carbon | 45.400 | 45.521 | 1.0027 | 26 | 43 |
| bob-superior-circuit-board | 32.000 | 32.102 | 1.0032 | 9 | 20 |
| bob-circuit-board | 64.000 | 64.492 | 1.0077 | 5 | 2 |
| bob-synthetic-wood | 88.900 | 89.649 | 1.0084 | 12 | 58 |
| bob-resin-wood | 93.800 | 94.602 | 1.0086 | 12 | 53 |
| bob-multi-layer-circuit-board | 18.000 | 18.322 | 1.0179 | 26 | 49 |
| bob-phenolic-board | 32.000 | 32.572 | 1.0179 | 15 | 1 |
| bob-fibreglass-board | 25.000 | 25.468 | 1.0187 | 25 | 53 |
| bob-glass | 25.000 | 25.523 | 1.0209 | 0 | - |
| bob-silicon-nitride | 14.400 | 14.865 | 1.0323 | 0 | - |
| bob-silicon-powder | 14.400 | 15.400 | 1.0694 | 0 | - |
| bob-module-case | 1.000 | 1.200 | 1.2000 | 0 | - |

Idle time over all machines: 5.7%.

## Idle time per machine

| machine | not working | why |
|---|---|---|
| bob-chemical-plant-4 | 7.2% | full_output 7.2% |
| bob-electronics-machine-3 | 5.9% | full_output 4.1%, item_ingredient_shortage 1.8% |
| bob-assembling-machine-6 | 5.2% | full_output 4.9%, item_ingredient_shortage 0.3% |
| bob-electric-chemical-mixing-furnace-2 | 4.8% | full_output 3.7%, item_ingredient_shortage 1.0% |

## Idle time per recipe

| recipe | not working | why |
|---|---|---|
| bob-phenolic-board | 33.2% | full_output 26.5%, item_ingredient_shortage 6.7% |
| bob-gilded-copper-cable | 25.2% | full_output 23.4%, item_ingredient_shortage 1.8% |
| bob-fibreglass-board | 21.6% | item_ingredient_shortage 12.6%, full_output 9.0% |
| bob-robot-brain-4 | 17.0% | item_ingredient_shortage 17.0% |
| bob-solder | 9.2% | full_output 6.5%, item_ingredient_shortage 2.7% |
| plastic-bar | 9.0% | full_output 9.0% |
| bob-wooden-board | 7.8% | full_output 5.0%, item_ingredient_shortage 2.9% |
| cp-electronic-circuit-board | 7.6% | full_output 4.9%, item_ingredient_shortage 2.7% |
| bob-basic-circuit-board | 7.2% | full_output 7.0%, item_ingredient_shortage 0.3% |
| electronic-circuit | 7.2% | full_output 5.1%, item_ingredient_shortage 2.1% |
| bob-resin-wood | 7.0% | full_output 6.3%, item_ingredient_shortage 0.8% |
| bob-processing-electronics | 7.0% | full_output 6.8%, item_ingredient_shortage 0.2% |
| bob-solder-alloy | 6.5% | full_output 5.7%, item_ingredient_shortage 0.8% |
| cp-advanced-processing-board | 6.4% | full_output 4.5%, item_ingredient_shortage 1.8% |
| bob-advanced-processing-unit | 6.0% | item_ingredient_shortage 6.0% |
| advanced-circuit | 5.8% | item_ingredient_shortage 5.8% |
| bob-integrated-electronics | 5.8% | full_output 5.7%, item_ingredient_shortage 0.1% |
| bob-silicon-wafer | 5.7% | full_output 5.5%, item_ingredient_shortage 0.2% |
| bob-basic-electronic-components | 5.4% | full_output 4.7%, item_ingredient_shortage 0.8% |
| copper-cable | 5.3% | full_output 4.0%, item_ingredient_shortage 1.2% |
| cp-processing-board | 5.2% | full_output 4.0%, item_ingredient_shortage 1.3% |
| bob-tinned-copper-cable | 5.1% | full_output 4.4%, item_ingredient_shortage 0.7% |
| carbon | 5.0% | full_output 4.2%, item_ingredient_shortage 0.7% |
| bob-electronic-components | 5.0% | full_output 4.1%, item_ingredient_shortage 0.9% |
| bob-synthetic-wood | 4.9% | full_output 4.9% |
| processing-unit | 4.8% | item_ingredient_shortage 4.8% |
| cp-advanced-circuit-board | 4.8% | item_ingredient_shortage 4.8% |
| bob-multi-layer-circuit-board | 4.5% | full_output 4.2%, item_ingredient_shortage 0.3% |
| bob-superior-circuit-board | 4.4% | full_output 4.4%, item_ingredient_shortage 0.1% |
| bob-circuit-board | 4.1% | full_output 3.7%, item_ingredient_shortage 0.4% |
| bob-silicon-nitride | 3.5% | item_ingredient_shortage 2.3%, full_output 1.2% |
| bob-glass | 2.8% | full_output 2.8%, item_ingredient_shortage 0.0% |
| bob-module-case | 0.0% |  |
| bob-silicon-powder | 0.0% |  |

## Machines more than 2 points below the utilisation their recipe needs

186 of 1306. Grouped by block and recipe:

| block | recipe | machines | lowest utilisation | needed |
|---|---|---|---|---|
| 5:basic_components | bob-basic-electronic-components | 17 | 0.468 | 0.946 |
| 6:cp_electronic_board | cp-electronic-circuit-board | 16 | 0.844 | 0.929 |
| 3:wafer_slice | bob-silicon-wafer | 14 | 0.128 | 0.945 |
| 5:electronic_components | bob-electronic-components | 10 | 0.000 | 0.952 |
| 2:solder_slice | bob-solder-alloy | 9 | 0.349 | 0.936 |
| 2:solder_slice | bob-solder | 9 | 0.504 | 0.909 |
| 5:integrated_electronics | bob-integrated-electronics | 8 | 0.005 | 0.944 |
| 6:cp_advanced_board | cp-advanced-circuit-board | 8 | 0.117 | 0.952 |
| 1a:cable_slice_slice | copper-cable | 8 | 0.640 | 0.948 |
| 1a:cable_slice_slice | bob-tinned-copper-cable | 8 | 0.758 | 0.952 |
| 7:advanced_circuit | advanced-circuit | 7 | 0.125 | 0.941 |
| 4:slice4 | plastic-bar | 6 | 0.000 | 0.913 |
| 6:circuit_board | bob-circuit-board | 6 | 0.162 | 0.952 |
| 1b:cable_slice_1b | copper-cable | 5 | 0.561 | 0.948 |
| 4:slice4 | carbon | 5 | 0.614 | 0.946 |
| 4:slice4 | bob-resin-wood | 4 | 0.190 | 0.924 |
| 6:cp_processing_board | cp-processing-board | 4 | 0.487 | 0.952 |
| 6:cp_advanced_processing_board | cp-advanced-processing-board | 4 | 0.609 | 0.937 |
| 6:multi_layer_board | bob-multi-layer-circuit-board | 4 | 0.683 | 0.937 |
| 7:electronic_circuit | electronic-circuit | 4 | 0.720 | 0.929 |
| 6:wooden_board | bob-wooden-board | 4 | 0.840 | 0.929 |
| 6:basic_circuit_board | bob-basic-circuit-board | 3 | 0.244 | 0.929 |
| 5:processing_electronics | bob-processing-electronics | 3 | 0.293 | 0.933 |
| 4:slice4 | bob-silicon-nitride | 3 | 0.312 | 0.931 |
| 4:slice4 | bob-synthetic-wood | 3 | 0.536 | 0.941 |
| 6:superior_board | bob-superior-circuit-board | 2 | 0.086 | 0.952 |
| 7:processing_unit | processing-unit | 2 | 0.294 | 0.952 |
| 6:phenolic_board | bob-phenolic-board | 2 | 0.050 | 0.667 |
| 1b:cable_slice_1b | bob-gilded-copper-cable | 2 | 0.496 | 0.750 |
| 7:advanced_processing_unit | bob-advanced-processing-unit | 2 | 0.752 | 0.938 |
| 6:fibreglass_board | bob-fibreglass-board | 2 | 0.713 | 0.781 |
| 8:robot_brain_4 | bob-robot-brain-4 | 1 | 0.137 | 0.833 |
| 4:slice4 | bob-glass | 1 | 0.425 | 0.952 |

## Distributor outputs: belt tile in front of the consumer

238 outputs, 720 samples each (every 10 s). Empty in more than 1% of samples: 20.

| distributor | consumer | port | mean items on the tile (max 8) | samples empty |
|---|---|---|---|---|
| dist:bob-silicon-powder | 4:slice4 | in118 | 0.00 | 100.0% |
| dist:cp-advanced-circuit-board | pack13@7:advanced_circuit:27 | P | 0.06 | 94.2% |
| dist:processing-unit | 7:advanced_processing_unit | in15 | 0.48 | 52.6% |
| dist:plastic-bar | 5:electronic_components | in28 | 1.39 | 33.2% |
| dist:bob-advanced-processing-unit | pack15@8:robot_brain_4:7 | Q | 0.79 | 25.8% |
| dist:processing-unit | 7:advanced_processing_unit | in2 | 0.77 | 24.4% |
| dist:bob-wooden-board | 6:basic_circuit_board | in54 | 1.14 | 14.3% |
| dist:cp-advanced-circuit-board | pack12@7:advanced_circuit:14 | P | 1.48 | 12.5% |
| dist:plastic-bar | 5:electronic_components | in41 | 2.87 | 8.5% |
| dist:cp-advanced-circuit-board | pack12@7:advanced_circuit:13 | P | 1.50 | 6.4% |
| dist:bob-fibreglass-board | 6:superior_board | in2 | 3.27 | 6.0% |
| dist:bob-silicon-powder | 4:slice4 | in141 | 5.30 | 4.6% |
| dist:bob-phenolic-board | 6:circuit_board | in15 | 3.46 | 4.2% |
| dist:bob-fibreglass-board | 6:superior_board | in15 | 3.28 | 3.6% |
| dist:bob-silicon-powder | 4:slice4 | in131 | 4.98 | 3.6% |
| dist:bob-phenolic-board | 6:circuit_board | in2 | 3.36 | 3.5% |
| dist:advanced-circuit | 7:processing_unit | in8 | 1.82 | 2.9% |
| dist:bob-silicon-powder | 4:slice4 | in128 | 3.88 | 1.5% |
| dist:bob-circuit-board | pack4@6:cp_advanced_board:41 | P | 2.50 | 1.4% |
| dist:bob-resin | 6:phenolic_board | in6 | 4.18 | 1.1% |
