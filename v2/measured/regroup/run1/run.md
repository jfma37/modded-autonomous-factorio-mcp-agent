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
- Robot brain 4: mean 0.9982 /s, lowest window 0.9333, highest 1.05, lowest 10-window block 0.99; 7187 delivered.
- Power demand: mean 523.4 MW, min 514.1, max 533.2; lowest coal in any boiler 7.
- UPS: 1150 ticks per real second (19x real time), slowest window 1114.4; 402 s wall clock for warm-up and run; most players connected: 0.

## Recipes

| recipe | need crafts/s | mean | mean/need | windows below 99.5% | first such window |
|---|---|---|---|---|---|
| cp-processing-board | 32.000 | 31.855 | 0.9955 | 55 | 1 |
| bob-integrated-electronics | 67.200 | 66.923 | 0.9959 | 51 | 1 |
| bob-silicon-wafer | 75.400 | 75.120 | 0.9963 | 34 | 1 |
| bob-gilded-copper-cable | 24.000 | 23.915 | 0.9964 | 50 | 1 |
| bob-processing-electronics | 14.400 | 14.349 | 0.9965 | 45 | 1 |
| bob-solder | 61.800 | 61.590 | 0.9966 | 41 | 1 |
| bob-solder-alloy | 22.473 | 22.397 | 0.9966 | 43 | 1 |
| bob-tinned-copper-cable | 274.133 | 273.239 | 0.9967 | 35 | 1 |
| bob-electronic-components | 124.000 | 123.604 | 0.9968 | 33 | 1 |
| cp-advanced-processing-board | 18.000 | 17.942 | 0.9968 | 53 | 1 |
| plastic-bar | 108.600 | 108.251 | 0.9968 | 32 | 1 |
| bob-wooden-board | 52.000 | 51.841 | 0.9969 | 37 | 1 |
| bob-basic-circuit-board | 104.000 | 103.683 | 0.9970 | 40 | 1 |
| copper-cable | 667.200 | 665.167 | 0.9970 | 34 | 1 |
| bob-basic-electronic-components | 90.800 | 90.613 | 0.9979 | 36 | 1 |
| bob-robot-brain-4 | 1.000 | 0.998 | 0.9982 | 54 | 1 |
| advanced-circuit | 32.000 | 31.958 | 0.9987 | 26 | 1 |
| cp-electronic-circuit-board | 104.000 | 103.868 | 0.9987 | 38 | 1 |
| electronic-circuit | 104.000 | 103.865 | 0.9987 | 37 | 1 |
| processing-unit | 8.000 | 7.989 | 0.9987 | 36 | 1 |
| bob-advanced-processing-unit | 2.000 | 1.998 | 0.9988 | 41 | 1 |
| cp-advanced-circuit-board | 64.000 | 63.922 | 0.9988 | 26 | 1 |
| bob-superior-circuit-board | 32.000 | 32.046 | 1.0015 | 24 | 38 |
| carbon | 45.400 | 45.480 | 1.0018 | 22 | 32 |
| bob-circuit-board | 64.000 | 64.236 | 1.0037 | 22 | 3 |
| bob-synthetic-wood | 88.900 | 89.438 | 1.0061 | 19 | 55 |
| bob-resin-wood | 93.800 | 94.383 | 1.0062 | 25 | 55 |
| bob-phenolic-board | 32.000 | 32.480 | 1.0150 | 26 | 2 |
| bob-multi-layer-circuit-board | 18.000 | 18.273 | 1.0152 | 34 | 44 |
| bob-fibreglass-board | 25.000 | 25.416 | 1.0166 | 36 | 48 |
| bob-glass | 25.000 | 25.477 | 1.0191 | 10 | 84 |
| bob-silicon-nitride | 14.400 | 14.850 | 1.0312 | 0 | - |
| bob-silicon-powder | 14.400 | 15.396 | 1.0692 | 0 | - |
| bob-module-case | 1.000 | 1.200 | 1.2000 | 0 | - |

Idle time over all machines: 5.9%.

## Idle time per machine

| machine | not working | why |
|---|---|---|
| bob-chemical-plant-4 | 7.5% | full_output 7.5% |
| bob-electronics-machine-3 | 6.0% | full_output 4.2%, item_ingredient_shortage 1.8% |
| bob-electric-chemical-mixing-furnace-2 | 5.3% | full_output 3.9%, item_ingredient_shortage 1.4% |
| bob-assembling-machine-6 | 5.3% | full_output 5.0%, item_ingredient_shortage 0.3% |

## Idle time per recipe

| recipe | not working | why |
|---|---|---|
| bob-phenolic-board | 31.7% | full_output 27.1%, item_ingredient_shortage 4.6% |
| bob-gilded-copper-cable | 25.0% | full_output 23.5%, item_ingredient_shortage 1.5% |
| bob-fibreglass-board | 21.1% | full_output 10.6%, item_ingredient_shortage 10.5% |
| bob-robot-brain-4 | 16.6% | item_ingredient_shortage 16.6% |
| plastic-bar | 9.1% | full_output 9.1% |
| bob-solder | 9.0% | full_output 6.5%, item_ingredient_shortage 2.5% |
| bob-basic-circuit-board | 7.4% | full_output 7.2%, item_ingredient_shortage 0.2% |
| electronic-circuit | 7.3% | full_output 5.0%, item_ingredient_shortage 2.4% |
| bob-resin-wood | 7.2% | full_output 6.7%, item_ingredient_shortage 0.5% |
| bob-wooden-board | 7.2% | full_output 4.1%, item_ingredient_shortage 3.2% |
| cp-electronic-circuit-board | 7.2% | full_output 4.7%, item_ingredient_shortage 2.5% |
| bob-processing-electronics | 7.0% | full_output 6.9%, item_ingredient_shortage 0.1% |
| bob-solder-alloy | 6.8% | full_output 6.0%, item_ingredient_shortage 0.7% |
| cp-advanced-processing-board | 6.6% | full_output 4.7%, item_ingredient_shortage 2.0% |
| bob-advanced-processing-unit | 6.5% | item_ingredient_shortage 6.5% |
| bob-integrated-electronics | 6.0% | full_output 5.9%, item_ingredient_shortage 0.1% |
| advanced-circuit | 6.0% | item_ingredient_shortage 6.0% |
| bob-silicon-wafer | 5.9% | full_output 5.6%, item_ingredient_shortage 0.3% |
| bob-synthetic-wood | 5.7% | full_output 5.7% |
| bob-basic-electronic-components | 5.5% | full_output 5.0%, item_ingredient_shortage 0.5% |
| copper-cable | 5.4% | full_output 4.0%, item_ingredient_shortage 1.4% |
| cp-processing-board | 5.4% | full_output 4.3%, item_ingredient_shortage 1.1% |
| bob-silicon-nitride | 5.3% | item_ingredient_shortage 4.0%, full_output 1.3% |
| bob-electronic-components | 5.2% | full_output 4.3%, item_ingredient_shortage 0.9% |
| bob-tinned-copper-cable | 5.1% | full_output 4.2%, item_ingredient_shortage 0.9% |
| carbon | 5.0% | full_output 4.3%, item_ingredient_shortage 0.7% |
| cp-advanced-circuit-board | 4.9% | item_ingredient_shortage 4.9% |
| processing-unit | 4.8% | item_ingredient_shortage 4.8% |
| bob-multi-layer-circuit-board | 4.8% | full_output 4.4%, item_ingredient_shortage 0.4% |
| bob-superior-circuit-board | 4.6% | full_output 4.5%, item_ingredient_shortage 0.1% |
| bob-circuit-board | 4.4% | full_output 4.2%, item_ingredient_shortage 0.2% |
| bob-glass | 2.9% | full_output 2.9%, item_ingredient_shortage 0.0% |
| bob-silicon-powder | 0.0% | full_output 0.0% |
| bob-module-case | 0.0% |  |

## Machines more than 2 points below the utilisation their recipe needs

194 of 1306. Grouped by block and recipe:

| block | recipe | machines | lowest utilisation | needed |
|---|---|---|---|---|
| 5:basic_components | bob-basic-electronic-components | 18 | 0.449 | 0.946 |
| 3:wafer_slice | bob-silicon-wafer | 16 | 0.004 | 0.945 |
| 6:cp_electronic_board | cp-electronic-circuit-board | 16 | 0.870 | 0.929 |
| 6:cp_advanced_board | cp-advanced-circuit-board | 11 | 0.163 | 0.952 |
| 1a:cable_slice_slice | copper-cable | 10 | 0.630 | 0.948 |
| 5:electronic_components | bob-electronic-components | 9 | 0.000 | 0.952 |
| 2:solder_slice | bob-solder-alloy | 9 | 0.328 | 0.936 |
| 2:solder_slice | bob-solder | 9 | 0.498 | 0.909 |
| 5:integrated_electronics | bob-integrated-electronics | 8 | 0.007 | 0.944 |
| 1a:cable_slice_slice | bob-tinned-copper-cable | 8 | 0.750 | 0.952 |
| 6:circuit_board | bob-circuit-board | 7 | 0.000 | 0.952 |
| 7:advanced_circuit | advanced-circuit | 7 | 0.184 | 0.941 |
| 4:slice4 | plastic-bar | 6 | 0.001 | 0.913 |
| 1b:cable_slice_1b | copper-cable | 5 | 0.542 | 0.948 |
| 4:slice4 | carbon | 5 | 0.581 | 0.946 |
| 4:slice4 | bob-resin-wood | 4 | 0.134 | 0.924 |
| 6:cp_processing_board | cp-processing-board | 4 | 0.479 | 0.952 |
| 6:cp_advanced_processing_board | cp-advanced-processing-board | 4 | 0.599 | 0.937 |
| 6:multi_layer_board | bob-multi-layer-circuit-board | 4 | 0.671 | 0.937 |
| 7:electronic_circuit | electronic-circuit | 4 | 0.736 | 0.929 |
| 6:superior_board | bob-superior-circuit-board | 3 | 0.092 | 0.952 |
| 6:basic_circuit_board | bob-basic-circuit-board | 3 | 0.230 | 0.929 |
| 6:phenolic_board | bob-phenolic-board | 3 | 0.014 | 0.667 |
| 5:processing_electronics | bob-processing-electronics | 3 | 0.282 | 0.933 |
| 4:slice4 | bob-silicon-nitride | 3 | 0.452 | 0.931 |
| 4:slice4 | bob-synthetic-wood | 3 | 0.519 | 0.941 |
| 7:processing_unit | processing-unit | 2 | 0.352 | 0.952 |
| 1b:cable_slice_1b | bob-gilded-copper-cable | 2 | 0.493 | 0.750 |
| 7:advanced_processing_unit | bob-advanced-processing-unit | 2 | 0.746 | 0.938 |
| 6:wooden_board | bob-wooden-board | 2 | 0.818 | 0.929 |
| 6:fibreglass_board | bob-fibreglass-board | 2 | 0.727 | 0.781 |
| 8:robot_brain_4 | bob-robot-brain-4 | 1 | 0.113 | 0.833 |
| 4:slice4 | bob-glass | 1 | 0.409 | 0.952 |

## Distributor outputs: belt tile in front of the consumer

238 outputs, 720 samples each (every 10 s). Empty in more than 1% of samples: 17.

| distributor | consumer | port | mean items on the tile (max 8) | samples empty |
|---|---|---|---|---|
| dist:processing-unit | 7:advanced_processing_unit | in15 | 0.00 | 100.0% |
| dist:bob-silicon-powder | 4:slice4 | in118 | 0.00 | 100.0% |
| dist:bob-circuit-board | pack3@6:cp_advanced_board:28 | P | 0.00 | 99.7% |
| dist:bob-advanced-processing-unit | pack15@8:robot_brain_4:7 | Q | 0.07 | 92.9% |
| dist:cp-advanced-circuit-board | pack12@7:advanced_circuit:0 | P | 0.13 | 87.8% |
| dist:processing-unit | 7:advanced_processing_unit | in2 | 0.46 | 54.3% |
| dist:plastic-bar | 5:electronic_components | in41 | 2.86 | 16.4% |
| dist:bob-wooden-board | 6:basic_circuit_board | in54 | 1.00 | 14.3% |
| dist:plastic-bar | 5:electronic_components | in28 | 2.68 | 11.7% |
| dist:cp-advanced-circuit-board | pack12@7:advanced_circuit:14 | P | 1.17 | 7.6% |
| dist:bob-silicon-powder | 4:slice4 | in131 | 4.96 | 6.0% |
| dist:bob-fibreglass-board | 6:superior_board | in2 | 3.27 | 5.6% |
| dist:bob-resin | 6:phenolic_board | in6 | 2.24 | 4.9% |
| dist:bob-fibreglass-board | 6:superior_board | in15 | 3.25 | 4.7% |
| dist:bob-phenolic-board | 6:circuit_board | in15 | 3.56 | 3.8% |
| dist:bob-silicon-powder | 4:slice4 | in128 | 3.78 | 3.2% |
| dist:bob-phenolic-board | 6:circuit_board | in2 | 3.50 | 2.2% |
