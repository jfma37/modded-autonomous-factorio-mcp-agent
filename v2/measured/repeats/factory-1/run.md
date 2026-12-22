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
- Robot brain 4: mean 1.0007 /s, lowest window 0.9167, highest 1.05, lowest 10-window block 0.9917; 7205 delivered.
- Power demand: mean 524.8 MW, min 513.4, max 533.8; lowest coal in any boiler 7.
- UPS: 1209 ticks per real second (20x real time), slowest window 1066.3; 383 s wall clock for warm-up and run; most players connected: 0.

## Recipes

| recipe | need crafts/s | mean | mean/need | windows below 99.5% | first such window |
|---|---|---|---|---|---|
| cp-processing-board | 32.000 | 31.930 | 0.9978 | 22 | 2 |
| bob-integrated-electronics | 67.200 | 67.084 | 0.9983 | 27 | 1 |
| bob-solder | 61.800 | 61.704 | 0.9984 | 25 | 1 |
| bob-solder-alloy | 22.473 | 22.439 | 0.9985 | 28 | 1 |
| bob-basic-circuit-board | 104.000 | 103.849 | 0.9986 | 29 | 1 |
| bob-silicon-wafer | 75.400 | 75.293 | 0.9986 | 26 | 1 |
| bob-wooden-board | 52.000 | 51.926 | 0.9986 | 31 | 1 |
| bob-gilded-copper-cable | 24.000 | 23.971 | 0.9988 | 36 | 1 |
| bob-processing-electronics | 14.400 | 14.383 | 0.9988 | 34 | 1 |
| bob-tinned-copper-cable | 274.133 | 273.829 | 0.9989 | 18 | 1 |
| bob-electronic-components | 124.000 | 123.874 | 0.9990 | 9 | 1 |
| copper-cable | 667.200 | 666.525 | 0.9990 | 23 | 1 |
| cp-advanced-processing-board | 18.000 | 17.982 | 0.9990 | 43 | 1 |
| plastic-bar | 108.600 | 108.532 | 0.9994 | 10 | 1 |
| bob-basic-electronic-components | 90.800 | 90.762 | 0.9996 | 24 | 1 |
| cp-electronic-circuit-board | 104.000 | 103.968 | 0.9997 | 32 | 1 |
| bob-robot-brain-4 | 1.000 | 1.001 | 1.0007 | 46 | 3 |
| advanced-circuit | 32.000 | 32.026 | 1.0008 | 11 | 2 |
| bob-advanced-processing-unit | 2.000 | 2.002 | 1.0008 | 34 | 3 |
| cp-advanced-circuit-board | 64.000 | 64.050 | 1.0008 | 7 | 1 |
| electronic-circuit | 104.000 | 104.084 | 1.0008 | 29 | 2 |
| processing-unit | 8.000 | 8.007 | 1.0009 | 16 | 2 |
| bob-superior-circuit-board | 32.000 | 32.114 | 1.0035 | 6 | 32 |
| carbon | 45.400 | 45.578 | 1.0039 | 16 | 55 |
| bob-circuit-board | 64.000 | 64.471 | 1.0074 | 6 | 1 |
| bob-synthetic-wood | 88.900 | 89.634 | 1.0083 | 8 | 57 |
| bob-resin-wood | 93.800 | 94.593 | 1.0085 | 8 | 46 |
| bob-phenolic-board | 32.000 | 32.566 | 1.0177 | 23 | 1 |
| bob-multi-layer-circuit-board | 18.000 | 18.329 | 1.0183 | 31 | 50 |
| bob-fibreglass-board | 25.000 | 25.488 | 1.0195 | 18 | 55 |
| bob-glass | 25.000 | 25.540 | 1.0216 | 0 | - |
| bob-silicon-nitride | 14.400 | 14.866 | 1.0323 | 0 | - |
| bob-silicon-powder | 14.400 | 15.400 | 1.0694 | 0 | - |
| bob-module-case | 1.000 | 1.200 | 1.2000 | 0 | - |

Idle time over all machines: 5.7%.

## Idle time per machine

| machine | not working | why |
|---|---|---|
| bob-chemical-plant-4 | 7.1% | full_output 7.1% |
| bob-electronics-machine-3 | 5.8% | full_output 4.1%, item_ingredient_shortage 1.8% |
| bob-assembling-machine-6 | 5.1% | full_output 4.9%, item_ingredient_shortage 0.3% |
| bob-electric-chemical-mixing-furnace-2 | 4.5% | full_output 3.7%, item_ingredient_shortage 0.8% |

## Idle time per recipe

| recipe | not working | why |
|---|---|---|
| bob-phenolic-board | 33.5% | full_output 26.2%, item_ingredient_shortage 7.3% |
| bob-gilded-copper-cable | 25.5% | full_output 23.3%, item_ingredient_shortage 2.2% |
| bob-fibreglass-board | 19.6% | full_output 10.9%, item_ingredient_shortage 8.7% |
| bob-robot-brain-4 | 16.7% | item_ingredient_shortage 16.7% |
| bob-solder | 9.4% | full_output 6.1%, item_ingredient_shortage 3.3% |
| plastic-bar | 8.8% | full_output 8.8% |
| bob-wooden-board | 7.5% | full_output 4.8%, item_ingredient_shortage 2.7% |
| cp-electronic-circuit-board | 7.3% | full_output 4.6%, item_ingredient_shortage 2.7% |
| bob-basic-circuit-board | 7.2% | full_output 6.9%, item_ingredient_shortage 0.3% |
| bob-resin-wood | 7.0% | full_output 6.5%, item_ingredient_shortage 0.6% |
| bob-processing-electronics | 7.0% | full_output 6.9%, item_ingredient_shortage 0.2% |
| electronic-circuit | 6.8% | full_output 4.9%, item_ingredient_shortage 1.9% |
| bob-solder-alloy | 6.5% | full_output 5.7%, item_ingredient_shortage 0.8% |
| cp-advanced-processing-board | 6.2% | full_output 4.4%, item_ingredient_shortage 1.8% |
| advanced-circuit | 5.8% | item_ingredient_shortage 5.8% |
| bob-advanced-processing-unit | 5.8% | item_ingredient_shortage 5.8% |
| bob-integrated-electronics | 5.8% | full_output 5.7%, item_ingredient_shortage 0.0% |
| bob-silicon-wafer | 5.7% | full_output 5.4%, item_ingredient_shortage 0.2% |
| bob-basic-electronic-components | 5.5% | full_output 5.0%, item_ingredient_shortage 0.5% |
| copper-cable | 5.4% | full_output 4.1%, item_ingredient_shortage 1.3% |
| bob-tinned-copper-cable | 5.0% | full_output 4.3%, item_ingredient_shortage 0.7% |
| cp-processing-board | 5.0% | full_output 3.8%, item_ingredient_shortage 1.2% |
| bob-synthetic-wood | 5.0% | full_output 5.0% |
| bob-electronic-components | 4.9% | full_output 4.1%, item_ingredient_shortage 0.8% |
| carbon | 4.9% | full_output 4.0%, item_ingredient_shortage 0.9% |
| cp-advanced-circuit-board | 4.8% | item_ingredient_shortage 4.8% |
| bob-multi-layer-circuit-board | 4.5% | full_output 4.3%, item_ingredient_shortage 0.2% |
| processing-unit | 4.5% | item_ingredient_shortage 4.5% |
| bob-superior-circuit-board | 4.4% | full_output 4.2%, item_ingredient_shortage 0.2% |
| bob-circuit-board | 4.0% | full_output 3.6%, item_ingredient_shortage 0.4% |
| bob-glass | 2.7% | full_output 2.7%, item_ingredient_shortage 0.0% |
| bob-silicon-nitride | 2.4% | item_ingredient_shortage 1.2%, full_output 1.2% |
| bob-module-case | 0.0% |  |
| bob-silicon-powder | 0.0% |  |

## Machines more than 2 points below the utilisation their recipe needs

188 of 1306. Grouped by block and recipe:

| block | recipe | machines | lowest utilisation | needed |
|---|---|---|---|---|
| 5:basic_components | bob-basic-electronic-components | 18 | 0.449 | 0.946 |
| 3:wafer_slice | bob-silicon-wafer | 16 | 0.236 | 0.945 |
| 6:cp_electronic_board | cp-electronic-circuit-board | 16 | 0.853 | 0.929 |
| 2:solder_slice | bob-solder-alloy | 10 | 0.335 | 0.936 |
| 5:electronic_components | bob-electronic-components | 9 | 0.000 | 0.952 |
| 6:cp_advanced_board | cp-advanced-circuit-board | 9 | 0.129 | 0.952 |
| 2:solder_slice | bob-solder | 9 | 0.506 | 0.909 |
| 5:integrated_electronics | bob-integrated-electronics | 8 | 0.002 | 0.944 |
| 1a:cable_slice_slice | copper-cable | 8 | 0.637 | 0.948 |
| 1a:cable_slice_slice | bob-tinned-copper-cable | 8 | 0.759 | 0.952 |
| 7:advanced_circuit | advanced-circuit | 7 | 0.119 | 0.941 |
| 4:slice4 | plastic-bar | 6 | 0.001 | 0.913 |
| 6:circuit_board | bob-circuit-board | 6 | 0.167 | 0.952 |
| 1b:cable_slice_1b | copper-cable | 5 | 0.555 | 0.948 |
| 4:slice4 | bob-resin-wood | 4 | 0.188 | 0.924 |
| 6:cp_processing_board | cp-processing-board | 4 | 0.489 | 0.952 |
| 4:slice4 | carbon | 4 | 0.613 | 0.946 |
| 6:cp_advanced_processing_board | cp-advanced-processing-board | 4 | 0.611 | 0.937 |
| 6:multi_layer_board | bob-multi-layer-circuit-board | 4 | 0.685 | 0.937 |
| 7:electronic_circuit | electronic-circuit | 4 | 0.692 | 0.929 |
| 6:wooden_board | bob-wooden-board | 4 | 0.857 | 0.929 |
| 6:basic_circuit_board | bob-basic-circuit-board | 3 | 0.250 | 0.929 |
| 5:processing_electronics | bob-processing-electronics | 3 | 0.296 | 0.933 |
| 4:slice4 | bob-silicon-nitride | 3 | 0.438 | 0.931 |
| 4:slice4 | bob-synthetic-wood | 3 | 0.534 | 0.941 |
| 6:superior_board | bob-superior-circuit-board | 2 | 0.090 | 0.952 |
| 6:phenolic_board | bob-phenolic-board | 2 | 0.050 | 0.667 |
| 7:processing_unit | processing-unit | 2 | 0.347 | 0.952 |
| 1b:cable_slice_1b | bob-gilded-copper-cable | 2 | 0.497 | 0.750 |
| 7:advanced_processing_unit | bob-advanced-processing-unit | 2 | 0.753 | 0.938 |
| 8:robot_brain_4 | bob-robot-brain-4 | 1 | 0.137 | 0.833 |
| 4:slice4 | bob-glass | 1 | 0.436 | 0.952 |
| 6:fibreglass_board | bob-fibreglass-board | 1 | 0.616 | 0.781 |

## Distributor outputs: belt tile in front of the consumer

238 outputs, 720 samples each (every 10 s). Empty in more than 1% of samples: 19.

| distributor | consumer | port | mean items on the tile (max 8) | samples empty |
|---|---|---|---|---|
| dist:bob-silicon-powder | 4:slice4 | in118 | 0.00 | 100.0% |
| dist:bob-advanced-processing-unit | pack15@8:robot_brain_4:7 | Q | 0.03 | 97.5% |
| dist:processing-unit | 7:advanced_processing_unit | in2 | 0.28 | 72.6% |
| dist:processing-unit | 7:advanced_processing_unit | in15 | 0.44 | 55.6% |
| dist:cp-advanced-circuit-board | pack12@7:advanced_circuit:14 | P | 0.86 | 35.0% |
| dist:plastic-bar | 5:electronic_components | in28 | 1.33 | 32.9% |
| dist:bob-wooden-board | 6:basic_circuit_board | in54 | 1.14 | 28.6% |
| dist:plastic-bar | 5:electronic_components | in41 | 3.14 | 9.0% |
| dist:bob-fibreglass-board | 6:superior_board | in2 | 3.19 | 6.0% |
| dist:bob-silicon-powder | 4:slice4 | in131 | 4.85 | 6.0% |
| dist:bob-fibreglass-board | 6:superior_board | in15 | 3.24 | 5.0% |
| dist:bob-phenolic-board | 6:circuit_board | in15 | 3.44 | 4.3% |
| dist:bob-silicon-powder | 4:slice4 | in141 | 5.29 | 4.0% |
| dist:bob-phenolic-board | 6:circuit_board | in2 | 3.36 | 3.8% |
| dist:bob-circuit-board | pack4@6:cp_advanced_board:41 | P | 2.66 | 3.1% |
| dist:bob-silicon-powder | 4:slice4 | in128 | 3.80 | 2.8% |
| dist:advanced-circuit | 7:processing_unit | in8 | 2.01 | 2.4% |
| dist:bob-circuit-board | pack3@6:cp_advanced_board:42 | P | 1.92 | 1.9% |
| dist:bob-resin | 6:phenolic_board | in6 | 4.18 | 1.4% |
