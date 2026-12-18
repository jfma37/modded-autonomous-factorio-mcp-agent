# Whole-chain run, 120 windows of 60 game seconds

Gates: **NOT all passed**

- robot brain mean >= 0.995 /s: NO
- no block of 10 windows below 0.98 /s: NO
- every recipe at or above need (0.5% tolerance): NO
- no machine in no_power: yes
- power below 805 MW: yes

## Numbers

- Warm-up: 3 game min (0.98 /s reached), after the 10 min smoke test.
- Robot brain 4: mean 0.9868 /s, lowest window 0.9333, highest 1.05, lowest 10-window block 0.965; 7105 delivered.
- Power demand: mean 523.9 MW, min 514.0, max 532.0; lowest coal in any boiler 7.
- UPS: 1339 ticks per real second (22x real time), slowest window 1306.5; 343 s wall clock for warm-up and run; most players connected: 0.

## Recipes

| recipe | need crafts/s | mean | mean/need | windows below 99.5% | first such window |
|---|---|---|---|---|---|
| bob-gilded-copper-cable | 24.000 | 23.629 | 0.9845 | 77 | 1 |
| bob-processing-electronics | 14.400 | 14.177 | 0.9845 | 77 | 1 |
| cp-advanced-processing-board | 18.000 | 17.725 | 0.9847 | 80 | 1 |
| bob-robot-brain-4 | 1.000 | 0.987 | 0.9868 | 73 | 3 |
| bob-advanced-processing-unit | 2.000 | 1.974 | 0.9869 | 78 | 3 |
| bob-basic-circuit-board | 104.000 | 102.885 | 0.9893 | 112 | 1 |
| cp-electronic-circuit-board | 104.000 | 102.933 | 0.9897 | 117 | 1 |
| bob-wooden-board | 52.000 | 51.484 | 0.9901 | 97 | 1 |
| bob-solder | 61.800 | 61.352 | 0.9927 | 80 | 1 |
| bob-solder-alloy | 22.473 | 22.308 | 0.9927 | 76 | 1 |
| bob-integrated-electronics | 67.200 | 66.747 | 0.9933 | 75 | 1 |
| bob-basic-electronic-components | 90.800 | 90.259 | 0.9940 | 36 | 1 |
| bob-silicon-wafer | 75.400 | 74.950 | 0.9940 | 70 | 1 |
| copper-cable | 667.200 | 663.365 | 0.9943 | 50 | 1 |
| electronic-circuit | 104.000 | 103.526 | 0.9954 | 80 | 3 |
| bob-tinned-copper-cable | 274.133 | 272.954 | 0.9957 | 42 | 1 |
| bob-electronic-components | 124.000 | 123.787 | 0.9983 | 7 | 2 |
| cp-processing-board | 32.000 | 31.992 | 0.9998 | 13 | 3 |
| carbon | 45.400 | 45.408 | 1.0002 | 24 | 3 |
| plastic-bar | 108.600 | 108.643 | 1.0004 | 34 | 3 |
| advanced-circuit | 32.000 | 32.086 | 1.0027 | 7 | 2 |
| cp-advanced-circuit-board | 64.000 | 64.172 | 1.0027 | 6 | 2 |
| processing-unit | 8.000 | 8.022 | 1.0027 | 10 | 2 |
| bob-synthetic-wood | 88.900 | 89.433 | 1.0060 | 10 | 75 |
| bob-resin-wood | 93.800 | 94.480 | 1.0072 | 15 | 57 |
| bob-superior-circuit-board | 32.000 | 32.383 | 1.0120 | 1 | 51 |
| bob-multi-layer-circuit-board | 18.000 | 18.221 | 1.0123 | 57 | 57 |
| bob-circuit-board | 64.000 | 64.797 | 1.0125 | 6 | 2 |
| bob-phenolic-board | 32.000 | 32.698 | 1.0218 | 8 | 1 |
| bob-fibreglass-board | 25.000 | 25.559 | 1.0224 | 42 | 67 |
| bob-glass | 25.000 | 25.637 | 1.0255 | 36 | 73 |
| bob-silicon-nitride | 14.400 | 14.825 | 1.0295 | 4 | 117 |
| bob-silicon-powder | 14.400 | 15.386 | 1.0685 | 0 | - |
| bob-module-case | 1.000 | 1.200 | 1.2000 | 0 | - |

Idle time over all machines: 5.9%.

## Idle time per machine

| machine | not working | why |
|---|---|---|
| bob-chemical-plant-4 | 7.6% | full_output 7.6% |
| bob-electronics-machine-3 | 6.0% | full_output 4.1%, item_ingredient_shortage 1.9% |
| bob-assembling-machine-6 | 5.4% | full_output 5.2%, item_ingredient_shortage 0.3% |
| bob-electric-chemical-mixing-furnace-2 | 5.0% | full_output 4.1%, item_ingredient_shortage 0.9% |

## Idle time per recipe

| recipe | not working | why |
|---|---|---|
| bob-phenolic-board | 32.4% | full_output 26.1%, item_ingredient_shortage 6.4% |
| bob-gilded-copper-cable | 26.5% | full_output 24.7%, item_ingredient_shortage 1.7% |
| bob-robot-brain-4 | 17.8% | item_ingredient_shortage 17.8% |
| bob-fibreglass-board | 17.6% | item_ingredient_shortage 9.7%, full_output 7.9% |
| bob-solder | 10.3% | full_output 7.3%, item_ingredient_shortage 3.0% |
| plastic-bar | 8.8% | full_output 8.8% |
| bob-processing-electronics | 8.3% | full_output 8.0%, item_ingredient_shortage 0.3% |
| electronic-circuit | 8.1% | item_ingredient_shortage 6.6%, full_output 1.5% |
| bob-basic-circuit-board | 8.1% | full_output 7.1%, item_ingredient_shortage 1.0% |
| cp-electronic-circuit-board | 8.0% | item_ingredient_shortage 7.2%, full_output 0.8% |
| bob-wooden-board | 7.7% | full_output 4.4%, item_ingredient_shortage 3.3% |
| cp-advanced-processing-board | 7.7% | full_output 6.0%, item_ingredient_shortage 1.8% |
| bob-solder-alloy | 7.0% | full_output 6.2%, item_ingredient_shortage 0.8% |
| bob-advanced-processing-unit | 6.9% | item_ingredient_shortage 6.9% |
| bob-resin-wood | 6.9% | full_output 6.2%, item_ingredient_shortage 0.7% |
| bob-integrated-electronics | 6.3% | full_output 6.2%, item_ingredient_shortage 0.1% |
| bob-synthetic-wood | 6.2% | full_output 6.2% |
| bob-silicon-wafer | 6.1% | full_output 5.9%, item_ingredient_shortage 0.2% |
| copper-cable | 6.0% | full_output 4.7%, item_ingredient_shortage 1.3% |
| advanced-circuit | 5.5% | item_ingredient_shortage 5.5% |
| carbon | 5.5% | full_output 4.9%, item_ingredient_shortage 0.6% |
| bob-tinned-copper-cable | 5.5% | full_output 4.7%, item_ingredient_shortage 0.8% |
| bob-basic-electronic-components | 5.4% | full_output 5.0%, item_ingredient_shortage 0.4% |
| bob-multi-layer-circuit-board | 5.2% | full_output 4.9%, item_ingredient_shortage 0.3% |
| bob-electronic-components | 5.0% | full_output 4.8%, item_ingredient_shortage 0.2% |
| cp-processing-board | 4.8% | full_output 2.9%, item_ingredient_shortage 1.8% |
| cp-advanced-circuit-board | 4.6% | item_ingredient_shortage 4.6% |
| processing-unit | 4.6% | item_ingredient_shortage 4.6% |
| bob-silicon-nitride | 3.7% | item_ingredient_shortage 2.1%, full_output 1.6% |
| bob-circuit-board | 3.6% | full_output 3.1%, item_ingredient_shortage 0.4% |
| bob-superior-circuit-board | 3.6% | full_output 3.4%, item_ingredient_shortage 0.2% |
| bob-glass | 2.3% | full_output 2.3%, item_ingredient_shortage 0.0% |
| bob-silicon-powder | 0.1% | full_output 0.1% |
| bob-module-case | 0.0% |  |

## Machines more than 2 points below the utilisation their recipe needs

182 of 1306. Grouped by block and recipe:

| block | recipe | machines | lowest utilisation | needed |
|---|---|---|---|---|
| 5:basic_components | bob-basic-electronic-components | 18 | 0.452 | 0.946 |
| 3:wafer_slice | bob-silicon-wafer | 18 | 0.478 | 0.945 |
| 6:cp_advanced_board | cp-advanced-circuit-board | 9 | 0.307 | 0.952 |
| 7:advanced_circuit | advanced-circuit | 9 | 0.320 | 0.941 |
| 1a:cable_slice_slice | copper-cable | 9 | 0.593 | 0.948 |
| 5:integrated_electronics | bob-integrated-electronics | 8 | 0.014 | 0.944 |
| 2:solder_slice | bob-solder-alloy | 8 | 0.375 | 0.936 |
| 2:solder_slice | bob-solder | 8 | 0.407 | 0.909 |
| 5:electronic_components | bob-electronic-components | 7 | 0.000 | 0.952 |
| 1a:cable_slice_slice | bob-tinned-copper-cable | 7 | 0.649 | 0.952 |
| 6:cp_electronic_board | cp-electronic-circuit-board | 7 | 0.687 | 0.929 |
| 4:slice4 | plastic-bar | 6 | 0.001 | 0.913 |
| 6:circuit_board | bob-circuit-board | 6 | 0.187 | 0.952 |
| 1b:cable_slice_1b | copper-cable | 6 | 0.533 | 0.948 |
| 4:slice4 | bob-resin-wood | 4 | 0.155 | 0.924 |
| 5:processing_electronics | bob-processing-electronics | 4 | 0.208 | 0.933 |
| 6:basic_circuit_board | bob-basic-circuit-board | 4 | 0.370 | 0.929 |
| 6:cp_processing_board | cp-processing-board | 4 | 0.502 | 0.952 |
| 4:slice4 | bob-synthetic-wood | 4 | 0.514 | 0.941 |
| 6:cp_advanced_processing_board | cp-advanced-processing-board | 4 | 0.531 | 0.937 |
| 6:multi_layer_board | bob-multi-layer-circuit-board | 4 | 0.656 | 0.937 |
| 7:electronic_circuit | electronic-circuit | 4 | 0.693 | 0.929 |
| 6:wooden_board | bob-wooden-board | 4 | 0.868 | 0.929 |
| 6:phenolic_board | bob-phenolic-board | 3 | 0.032 | 0.667 |
| 4:slice4 | carbon | 3 | 0.443 | 0.946 |
| 4:slice4 | bob-silicon-nitride | 3 | 0.607 | 0.931 |
| 6:superior_board | bob-superior-circuit-board | 2 | 0.249 | 0.952 |
| 7:processing_unit | processing-unit | 2 | 0.354 | 0.952 |
| 1b:cable_slice_1b | bob-gilded-copper-cable | 2 | 0.475 | 0.750 |
| 7:advanced_processing_unit | bob-advanced-processing-unit | 2 | 0.671 | 0.938 |
| 8:robot_brain_4 | bob-robot-brain-4 | 1 | 0.080 | 0.833 |
| 4:slice4 | bob-glass | 1 | 0.574 | 0.952 |
| 6:fibreglass_board | bob-fibreglass-board | 1 | 0.610 | 0.781 |

## Distributor outputs: belt tile in front of the consumer

238 outputs, 720 samples each (every 10 s). Empty in more than 1% of samples: 22.

| distributor | consumer | port | mean items on the tile (max 8) | samples empty |
|---|---|---|---|---|
| dist:processing-unit | 7:advanced_processing_unit | in2 | 0.66 | 66.8% |
| dist:bob-advanced-processing-unit | pack15@8:robot_brain_4:7 | Q | 0.42 | 63.1% |
| dist:processing-unit | 7:advanced_processing_unit | in15 | 2.17 | 49.2% |
| dist:cp-advanced-circuit-board | pack12@7:advanced_circuit:14 | P | 0.67 | 39.9% |
| dist:bob-glass | 6:fibreglass_board | in6 | 2.09 | 27.1% |
| dist:cp-advanced-circuit-board | pack12@7:advanced_circuit:13 | P | 1.27 | 17.1% |
| dist:bob-fibreglass-board | 6:superior_board | in15 | 2.69 | 16.1% |
| dist:advanced-circuit | 7:processing_unit | in8 | 2.37 | 9.9% |
| dist:bob-circuit-board | pack3@6:cp_advanced_board:0 | P | 5.72 | 9.0% |
| dist:bob-fibreglass-board | 6:superior_board | in2 | 2.69 | 6.8% |
| dist:bob-silicon-powder | 4:slice4 | in128 | 3.73 | 6.5% |
| dist:bob-resin | 6:phenolic_board | in6 | 2.01 | 5.4% |
| dist:bob-phenolic-board | 6:circuit_board | in15 | 3.42 | 4.0% |
| dist:bob-circuit-board | pack3@6:cp_advanced_board:42 | P | 6.03 | 3.9% |
| dist:bob-silicon-powder | 4:slice4 | in131 | 4.86 | 3.9% |
| dist:bob-phenolic-board | 6:circuit_board | in2 | 3.34 | 3.5% |
| dist:bob-wooden-board | 6:basic_circuit_board | in54 | 1.77 | 3.1% |
| dist:bob-circuit-board | pack4@6:cp_advanced_board:41 | P | 5.82 | 2.9% |
| dist:cp-electronic-circuit-board | 7:electronic_circuit | in17 | 2.33 | 2.4% |
| dist:bob-superior-circuit-board | pack8@6:cp_processing_board:49 | P | 6.42 | 2.4% |
| dist:bob-circuit-board | pack4@6:cp_advanced_board:55 | P | 7.15 | 1.7% |
| dist:bob-silicon-nitride | 5:processing_electronics | in20 | 1.99 | 1.1% |
