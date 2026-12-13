# Whole-chain run, 120 windows of 60 game seconds

Gates: **all passed**

- robot brain mean >= 0.995 /s: yes
- no block of 10 windows below 0.98 /s: yes
- every recipe at or above need (0.5% tolerance): yes
- no machine in no_power: yes
- power below 805 MW: yes

## Numbers

- Warm-up: 18 game min (0.98 /s reached), after the 10 min smoke test.
- Robot brain 4: mean 1.0 /s, lowest window 0.95, highest 1.05, lowest 10-window block 0.9933; 7200 delivered.
- Power demand: mean 525.2 MW, min 522.4, max 529.7; lowest coal in any boiler 7.
- UPS: 1326 ticks per real second (22x real time), slowest window 1183.5; 390 s wall clock for warm-up and run; most players connected: 0.

## Recipes

| recipe | need crafts/s | mean | mean/need | windows below 99.5% | first such window |
|---|---|---|---|---|---|
| bob-solder | 61.800 | 61.679 | 0.9980 | 24 | 1 |
| bob-solder-alloy | 22.473 | 22.429 | 0.9980 | 25 | 1 |
| bob-processing-electronics | 14.400 | 14.373 | 0.9981 | 45 | 1 |
| bob-gilded-copper-cable | 24.000 | 23.956 | 0.9982 | 43 | 1 |
| cp-electronic-circuit-board | 104.000 | 103.892 | 0.9990 | 24 | 1 |
| cp-processing-board | 32.000 | 31.969 | 0.9990 | 18 | 3 |
| bob-silicon-wafer | 75.400 | 75.336 | 0.9991 | 8 | 1 |
| bob-basic-electronic-components | 90.800 | 90.737 | 0.9993 | 8 | 3 |
| bob-tinned-copper-cable | 274.133 | 273.932 | 0.9993 | 1 | 1 |
| bob-electronic-components | 124.000 | 123.929 | 0.9994 | 0 | - |
| bob-integrated-electronics | 67.200 | 67.161 | 0.9994 | 19 | 8 |
| copper-cable | 667.200 | 666.936 | 0.9996 | 1 | 1 |
| bob-multi-layer-circuit-board | 18.000 | 17.995 | 0.9997 | 37 | 1 |
| cp-advanced-circuit-board | 64.000 | 63.992 | 0.9999 | 0 | - |
| advanced-circuit | 32.000 | 32.000 | 1.0000 | 2 | 64 |
| cp-advanced-processing-board | 18.000 | 18.000 | 1.0000 | 36 | 5 |
| bob-robot-brain-4 | 1.000 | 1.000 | 1.0001 | 47 | 5 |
| electronic-circuit | 104.000 | 104.008 | 1.0001 | 19 | 20 |
| processing-unit | 8.000 | 8.001 | 1.0001 | 9 | 16 |
| bob-advanced-processing-unit | 2.000 | 2.001 | 1.0002 | 41 | 6 |
| bob-basic-circuit-board | 104.000 | 104.054 | 1.0005 | 7 | 39 |
| bob-wooden-board | 52.000 | 52.064 | 1.0012 | 14 | 1 |
| plastic-bar | 108.600 | 108.783 | 1.0017 | 0 | - |
| bob-resin-wood | 93.800 | 93.993 | 1.0021 | 0 | - |
| carbon | 45.400 | 45.499 | 1.0022 | 4 | 66 |
| bob-synthetic-wood | 88.900 | 89.182 | 1.0032 | 0 | - |
| bob-circuit-board | 64.000 | 64.311 | 1.0049 | 0 | - |
| bob-superior-circuit-board | 32.000 | 32.177 | 1.0055 | 2 | 40 |
| bob-phenolic-board | 32.000 | 32.223 | 1.0070 | 7 | 55 |
| bob-fibreglass-board | 25.000 | 25.238 | 1.0095 | 10 | 62 |
| bob-glass | 25.000 | 25.263 | 1.0105 | 5 | 62 |
| bob-silicon-nitride | 14.400 | 14.711 | 1.0216 | 0 | - |
| bob-silicon-powder | 14.400 | 15.271 | 1.0605 | 0 | - |
| bob-module-case | 1.000 | 1.200 | 1.2000 | 0 | - |

Idle time over all machines: 5.8%.

## Idle time per machine

| machine | not working | why |
|---|---|---|
| bob-chemical-plant-4 | 7.5% | full_output 7.5% |
| bob-electronics-machine-3 | 5.9% | full_output 4.2%, item_ingredient_shortage 1.7% |
| bob-assembling-machine-6 | 5.3% | full_output 5.1%, item_ingredient_shortage 0.1% |
| bob-electric-chemical-mixing-furnace-2 | 5.2% | full_output 4.4%, item_ingredient_shortage 0.9% |

## Idle time per recipe

| recipe | not working | why |
|---|---|---|
| bob-phenolic-board | 30.8% | full_output 25.3%, item_ingredient_shortage 5.5% |
| bob-gilded-copper-cable | 24.9% | full_output 23.3%, item_ingredient_shortage 1.7% |
| bob-fibreglass-board | 22.2% | full_output 13.5%, item_ingredient_shortage 8.6% |
| bob-robot-brain-4 | 16.7% | item_ingredient_shortage 16.7% |
| bob-solder | 9.3% | full_output 6.7%, item_ingredient_shortage 2.6% |
| plastic-bar | 8.5% | full_output 8.5% |
| cp-electronic-circuit-board | 7.9% | item_ingredient_shortage 5.1%, full_output 2.8% |
| bob-wooden-board | 7.6% | item_ingredient_shortage 3.9%, full_output 3.7% |
| bob-resin-wood | 7.5% | full_output 6.9%, item_ingredient_shortage 0.5% |
| electronic-circuit | 7.2% | full_output 4.6%, item_ingredient_shortage 2.6% |
| bob-basic-circuit-board | 7.2% | full_output 5.8%, item_ingredient_shortage 1.3% |
| bob-processing-electronics | 6.9% | full_output 4.8%, item_ingredient_shortage 2.1% |
| bob-solder-alloy | 6.8% | full_output 5.9%, item_ingredient_shortage 0.8% |
| cp-advanced-processing-board | 6.3% | full_output 5.6%, item_ingredient_shortage 0.7% |
| bob-multi-layer-circuit-board | 6.3% | full_output 6.2%, item_ingredient_shortage 0.0% |
| bob-synthetic-wood | 6.1% | full_output 6.1% |
| advanced-circuit | 6.0% | item_ingredient_shortage 6.0% |
| bob-advanced-processing-unit | 5.9% | item_ingredient_shortage 5.9% |
| bob-integrated-electronics | 5.7% | full_output 5.5%, item_ingredient_shortage 0.2% |
| bob-silicon-wafer | 5.6% | full_output 5.5%, item_ingredient_shortage 0.1% |
| bob-basic-electronic-components | 5.3% | full_output 5.0%, item_ingredient_shortage 0.2% |
| copper-cable | 5.2% | full_output 4.5%, item_ingredient_shortage 0.7% |
| carbon | 5.0% | full_output 4.2%, item_ingredient_shortage 0.8% |
| processing-unit | 4.9% | item_ingredient_shortage 4.9% |
| cp-processing-board | 4.9% | full_output 4.6%, item_ingredient_shortage 0.2% |
| cp-advanced-circuit-board | 4.9% | item_ingredient_shortage 4.9% |
| bob-electronic-components | 4.8% | full_output 4.8%, item_ingredient_shortage 0.1% |
| bob-tinned-copper-cable | 4.7% | full_output 4.3%, item_ingredient_shortage 0.4% |
| bob-circuit-board | 4.3% | full_output 4.3%, item_ingredient_shortage 0.0% |
| bob-silicon-nitride | 4.2% | full_output 2.9%, item_ingredient_shortage 1.4% |
| bob-superior-circuit-board | 4.2% | full_output 4.2% |
| bob-glass | 3.7% | full_output 3.5%, item_ingredient_shortage 0.2% |
| bob-silicon-powder | 0.8% | full_output 0.8%, item_ingredient_shortage 0.0% |
| bob-module-case | 0.0% |  |

## Machines more than 2 points below the utilisation their recipe needs

153 of 1306. Grouped by block and recipe:

| block | recipe | machines | lowest utilisation | needed |
|---|---|---|---|---|
| 5:integrated_electronics | bob-integrated-electronics | 10 | 0.000 | 0.944 |
| 6:cp_advanced_board | cp-advanced-circuit-board | 10 | 0.078 | 0.952 |
| 2:solder_slice | bob-solder-alloy | 9 | 0.401 | 0.936 |
| 5:electronic_components | bob-electronic-components | 8 | 0.000 | 0.952 |
| 3:wafer_slice | bob-silicon-wafer | 8 | 0.010 | 0.945 |
| 5:basic_components | bob-basic-electronic-components | 8 | 0.072 | 0.946 |
| 2:solder_slice | bob-solder | 8 | 0.419 | 0.909 |
| 6:basic_circuit_board | bob-basic-circuit-board | 7 | 0.297 | 0.929 |
| 4:slice4 | plastic-bar | 7 | 0.404 | 0.913 |
| 6:cp_electronic_board | cp-electronic-circuit-board | 6 | 0.581 | 0.929 |
| 7:advanced_circuit | advanced-circuit | 5 | 0.027 | 0.941 |
| 1a:cable_slice_slice | copper-cable | 5 | 0.319 | 0.948 |
| 1b:cable_slice_1b | copper-cable | 5 | 0.330 | 0.948 |
| 5:processing_electronics | bob-processing-electronics | 5 | 0.378 | 0.933 |
| 4:slice4 | bob-resin-wood | 4 | 0.008 | 0.924 |
| 6:circuit_board | bob-circuit-board | 4 | 0.036 | 0.952 |
| 1a:cable_slice_slice | bob-tinned-copper-cable | 4 | 0.421 | 0.952 |
| 4:slice4 | carbon | 4 | 0.616 | 0.946 |
| 7:electronic_circuit | electronic-circuit | 4 | 0.737 | 0.929 |
| 6:cp_processing_board | cp-processing-board | 3 | 0.000 | 0.952 |
| 6:cp_advanced_processing_board | cp-advanced-processing-board | 3 | 0.000 | 0.937 |
| 4:slice4 | bob-silicon-nitride | 3 | 0.264 | 0.931 |
| 4:slice4 | bob-synthetic-wood | 3 | 0.279 | 0.941 |
| 6:wooden_board | bob-wooden-board | 3 | 0.862 | 0.929 |
| 6:multi_layer_board | bob-multi-layer-circuit-board | 2 | 0.000 | 0.937 |
| 6:superior_board | bob-superior-circuit-board | 2 | 0.092 | 0.952 |
| 7:processing_unit | processing-unit | 2 | 0.322 | 0.952 |
| 6:phenolic_board | bob-phenolic-board | 2 | 0.281 | 0.667 |
| 4:slice4 | bob-glass | 2 | 0.603 | 0.952 |
| 1b:cable_slice_1b | bob-gilded-copper-cable | 2 | 0.402 | 0.750 |
| 7:advanced_processing_unit | bob-advanced-processing-unit | 2 | 0.752 | 0.938 |
| 8:robot_brain_4 | bob-robot-brain-4 | 1 | 0.143 | 0.833 |
| 6:fibreglass_board | bob-fibreglass-board | 1 | 0.391 | 0.781 |
| 3:wafer_slice | bob-silicon-powder | 1 | 0.816 | 0.935 |

## Distributor outputs: belt tile in front of the consumer

238 outputs, 720 samples each (every 10 s). Empty in more than 1% of samples: 13.

| distributor | consumer | port | mean items on the tile (max 8) | samples empty |
|---|---|---|---|---|
| dist:bob-silicon-powder | 4:slice4 | in118 | 0.00 | 100.0% |
| dist:bob-advanced-processing-unit | pack15@8:robot_brain_4:7 | Q | 0.08 | 91.9% |
| dist:bob-silicon-nitride | 5:processing_electronics | in2 | 0.37 | 81.2% |
| dist:processing-unit | 7:advanced_processing_unit | in15 | 0.26 | 74.2% |
| dist:bob-silicon-nitride | 5:processing_electronics | in15 | 0.28 | 72.1% |
| dist:processing-unit | 7:advanced_processing_unit | in2 | 0.29 | 71.1% |
| dist:bob-circuit-board | pack3@6:cp_advanced_board:28 | P | 2.95 | 33.6% |
| dist:cp-advanced-circuit-board | pack12@7:advanced_circuit:0 | P | 0.97 | 31.2% |
| dist:bob-superior-circuit-board | pack5@6:cp_processing_board:7 | P | 1.76 | 12.2% |
| dist:bob-circuit-board | pack3@6:cp_advanced_board:42 | P | 3.51 | 11.4% |
| dist:bob-circuit-board | pack4@6:cp_advanced_board:55 | P | 2.49 | 3.1% |
| dist:bob-circuit-board | pack3@6:cp_advanced_board:14 | P | 4.03 | 1.4% |
| dist:bob-fibreglass-board | 6:superior_board | in2 | 5.17 | 1.1% |
