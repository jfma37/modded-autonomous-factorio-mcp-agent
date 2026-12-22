# Whole-chain run, 120 of 120 windows of 60 game seconds

Gates: **all passed**

- all 120 measurement windows completed: yes
- robot brain mean >= 0.995 /s: yes
- no block of 10 windows below 0.98 /s: yes
- every recipe at or above need (0.5% tolerance): yes
- no machine in no_power: yes
- power below 805 MW: yes

## Numbers

- Warm-up: 3 game min (0.98 /s reached), after the 10 min smoke test.
- Robot brain 4: mean 0.9986 /s, lowest window 0.95, highest 1.0333, lowest 10-window block 0.9883; 7190 delivered.
- Power demand: mean 524.1 MW, min 514.3, max 534.9; lowest coal in any boiler 7.
- UPS: 1217 ticks per real second (20x real time), slowest window 1075.9; 377 s wall clock for warm-up and run; most players connected: 0.

## Recipes

| recipe | need crafts/s | mean | mean/need | windows below 99.5% | first such window |
|---|---|---|---|---|---|
| bob-basic-circuit-board | 104.000 | 103.611 | 0.9963 | 40 | 1 |
| bob-processing-electronics | 14.400 | 14.347 | 0.9963 | 52 | 1 |
| bob-wooden-board | 52.000 | 51.806 | 0.9963 | 43 | 1 |
| bob-gilded-copper-cable | 24.000 | 23.913 | 0.9964 | 51 | 1 |
| cp-advanced-processing-board | 18.000 | 17.938 | 0.9965 | 53 | 1 |
| bob-solder | 61.800 | 61.605 | 0.9968 | 36 | 1 |
| bob-solder-alloy | 22.473 | 22.401 | 0.9968 | 39 | 1 |
| bob-integrated-electronics | 67.200 | 67.017 | 0.9973 | 38 | 1 |
| bob-silicon-wafer | 75.400 | 75.193 | 0.9973 | 35 | 1 |
| copper-cable | 667.200 | 665.452 | 0.9974 | 29 | 1 |
| bob-tinned-copper-cable | 274.133 | 273.499 | 0.9977 | 28 | 1 |
| bob-electronic-components | 124.000 | 123.731 | 0.9978 | 21 | 1 |
| bob-basic-electronic-components | 90.800 | 90.614 | 0.9980 | 30 | 1 |
| cp-electronic-circuit-board | 104.000 | 103.793 | 0.9980 | 38 | 1 |
| cp-processing-board | 32.000 | 31.940 | 0.9981 | 20 | 4 |
| bob-robot-brain-4 | 1.000 | 0.999 | 0.9986 | 47 | 1 |
| plastic-bar | 108.600 | 108.460 | 0.9987 | 16 | 1 |
| advanced-circuit | 32.000 | 31.963 | 0.9988 | 24 | 3 |
| bob-advanced-processing-unit | 2.000 | 1.998 | 0.9988 | 49 | 1 |
| cp-advanced-circuit-board | 64.000 | 63.923 | 0.9988 | 19 | 2 |
| electronic-circuit | 104.000 | 103.880 | 0.9988 | 37 | 3 |
| processing-unit | 8.000 | 7.991 | 0.9989 | 27 | 3 |
| carbon | 45.400 | 45.440 | 1.0009 | 23 | 8 |
| bob-superior-circuit-board | 32.000 | 32.196 | 1.0061 | 3 | 71 |
| bob-circuit-board | 64.000 | 64.415 | 1.0065 | 8 | 2 |
| bob-synthetic-wood | 88.900 | 89.512 | 1.0069 | 15 | 57 |
| bob-resin-wood | 93.800 | 94.504 | 1.0075 | 17 | 48 |
| bob-phenolic-board | 32.000 | 32.536 | 1.0167 | 19 | 2 |
| bob-multi-layer-circuit-board | 18.000 | 18.305 | 1.0169 | 34 | 45 |
| bob-fibreglass-board | 25.000 | 25.508 | 1.0203 | 23 | 58 |
| bob-glass | 25.000 | 25.561 | 1.0224 | 0 | - |
| bob-silicon-nitride | 14.400 | 14.867 | 1.0324 | 0 | - |
| bob-silicon-powder | 14.400 | 15.400 | 1.0694 | 0 | - |
| bob-module-case | 1.000 | 1.200 | 1.2000 | 0 | - |

Idle time over all machines: 5.8%.

## Idle time per machine

| machine | not working | why |
|---|---|---|
| bob-chemical-plant-4 | 7.0% | full_output 7.0% |
| bob-electronics-machine-3 | 5.9% | full_output 4.1%, item_ingredient_shortage 1.8% |
| bob-assembling-machine-6 | 5.2% | full_output 5.0%, item_ingredient_shortage 0.2% |
| bob-electric-chemical-mixing-furnace-2 | 5.1% | full_output 3.8%, item_ingredient_shortage 1.3% |

## Idle time per recipe

| recipe | not working | why |
|---|---|---|
| bob-phenolic-board | 32.8% | full_output 24.3%, item_ingredient_shortage 8.5% |
| bob-gilded-copper-cable | 25.6% | full_output 23.8%, item_ingredient_shortage 1.7% |
| bob-fibreglass-board | 19.7% | item_ingredient_shortage 11.3%, full_output 8.3% |
| bob-robot-brain-4 | 16.6% | item_ingredient_shortage 16.6% |
| bob-solder | 9.2% | full_output 6.4%, item_ingredient_shortage 2.8% |
| plastic-bar | 8.8% | full_output 8.8% |
| cp-electronic-circuit-board | 7.5% | full_output 4.8%, item_ingredient_shortage 2.7% |
| bob-basic-circuit-board | 7.5% | full_output 7.2%, item_ingredient_shortage 0.3% |
| electronic-circuit | 7.4% | full_output 5.3%, item_ingredient_shortage 2.1% |
| bob-wooden-board | 7.3% | full_output 3.9%, item_ingredient_shortage 3.4% |
| bob-processing-electronics | 7.0% | full_output 6.8%, item_ingredient_shortage 0.1% |
| bob-resin-wood | 6.9% | full_output 6.4%, item_ingredient_shortage 0.6% |
| bob-solder-alloy | 6.8% | full_output 5.8%, item_ingredient_shortage 1.0% |
| cp-advanced-processing-board | 6.6% | full_output 4.9%, item_ingredient_shortage 1.7% |
| bob-advanced-processing-unit | 6.2% | item_ingredient_shortage 6.2% |
| advanced-circuit | 6.0% | item_ingredient_shortage 6.0% |
| bob-integrated-electronics | 5.9% | full_output 5.8%, item_ingredient_shortage 0.1% |
| bob-silicon-wafer | 5.8% | full_output 5.6%, item_ingredient_shortage 0.1% |
| copper-cable | 5.5% | full_output 4.2%, item_ingredient_shortage 1.4% |
| carbon | 5.5% | full_output 4.6%, item_ingredient_shortage 0.9% |
| bob-basic-electronic-components | 5.3% | full_output 5.0%, item_ingredient_shortage 0.4% |
| bob-tinned-copper-cable | 5.2% | full_output 4.3%, item_ingredient_shortage 0.9% |
| bob-electronic-components | 5.0% | full_output 4.1%, item_ingredient_shortage 0.9% |
| processing-unit | 4.9% | item_ingredient_shortage 4.9% |
| cp-advanced-circuit-board | 4.9% | item_ingredient_shortage 4.9% |
| cp-processing-board | 4.8% | full_output 3.8%, item_ingredient_shortage 1.1% |
| bob-synthetic-wood | 4.7% | full_output 4.7% |
| bob-multi-layer-circuit-board | 4.6% | full_output 4.3%, item_ingredient_shortage 0.3% |
| bob-superior-circuit-board | 4.2% | full_output 4.1%, item_ingredient_shortage 0.1% |
| bob-circuit-board | 4.1% | full_output 3.8%, item_ingredient_shortage 0.4% |
| bob-silicon-nitride | 4.1% | item_ingredient_shortage 2.9%, full_output 1.2% |
| bob-glass | 2.6% | full_output 2.6%, item_ingredient_shortage 0.0% |
| bob-module-case | 0.0% |  |
| bob-silicon-powder | 0.0% |  |

## Machines more than 2 points below the utilisation their recipe needs

188 of 1306. Grouped by block and recipe:

| block | recipe | machines | lowest utilisation | needed |
|---|---|---|---|---|
| 5:basic_components | bob-basic-electronic-components | 18 | 0.418 | 0.946 |
| 6:cp_electronic_board | cp-electronic-circuit-board | 16 | 0.851 | 0.929 |
| 3:wafer_slice | bob-silicon-wafer | 15 | 0.043 | 0.945 |
| 2:solder_slice | bob-solder | 10 | 0.495 | 0.909 |
| 5:electronic_components | bob-electronic-components | 9 | 0.000 | 0.952 |
| 6:cp_advanced_board | cp-advanced-circuit-board | 9 | 0.145 | 0.952 |
| 5:integrated_electronics | bob-integrated-electronics | 8 | 0.008 | 0.944 |
| 2:solder_slice | bob-solder-alloy | 8 | 0.325 | 0.936 |
| 1a:cable_slice_slice | copper-cable | 8 | 0.640 | 0.948 |
| 1a:cable_slice_slice | bob-tinned-copper-cable | 8 | 0.756 | 0.952 |
| 7:advanced_circuit | advanced-circuit | 7 | 0.123 | 0.941 |
| 4:slice4 | plastic-bar | 6 | 0.002 | 0.913 |
| 6:circuit_board | bob-circuit-board | 6 | 0.150 | 0.952 |
| 1b:cable_slice_1b | copper-cable | 6 | 0.560 | 0.948 |
| 4:slice4 | bob-resin-wood | 4 | 0.167 | 0.924 |
| 6:cp_processing_board | cp-processing-board | 4 | 0.506 | 0.952 |
| 6:cp_advanced_processing_board | cp-advanced-processing-board | 4 | 0.597 | 0.937 |
| 4:slice4 | bob-silicon-nitride | 4 | 0.594 | 0.931 |
| 4:slice4 | carbon | 4 | 0.643 | 0.946 |
| 6:multi_layer_board | bob-multi-layer-circuit-board | 4 | 0.678 | 0.937 |
| 7:electronic_circuit | electronic-circuit | 4 | 0.678 | 0.929 |
| 6:wooden_board | bob-wooden-board | 4 | 0.835 | 0.929 |
| 6:basic_circuit_board | bob-basic-circuit-board | 3 | 0.227 | 0.929 |
| 5:processing_electronics | bob-processing-electronics | 3 | 0.282 | 0.933 |
| 4:slice4 | bob-synthetic-wood | 3 | 0.524 | 0.941 |
| 6:superior_board | bob-superior-circuit-board | 2 | 0.125 | 0.952 |
| 7:processing_unit | processing-unit | 2 | 0.291 | 0.952 |
| 6:phenolic_board | bob-phenolic-board | 2 | 0.050 | 0.667 |
| 1b:cable_slice_1b | bob-gilded-copper-cable | 2 | 0.493 | 0.750 |
| 7:advanced_processing_unit | bob-advanced-processing-unit | 2 | 0.746 | 0.938 |
| 8:robot_brain_4 | bob-robot-brain-4 | 1 | 0.109 | 0.833 |
| 4:slice4 | bob-glass | 1 | 0.456 | 0.952 |
| 6:fibreglass_board | bob-fibreglass-board | 1 | 0.655 | 0.781 |

## Distributor outputs: belt tile in front of the consumer

238 outputs, 720 samples each (every 10 s). Empty in more than 1% of samples: 19.

| distributor | consumer | port | mean items on the tile (max 8) | samples empty |
|---|---|---|---|---|
| dist:bob-silicon-powder | 4:slice4 | in118 | 0.00 | 100.0% |
| dist:processing-unit | 7:advanced_processing_unit | in15 | 0.47 | 54.2% |
| dist:processing-unit | 7:advanced_processing_unit | in2 | 0.61 | 39.7% |
| dist:plastic-bar | 5:electronic_components | in28 | 1.23 | 34.0% |
| dist:bob-advanced-processing-unit | pack15@8:robot_brain_4:7 | Q | 0.82 | 21.1% |
| dist:bob-wooden-board | 6:basic_circuit_board | in54 | 1.14 | 14.3% |
| dist:cp-advanced-circuit-board | pack13@7:advanced_circuit:27 | P | 1.95 | 6.7% |
| dist:bob-fibreglass-board | 6:superior_board | in15 | 3.20 | 6.1% |
| dist:bob-fibreglass-board | 6:superior_board | in2 | 3.12 | 5.8% |
| dist:bob-phenolic-board | 6:circuit_board | in2 | 3.36 | 4.9% |
| dist:bob-phenolic-board | 6:circuit_board | in15 | 3.43 | 4.6% |
| dist:plastic-bar | 5:electronic_components | in41 | 2.77 | 4.4% |
| dist:bob-silicon-powder | 4:slice4 | in128 | 3.77 | 3.3% |
| dist:bob-silicon-powder | 4:slice4 | in131 | 4.98 | 2.9% |
| dist:bob-circuit-board | pack4@6:cp_advanced_board:41 | P | 3.57 | 1.9% |
| dist:cp-advanced-circuit-board | pack12@7:advanced_circuit:14 | P | 1.27 | 1.5% |
| dist:bob-circuit-board | pack4@6:cp_advanced_board:13 | P | 6.16 | 1.5% |
| dist:bob-circuit-board | pack3@6:cp_advanced_board:42 | P | 3.01 | 1.4% |
| dist:bob-circuit-board | pack3@6:cp_advanced_board:14 | P | 7.17 | 1.2% |
