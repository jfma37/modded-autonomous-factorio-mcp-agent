# Whole-chain run, 120 windows of 60 game seconds

Gates: **NOT all passed**

- robot brain mean >= 0.995 /s: NO
- no block of 10 windows below 0.98 /s: NO
- every recipe at or above need (0.5% tolerance): NO
- no machine in no_power: yes
- power below 805 MW: yes

## Numbers

- Warm-up: 16 game min (0.98 /s reached), after the 10 min smoke test.
- Robot brain 4: mean 0.9631 /s, lowest window 0.9167, highest 1.0167, lowest 10-window block 0.9567; 6934 delivered.
- Power demand: mean 507.1 MW, min 504.8, max 512.3; lowest coal in any boiler 7.
- UPS: 1321 ticks per real second (22x real time), slowest window 1215.4; 386 s wall clock for warm-up and run; most players connected: 0.

## Recipes

| recipe | need crafts/s | mean | mean/need | windows below 99.5% | first such window |
|---|---|---|---|---|---|
| bob-gilded-copper-cable | 24.000 | 23.102 | 0.9626 | 120 | 1 |
| bob-multi-layer-circuit-board | 18.000 | 17.326 | 0.9626 | 120 | 1 |
| bob-processing-electronics | 14.400 | 13.861 | 0.9626 | 120 | 1 |
| cp-advanced-processing-board | 18.000 | 17.326 | 0.9626 | 120 | 1 |
| cp-electronic-circuit-board | 104.000 | 100.136 | 0.9628 | 120 | 1 |
| processing-unit | 8.000 | 7.704 | 0.9629 | 120 | 1 |
| advanced-circuit | 32.000 | 30.817 | 0.9630 | 120 | 1 |
| bob-basic-electronic-components | 90.800 | 87.443 | 0.9630 | 120 | 1 |
| electronic-circuit | 104.000 | 100.156 | 0.9630 | 120 | 1 |
| bob-advanced-processing-unit | 2.000 | 1.926 | 0.9631 | 120 | 1 |
| bob-solder | 61.800 | 59.517 | 0.9631 | 120 | 1 |
| bob-solder-alloy | 22.473 | 21.643 | 0.9631 | 120 | 1 |
| cp-advanced-circuit-board | 64.000 | 61.635 | 0.9631 | 120 | 1 |
| bob-robot-brain-4 | 1.000 | 0.963 | 0.9632 | 112 | 1 |
| bob-silicon-wafer | 75.400 | 72.632 | 0.9633 | 120 | 1 |
| bob-electronic-components | 124.000 | 119.465 | 0.9634 | 120 | 1 |
| bob-tinned-copper-cable | 274.133 | 264.087 | 0.9634 | 120 | 1 |
| bob-integrated-electronics | 67.200 | 64.744 | 0.9635 | 120 | 1 |
| copper-cable | 667.200 | 643.016 | 0.9638 | 120 | 1 |
| cp-processing-board | 32.000 | 30.854 | 0.9642 | 120 | 1 |
| bob-wooden-board | 52.000 | 50.172 | 0.9648 | 120 | 1 |
| bob-basic-circuit-board | 104.000 | 100.393 | 0.9653 | 120 | 1 |
| plastic-bar | 108.600 | 104.867 | 0.9656 | 120 | 1 |
| carbon | 45.400 | 43.850 | 0.9659 | 120 | 1 |
| bob-circuit-board | 64.000 | 61.827 | 0.9661 | 115 | 6 |
| bob-resin-wood | 93.800 | 90.626 | 0.9662 | 115 | 6 |
| bob-synthetic-wood | 88.900 | 85.954 | 0.9669 | 114 | 7 |
| bob-phenolic-board | 32.000 | 30.968 | 0.9677 | 114 | 7 |
| bob-superior-circuit-board | 32.000 | 31.014 | 0.9692 | 112 | 9 |
| bob-fibreglass-board | 25.000 | 24.274 | 0.9709 | 107 | 14 |
| bob-glass | 25.000 | 24.313 | 0.9725 | 107 | 14 |
| bob-silicon-nitride | 14.400 | 14.344 | 0.9961 | 64 | 21 |
| bob-silicon-powder | 14.400 | 14.992 | 1.0411 | 0 | - |
| bob-module-case | 1.000 | 1.200 | 1.2000 | 0 | - |

Idle time over all machines: 9.2%.

## Idle time per machine

| machine | not working | why |
|---|---|---|
| bob-chemical-plant-4 | 10.7% | full_output 10.7% |
| bob-electronics-machine-3 | 9.3% | full_output 7.0%, item_ingredient_shortage 2.4% |
| bob-assembling-machine-6 | 8.4% | full_output 8.2%, item_ingredient_shortage 0.2% |
| bob-electric-chemical-mixing-furnace-2 | 8.3% | full_output 7.6%, item_ingredient_shortage 0.7% |

## Idle time per recipe

| recipe | not working | why |
|---|---|---|
| bob-phenolic-board | 35.3% | full_output 29.0%, item_ingredient_shortage 6.3% |
| bob-gilded-copper-cable | 27.3% | full_output 26.5%, item_ingredient_shortage 0.9% |
| bob-fibreglass-board | 26.8% | full_output 19.9%, item_ingredient_shortage 6.9% |
| bob-robot-brain-4 | 19.7% | item_ingredient_shortage 19.7% |
| bob-solder | 12.9% | full_output 10.1%, item_ingredient_shortage 2.8% |
| plastic-bar | 11.8% | full_output 11.8% |
| cp-electronic-circuit-board | 10.8% | full_output 8.7%, item_ingredient_shortage 2.1% |
| bob-resin-wood | 10.6% | full_output 10.2%, item_ingredient_shortage 0.4% |
| electronic-circuit | 10.6% | full_output 7.8%, item_ingredient_shortage 2.8% |
| bob-basic-circuit-board | 10.5% | full_output 8.3%, item_ingredient_shortage 2.1% |
| bob-wooden-board | 10.4% | full_output 7.3%, item_ingredient_shortage 3.2% |
| bob-processing-electronics | 10.1% | full_output 9.4%, item_ingredient_shortage 0.7% |
| bob-advanced-processing-unit | 9.9% | item_ingredient_shortage 9.9% |
| bob-multi-layer-circuit-board | 9.9% | full_output 9.7%, item_ingredient_shortage 0.1% |
| cp-advanced-processing-board | 9.7% | full_output 9.2%, item_ingredient_shortage 0.5% |
| bob-solder-alloy | 9.7% | full_output 8.9%, item_ingredient_shortage 0.8% |
| advanced-circuit | 9.3% | item_ingredient_shortage 9.3% |
| bob-synthetic-wood | 9.2% | full_output 9.2% |
| bob-basic-electronic-components | 9.1% | full_output 8.9%, item_ingredient_shortage 0.2% |
| bob-integrated-electronics | 9.1% | full_output 8.9%, item_ingredient_shortage 0.1% |
| bob-silicon-wafer | 9.0% | full_output 8.8%, item_ingredient_shortage 0.1% |
| copper-cable | 8.7% | full_output 7.6%, item_ingredient_shortage 1.1% |
| carbon | 8.6% | full_output 7.8%, item_ingredient_shortage 0.8% |
| cp-advanced-circuit-board | 8.4% | item_ingredient_shortage 8.4% |
| bob-tinned-copper-cable | 8.4% | full_output 7.7%, item_ingredient_shortage 0.7% |
| bob-electronic-components | 8.3% | full_output 8.2%, item_ingredient_shortage 0.1% |
| cp-processing-board | 8.2% | item_ingredient_shortage 4.9%, full_output 3.4% |
| processing-unit | 8.2% | item_ingredient_shortage 8.2% |
| bob-circuit-board | 8.0% | full_output 8.0%, item_ingredient_shortage 0.1% |
| bob-superior-circuit-board | 7.7% | full_output 7.6%, item_ingredient_shortage 0.0% |
| bob-glass | 7.3% | full_output 7.2%, item_ingredient_shortage 0.1% |
| bob-silicon-nitride | 6.8% | full_output 5.9%, item_ingredient_shortage 0.9% |
| bob-silicon-powder | 2.7% | full_output 2.6%, item_ingredient_shortage 0.1% |
| bob-module-case | 0.0% |  |

## Machines more than 2 points below the utilisation their recipe needs

205 of 1306. Grouped by block and recipe:

| block | recipe | machines | lowest utilisation | needed |
|---|---|---|---|---|
| 3:wafer_slice | bob-silicon-wafer | 15 | 0.000 | 0.945 |
| 5:electronic_components | bob-electronic-components | 13 | 0.000 | 0.952 |
| 5:basic_components | bob-basic-electronic-components | 13 | 0.000 | 0.946 |
| 6:cp_advanced_board | cp-advanced-circuit-board | 12 | 0.069 | 0.952 |
| 2:solder_slice | bob-solder-alloy | 11 | 0.180 | 0.936 |
| 5:integrated_electronics | bob-integrated-electronics | 10 | 0.000 | 0.944 |
| 2:solder_slice | bob-solder | 10 | 0.058 | 0.909 |
| 6:basic_circuit_board | bob-basic-circuit-board | 9 | 0.543 | 0.929 |
| 6:circuit_board | bob-circuit-board | 8 | 0.000 | 0.952 |
| 1a:cable_slice_slice | copper-cable | 8 | 0.256 | 0.948 |
| 4:slice4 | plastic-bar | 8 | 0.277 | 0.913 |
| 1b:cable_slice_1b | copper-cable | 7 | 0.083 | 0.948 |
| 7:advanced_circuit | advanced-circuit | 6 | 0.000 | 0.941 |
| 6:cp_processing_board | cp-processing-board | 6 | 0.044 | 0.952 |
| 6:cp_electronic_board | cp-electronic-circuit-board | 6 | 0.114 | 0.929 |
| 1a:cable_slice_slice | bob-tinned-copper-cable | 6 | 0.341 | 0.952 |
| 5:processing_electronics | bob-processing-electronics | 5 | 0.000 | 0.933 |
| 4:slice4 | bob-resin-wood | 5 | 0.001 | 0.924 |
| 6:superior_board | bob-superior-circuit-board | 5 | 0.059 | 0.952 |
| 4:slice4 | bob-silicon-nitride | 5 | 0.157 | 0.931 |
| 4:slice4 | carbon | 5 | 0.346 | 0.946 |
| 4:slice4 | bob-synthetic-wood | 4 | 0.038 | 0.941 |
| 7:electronic_circuit | electronic-circuit | 4 | 0.643 | 0.929 |
| 6:multi_layer_board | bob-multi-layer-circuit-board | 3 | 0.000 | 0.937 |
| 6:cp_advanced_processing_board | cp-advanced-processing-board | 3 | 0.000 | 0.937 |
| 7:processing_unit | processing-unit | 3 | 0.100 | 0.952 |
| 6:wooden_board | bob-wooden-board | 3 | 0.607 | 0.929 |
| 8:robot_brain_4 | bob-robot-brain-4 | 2 | 0.051 | 0.833 |
| 4:slice4 | bob-glass | 2 | 0.222 | 0.952 |
| 1b:cable_slice_1b | bob-gilded-copper-cable | 2 | 0.318 | 0.750 |
| 6:phenolic_board | bob-phenolic-board | 2 | 0.294 | 0.667 |
| 7:advanced_processing_unit | bob-advanced-processing-unit | 2 | 0.614 | 0.938 |
| 6:fibreglass_board | bob-fibreglass-board | 1 | 0.333 | 0.781 |
| 3:wafer_slice | bob-silicon-powder | 1 | 0.501 | 0.935 |

## Distributor outputs: belt tile in front of the consumer

238 outputs, 720 samples each (every 10 s). Empty in more than 1% of samples: 10.

| distributor | consumer | port | mean items on the tile (max 8) | samples empty |
|---|---|---|---|---|
| dist:bob-advanced-processing-unit | pack15@8:robot_brain_4:7 | Q | 0.08 | 92.1% |
| dist:cp-advanced-circuit-board | pack12@7:advanced_circuit:0 | P | 0.32 | 69.9% |
| dist:processing-unit | 7:advanced_processing_unit | in2 | 0.36 | 64.4% |
| dist:processing-unit | 7:advanced_processing_unit | in15 | 0.40 | 61.0% |
| dist:bob-silicon-powder | 4:slice4 | in118 | 0.78 | 60.7% |
| dist:bob-silicon-nitride | 5:processing_electronics | in2 | 1.15 | 52.2% |
| dist:bob-basic-circuit-board | 6:cp_electronic_board | in41 | 7.32 | 2.4% |
| dist:bob-circuit-board | pack4@6:cp_advanced_board:55 | P | 4.34 | 1.5% |
| dist:bob-basic-circuit-board | 6:cp_electronic_board | in28 | 7.33 | 1.2% |
| dist:bob-circuit-board | pack3@6:cp_advanced_board:42 | P | 2.39 | 1.2% |

## Cause of the shortfall

See `diag/diag.md`: lane imbalance at the electronic components distributor (pack9 takes only one lane).
