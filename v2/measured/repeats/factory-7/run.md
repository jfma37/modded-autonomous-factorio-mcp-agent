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
- Robot brain 4: mean 0.9994 /s, lowest window 0.95, highest 1.0667, lowest 10-window block 0.9917; 7196 delivered.
- Power demand: mean 524.3 MW, min 513.9, max 535.2; lowest coal in any boiler 7.
- UPS: 1243 ticks per real second (21x real time), slowest window 1092.4; 372 s wall clock for warm-up and run; most players connected: 0.

## Recipes

| recipe | need crafts/s | mean | mean/need | windows below 99.5% | first such window |
|---|---|---|---|---|---|
| bob-basic-circuit-board | 104.000 | 103.701 | 0.9971 | 38 | 1 |
| bob-wooden-board | 52.000 | 51.852 | 0.9971 | 40 | 1 |
| bob-gilded-copper-cable | 24.000 | 23.940 | 0.9975 | 41 | 1 |
| bob-processing-electronics | 14.400 | 14.364 | 0.9975 | 42 | 1 |
| bob-solder-alloy | 22.473 | 22.417 | 0.9975 | 34 | 1 |
| bob-solder | 61.800 | 61.649 | 0.9976 | 31 | 1 |
| cp-advanced-processing-board | 18.000 | 17.959 | 0.9977 | 46 | 1 |
| bob-integrated-electronics | 67.200 | 67.060 | 0.9979 | 27 | 1 |
| bob-silicon-wafer | 75.400 | 75.243 | 0.9979 | 27 | 1 |
| copper-cable | 667.200 | 665.902 | 0.9981 | 24 | 1 |
| bob-tinned-copper-cable | 274.133 | 273.655 | 0.9983 | 19 | 1 |
| cp-processing-board | 32.000 | 31.945 | 0.9983 | 19 | 1 |
| bob-electronic-components | 124.000 | 123.798 | 0.9984 | 10 | 1 |
| cp-electronic-circuit-board | 104.000 | 103.832 | 0.9984 | 39 | 3 |
| bob-basic-electronic-components | 90.800 | 90.662 | 0.9985 | 30 | 1 |
| plastic-bar | 108.600 | 108.527 | 0.9993 | 9 | 1 |
| bob-robot-brain-4 | 1.000 | 0.999 | 0.9994 | 43 | 3 |
| cp-advanced-circuit-board | 64.000 | 63.964 | 0.9994 | 19 | 2 |
| advanced-circuit | 32.000 | 31.984 | 0.9995 | 20 | 2 |
| processing-unit | 8.000 | 7.996 | 0.9995 | 27 | 3 |
| electronic-circuit | 104.000 | 103.963 | 0.9996 | 35 | 3 |
| bob-advanced-processing-unit | 2.000 | 2.000 | 0.9998 | 48 | 3 |
| carbon | 45.400 | 45.515 | 1.0025 | 23 | 47 |
| bob-superior-circuit-board | 32.000 | 32.165 | 1.0051 | 1 | 30 |
| bob-circuit-board | 64.000 | 64.439 | 1.0069 | 8 | 2 |
| bob-synthetic-wood | 88.900 | 89.545 | 1.0073 | 15 | 51 |
| bob-resin-wood | 93.800 | 94.512 | 1.0076 | 15 | 54 |
| bob-multi-layer-circuit-board | 18.000 | 18.305 | 1.0169 | 31 | 45 |
| bob-phenolic-board | 32.000 | 32.546 | 1.0171 | 23 | 1 |
| bob-fibreglass-board | 25.000 | 25.490 | 1.0196 | 25 | 50 |
| bob-glass | 25.000 | 25.537 | 1.0215 | 0 | - |
| bob-silicon-nitride | 14.400 | 14.864 | 1.0322 | 0 | - |
| bob-silicon-powder | 14.400 | 15.400 | 1.0694 | 0 | - |
| bob-module-case | 1.000 | 1.200 | 1.2000 | 0 | - |

Idle time over all machines: 5.8%.

## Idle time per machine

| machine | not working | why |
|---|---|---|
| bob-chemical-plant-4 | 7.3% | full_output 7.3% |
| bob-electronics-machine-3 | 5.9% | full_output 4.1%, item_ingredient_shortage 1.8% |
| bob-assembling-machine-6 | 5.2% | full_output 5.0%, item_ingredient_shortage 0.2% |
| bob-electric-chemical-mixing-furnace-2 | 5.0% | full_output 3.8%, item_ingredient_shortage 1.2% |

## Idle time per recipe

| recipe | not working | why |
|---|---|---|
| bob-phenolic-board | 33.9% | full_output 25.7%, item_ingredient_shortage 8.2% |
| bob-gilded-copper-cable | 24.0% | full_output 22.2%, item_ingredient_shortage 1.7% |
| bob-fibreglass-board | 20.8% | item_ingredient_shortage 10.4%, full_output 10.3% |
| bob-robot-brain-4 | 16.7% | item_ingredient_shortage 16.7% |
| bob-solder | 9.5% | full_output 6.7%, item_ingredient_shortage 2.8% |
| plastic-bar | 8.8% | full_output 8.8% |
| bob-wooden-board | 7.5% | full_output 4.3%, item_ingredient_shortage 3.3% |
| cp-electronic-circuit-board | 7.5% | full_output 4.6%, item_ingredient_shortage 2.9% |
| bob-basic-circuit-board | 7.3% | full_output 7.1%, item_ingredient_shortage 0.3% |
| bob-resin-wood | 7.0% | full_output 6.4%, item_ingredient_shortage 0.6% |
| bob-processing-electronics | 7.0% | full_output 6.7%, item_ingredient_shortage 0.3% |
| electronic-circuit | 6.8% | full_output 5.0%, item_ingredient_shortage 1.8% |
| cp-advanced-processing-board | 6.7% | full_output 4.7%, item_ingredient_shortage 1.9% |
| bob-solder-alloy | 6.7% | full_output 5.8%, item_ingredient_shortage 0.8% |
| advanced-circuit | 5.9% | item_ingredient_shortage 5.9% |
| bob-advanced-processing-unit | 5.8% | item_ingredient_shortage 5.8% |
| bob-integrated-electronics | 5.8% | full_output 5.7%, item_ingredient_shortage 0.1% |
| bob-silicon-wafer | 5.7% | full_output 5.6%, item_ingredient_shortage 0.1% |
| bob-basic-electronic-components | 5.5% | full_output 5.1%, item_ingredient_shortage 0.3% |
| copper-cable | 5.5% | full_output 4.0%, item_ingredient_shortage 1.5% |
| bob-synthetic-wood | 5.3% | full_output 5.3% |
| bob-tinned-copper-cable | 5.1% | full_output 4.2%, item_ingredient_shortage 0.9% |
| processing-unit | 5.0% | item_ingredient_shortage 5.0% |
| carbon | 5.0% | full_output 4.2%, item_ingredient_shortage 0.8% |
| cp-processing-board | 4.9% | full_output 3.5%, item_ingredient_shortage 1.4% |
| bob-electronic-components | 4.9% | full_output 4.0%, item_ingredient_shortage 0.9% |
| cp-advanced-circuit-board | 4.9% | item_ingredient_shortage 4.9% |
| bob-multi-layer-circuit-board | 4.7% | full_output 4.4%, item_ingredient_shortage 0.3% |
| bob-superior-circuit-board | 4.3% | full_output 4.1%, item_ingredient_shortage 0.1% |
| bob-circuit-board | 4.1% | full_output 3.7%, item_ingredient_shortage 0.4% |
| bob-silicon-nitride | 4.1% | item_ingredient_shortage 2.9%, full_output 1.2% |
| bob-glass | 2.7% | full_output 2.7% |
| bob-module-case | 0.0% |  |
| bob-silicon-powder | 0.0% |  |

## Machines more than 2 points below the utilisation their recipe needs

187 of 1306. Grouped by block and recipe:

| block | recipe | machines | lowest utilisation | needed |
|---|---|---|---|---|
| 5:basic_components | bob-basic-electronic-components | 17 | 0.404 | 0.946 |
| 6:cp_electronic_board | cp-electronic-circuit-board | 16 | 0.865 | 0.929 |
| 3:wafer_slice | bob-silicon-wafer | 14 | 0.117 | 0.945 |
| 5:electronic_components | bob-electronic-components | 10 | 0.000 | 0.952 |
| 2:solder_slice | bob-solder-alloy | 10 | 0.340 | 0.936 |
| 6:cp_advanced_board | cp-advanced-circuit-board | 9 | 0.185 | 0.952 |
| 2:solder_slice | bob-solder | 9 | 0.487 | 0.909 |
| 5:integrated_electronics | bob-integrated-electronics | 8 | 0.005 | 0.944 |
| 1a:cable_slice_slice | copper-cable | 8 | 0.635 | 0.948 |
| 1a:cable_slice_slice | bob-tinned-copper-cable | 8 | 0.758 | 0.952 |
| 7:advanced_circuit | advanced-circuit | 7 | 0.126 | 0.941 |
| 4:slice4 | plastic-bar | 6 | 0.001 | 0.913 |
| 6:circuit_board | bob-circuit-board | 6 | 0.153 | 0.952 |
| 1b:cable_slice_1b | copper-cable | 5 | 0.555 | 0.948 |
| 4:slice4 | bob-resin-wood | 4 | 0.200 | 0.924 |
| 6:cp_processing_board | cp-processing-board | 4 | 0.492 | 0.952 |
| 4:slice4 | bob-silicon-nitride | 4 | 0.594 | 0.931 |
| 6:cp_advanced_processing_board | cp-advanced-processing-board | 4 | 0.604 | 0.937 |
| 4:slice4 | carbon | 4 | 0.625 | 0.946 |
| 6:multi_layer_board | bob-multi-layer-circuit-board | 4 | 0.677 | 0.937 |
| 7:electronic_circuit | electronic-circuit | 4 | 0.723 | 0.929 |
| 6:wooden_board | bob-wooden-board | 4 | 0.854 | 0.929 |
| 6:basic_circuit_board | bob-basic-circuit-board | 3 | 0.236 | 0.929 |
| 5:processing_electronics | bob-processing-electronics | 3 | 0.289 | 0.933 |
| 4:slice4 | bob-synthetic-wood | 3 | 0.527 | 0.941 |
| 6:superior_board | bob-superior-circuit-board | 2 | 0.117 | 0.952 |
| 7:processing_unit | processing-unit | 2 | 0.320 | 0.952 |
| 6:phenolic_board | bob-phenolic-board | 2 | 0.050 | 0.667 |
| 1b:cable_slice_1b | bob-gilded-copper-cable | 2 | 0.495 | 0.750 |
| 7:advanced_processing_unit | bob-advanced-processing-unit | 2 | 0.750 | 0.938 |
| 8:robot_brain_4 | bob-robot-brain-4 | 1 | 0.108 | 0.833 |
| 4:slice4 | bob-glass | 1 | 0.429 | 0.952 |
| 6:fibreglass_board | bob-fibreglass-board | 1 | 0.674 | 0.781 |

## Distributor outputs: belt tile in front of the consumer

238 outputs, 720 samples each (every 10 s). Empty in more than 1% of samples: 20.

| distributor | consumer | port | mean items on the tile (max 8) | samples empty |
|---|---|---|---|---|
| dist:bob-silicon-powder | 4:slice4 | in118 | 0.00 | 100.0% |
| dist:processing-unit | 7:advanced_processing_unit | in2 | 0.25 | 75.3% |
| dist:cp-advanced-circuit-board | pack13@7:advanced_circuit:27 | P | 0.29 | 74.3% |
| dist:bob-advanced-processing-unit | pack15@8:robot_brain_4:7 | Q | 0.39 | 63.1% |
| dist:processing-unit | 7:advanced_processing_unit | in15 | 0.46 | 54.7% |
| dist:plastic-bar | 5:electronic_components | in28 | 1.21 | 35.3% |
| dist:cp-advanced-circuit-board | pack12@7:advanced_circuit:13 | P | 1.05 | 23.9% |
| dist:bob-wooden-board | 6:basic_circuit_board | in54 | 1.14 | 14.3% |
| dist:plastic-bar | 5:electronic_components | in41 | 2.75 | 8.8% |
| dist:advanced-circuit | 7:processing_unit | in8 | 1.83 | 7.6% |
| dist:bob-fibreglass-board | 6:superior_board | in2 | 3.23 | 7.1% |
| dist:bob-fibreglass-board | 6:superior_board | in15 | 3.24 | 6.8% |
| dist:cp-advanced-circuit-board | pack12@7:advanced_circuit:14 | P | 1.40 | 6.5% |
| dist:bob-circuit-board | pack3@6:cp_advanced_board:14 | P | 7.02 | 6.1% |
| dist:bob-phenolic-board | 6:circuit_board | in2 | 3.33 | 5.3% |
| dist:bob-phenolic-board | 6:circuit_board | in15 | 3.43 | 4.0% |
| dist:bob-silicon-powder | 4:slice4 | in128 | 3.80 | 2.9% |
| dist:bob-silicon-powder | 4:slice4 | in131 | 5.05 | 2.5% |
| dist:bob-circuit-board | pack4@6:cp_advanced_board:13 | P | 6.19 | 1.4% |
| dist:bob-circuit-board | pack4@6:cp_advanced_board:41 | P | 3.35 | 1.1% |
