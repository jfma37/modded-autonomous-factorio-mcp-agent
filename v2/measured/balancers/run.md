# Whole-chain run, 120 windows of 60 game seconds

Gates: **NOT all passed**

- robot brain mean >= 0.995 /s: NO
- no block of 10 windows below 0.98 /s: NO
- every recipe at or above need (0.5% tolerance): NO
- no machine in no_power: yes
- power below 805 MW: yes

## Numbers

- Warm-up: 9 game min (0.98 /s reached), after the 10 min smoke test.
- Robot brain 4: mean 0.9765 /s, lowest window 0.9, highest 1.0833, lowest 10-window block 0.9417; 7031 delivered.
- Power demand: mean 521.3 MW, min 505.2, max 529.8; lowest coal in any boiler 7.
- UPS: 1243 ticks per real second (21x real time), slowest window 987.3; 391 s wall clock for warm-up and run; most players connected: 1.

## Recipes

| recipe | need crafts/s | mean | mean/need | windows below 99.5% | first such window |
|---|---|---|---|---|---|
| bob-gilded-copper-cable | 24.000 | 23.172 | 0.9655 | 94 | 1 |
| bob-processing-electronics | 14.400 | 13.904 | 0.9655 | 95 | 1 |
| cp-advanced-processing-board | 18.000 | 17.379 | 0.9655 | 95 | 1 |
| bob-multi-layer-circuit-board | 18.000 | 17.557 | 0.9754 | 90 | 30 |
| bob-advanced-processing-unit | 2.000 | 1.953 | 0.9765 | 84 | 37 |
| bob-robot-brain-4 | 1.000 | 0.977 | 0.9768 | 84 | 14 |
| bob-solder | 61.800 | 60.831 | 0.9843 | 120 | 1 |
| bob-solder-alloy | 22.473 | 22.121 | 0.9843 | 120 | 1 |
| bob-integrated-electronics | 67.200 | 66.192 | 0.9850 | 87 | 1 |
| bob-silicon-wafer | 75.400 | 74.462 | 0.9876 | 86 | 1 |
| bob-basic-circuit-board | 104.000 | 103.070 | 0.9911 | 100 | 1 |
| bob-wooden-board | 52.000 | 51.575 | 0.9918 | 84 | 1 |
| cp-electronic-circuit-board | 104.000 | 103.185 | 0.9922 | 114 | 2 |
| copper-cable | 667.200 | 662.047 | 0.9923 | 80 | 1 |
| plastic-bar | 108.600 | 107.802 | 0.9927 | 90 | 1 |
| bob-tinned-copper-cable | 274.133 | 272.249 | 0.9931 | 73 | 1 |
| electronic-circuit | 104.000 | 103.362 | 0.9939 | 89 | 30 |
| bob-basic-electronic-components | 90.800 | 90.364 | 0.9952 | 46 | 1 |
| carbon | 45.400 | 45.270 | 0.9971 | 43 | 49 |
| bob-electronic-components | 124.000 | 123.755 | 0.9980 | 47 | 74 |
| bob-resin-wood | 93.800 | 93.722 | 0.9992 | 31 | 47 |
| cp-processing-board | 32.000 | 31.987 | 0.9996 | 37 | 1 |
| processing-unit | 8.000 | 8.001 | 1.0001 | 21 | 100 |
| bob-silicon-nitride | 14.400 | 14.402 | 1.0002 | 50 | 71 |
| bob-synthetic-wood | 88.900 | 89.046 | 1.0016 | 9 | 46 |
| bob-superior-circuit-board | 32.000 | 32.085 | 1.0026 | 19 | 8 |
| bob-fibreglass-board | 25.000 | 25.083 | 1.0033 | 77 | 38 |
| advanced-circuit | 32.000 | 32.153 | 1.0048 | 13 | 108 |
| bob-glass | 25.000 | 25.208 | 1.0083 | 66 | 47 |
| cp-advanced-circuit-board | 64.000 | 64.655 | 1.0102 | 4 | 117 |
| bob-circuit-board | 64.000 | 65.045 | 1.0163 | 0 | - |
| bob-phenolic-board | 32.000 | 32.819 | 1.0256 | 0 | - |
| bob-silicon-powder | 14.400 | 15.093 | 1.0481 | 21 | 91 |
| bob-module-case | 1.000 | 1.200 | 1.2000 | 0 | - |

Idle time over all machines: 6.3%.

## Idle time per machine

| machine | not working | why |
|---|---|---|
| bob-chemical-plant-4 | 7.8% | full_output 7.8% |
| bob-electric-chemical-mixing-furnace-2 | 6.4% | full_output 5.6%, item_ingredient_shortage 0.8% |
| bob-electronics-machine-3 | 6.2% | full_output 4.2%, item_ingredient_shortage 2.0% |
| bob-assembling-machine-6 | 6.2% | full_output 6.0%, item_ingredient_shortage 0.3% |

## Idle time per recipe

| recipe | not working | why |
|---|---|---|
| bob-phenolic-board | 31.7% | full_output 25.4%, item_ingredient_shortage 6.3% |
| bob-gilded-copper-cable | 28.0% | full_output 26.7%, item_ingredient_shortage 1.3% |
| bob-fibreglass-board | 21.7% | item_ingredient_shortage 11.1%, full_output 10.6% |
| bob-robot-brain-4 | 18.8% | item_ingredient_shortage 18.8% |
| bob-solder | 10.1% | full_output 7.3%, item_ingredient_shortage 2.8% |
| bob-processing-electronics | 9.9% | full_output 9.7%, item_ingredient_shortage 0.3% |
| plastic-bar | 9.6% | full_output 9.6% |
| cp-advanced-processing-board | 9.5% | item_ingredient_shortage 8.8%, full_output 0.7% |
| bob-multi-layer-circuit-board | 8.6% | full_output 8.4%, item_ingredient_shortage 0.1% |
| bob-advanced-processing-unit | 8.3% | item_ingredient_shortage 8.3% |
| bob-wooden-board | 8.0% | full_output 4.2%, item_ingredient_shortage 3.8% |
| electronic-circuit | 8.0% | item_ingredient_shortage 6.5%, full_output 1.4% |
| bob-basic-circuit-board | 7.9% | full_output 6.9%, item_ingredient_shortage 1.0% |
| cp-electronic-circuit-board | 7.8% | item_ingredient_shortage 7.1%, full_output 0.6% |
| bob-solder-alloy | 7.7% | full_output 6.8%, item_ingredient_shortage 0.9% |
| bob-resin-wood | 7.6% | full_output 7.3%, item_ingredient_shortage 0.3% |
| bob-integrated-electronics | 7.0% | full_output 7.0%, item_ingredient_shortage 0.1% |
| bob-silicon-wafer | 6.7% | full_output 6.4%, item_ingredient_shortage 0.3% |
| bob-silicon-nitride | 6.6% | full_output 5.3%, item_ingredient_shortage 1.3% |
| carbon | 6.0% | full_output 5.5%, item_ingredient_shortage 0.5% |
| copper-cable | 6.0% | full_output 4.5%, item_ingredient_shortage 1.5% |
| advanced-circuit | 5.5% | item_ingredient_shortage 4.5%, full_output 1.1% |
| bob-synthetic-wood | 5.5% | full_output 5.5% |
| bob-tinned-copper-cable | 5.5% | full_output 4.6%, item_ingredient_shortage 0.9% |
| bob-basic-electronic-components | 5.1% | full_output 4.8%, item_ingredient_shortage 0.3% |
| bob-electronic-components | 5.1% | full_output 4.6%, item_ingredient_shortage 0.4% |
| cp-processing-board | 5.0% | item_ingredient_shortage 3.9%, full_output 1.1% |
| processing-unit | 4.8% | item_ingredient_shortage 3.0%, full_output 1.8% |
| bob-superior-circuit-board | 4.5% | full_output 4.4%, item_ingredient_shortage 0.1% |
| bob-glass | 4.0% | full_output 3.8%, item_ingredient_shortage 0.1% |
| cp-advanced-circuit-board | 3.9% | item_ingredient_shortage 3.7%, full_output 0.1% |
| bob-circuit-board | 3.2% | full_output 3.1%, item_ingredient_shortage 0.1% |
| bob-silicon-powder | 2.0% | full_output 2.0% |
| bob-module-case | 0.0% |  |

## Machines more than 2 points below the utilisation their recipe needs

206 of 1306. Grouped by block and recipe:

| block | recipe | machines | lowest utilisation | needed |
|---|---|---|---|---|
| 5:basic_components | bob-basic-electronic-components | 20 | 0.498 | 0.946 |
| 3:wafer_slice | bob-silicon-wafer | 17 | 0.040 | 0.945 |
| 5:electronic_components | bob-electronic-components | 10 | 0.000 | 0.952 |
| 2:solder_slice | bob-solder | 10 | 0.001 | 0.909 |
| 7:advanced_circuit | advanced-circuit | 9 | 0.347 | 0.941 |
| 1a:cable_slice_slice | copper-cable | 9 | 0.608 | 0.948 |
| 2:solder_slice | bob-solder-alloy | 8 | 0.001 | 0.936 |
| 5:integrated_electronics | bob-integrated-electronics | 8 | 0.049 | 0.944 |
| 6:cp_advanced_board | cp-advanced-circuit-board | 8 | 0.491 | 0.952 |
| 6:cp_processing_board | cp-processing-board | 8 | 0.643 | 0.952 |
| 4:slice4 | plastic-bar | 7 | 0.002 | 0.913 |
| 1a:cable_slice_slice | bob-tinned-copper-cable | 7 | 0.666 | 0.952 |
| 6:cp_electronic_board | cp-electronic-circuit-board | 7 | 0.687 | 0.929 |
| 6:circuit_board | bob-circuit-board | 6 | 0.081 | 0.952 |
| 6:basic_circuit_board | bob-basic-circuit-board | 6 | 0.330 | 0.929 |
| 6:cp_advanced_processing_board | cp-advanced-processing-board | 6 | 0.395 | 0.937 |
| 1b:cable_slice_1b | copper-cable | 6 | 0.506 | 0.948 |
| 4:slice4 | bob-resin-wood | 5 | 0.002 | 0.924 |
| 5:processing_electronics | bob-processing-electronics | 5 | 0.159 | 0.933 |
| 4:slice4 | bob-silicon-nitride | 5 | 0.401 | 0.931 |
| 6:superior_board | bob-superior-circuit-board | 4 | 0.024 | 0.952 |
| 6:multi_layer_board | bob-multi-layer-circuit-board | 4 | 0.364 | 0.937 |
| 4:slice4 | carbon | 4 | 0.482 | 0.946 |
| 7:electronic_circuit | electronic-circuit | 4 | 0.741 | 0.929 |
| 6:wooden_board | bob-wooden-board | 4 | 0.873 | 0.929 |
| 7:processing_unit | processing-unit | 3 | 0.328 | 0.952 |
| 4:slice4 | bob-synthetic-wood | 3 | 0.397 | 0.941 |
| 8:robot_brain_4 | bob-robot-brain-4 | 2 | 0.101 | 0.833 |
| 6:phenolic_board | bob-phenolic-board | 2 | 0.008 | 0.667 |
| 4:slice4 | bob-glass | 2 | 0.338 | 0.952 |
| 1b:cable_slice_1b | bob-gilded-copper-cable | 2 | 0.408 | 0.750 |
| 7:advanced_processing_unit | bob-advanced-processing-unit | 2 | 0.661 | 0.938 |
| 3:wafer_slice | bob-silicon-powder | 2 | 0.718 | 0.935 |
| 6:fibreglass_board | bob-fibreglass-board | 1 | 0.658 | 0.781 |

## Distributor outputs: belt tile in front of the consumer

238 outputs, 720 samples each (every 10 s). Empty in more than 1% of samples: 23.

| distributor | consumer | port | mean items on the tile (max 8) | samples empty |
|---|---|---|---|---|
| dist:bob-circuit-board | pack3@6:cp_advanced_board:0 | P | 0.08 | 97.9% |
| dist:bob-advanced-processing-unit | pack15@8:robot_brain_4:7 | Q | 0.15 | 85.8% |
| dist:bob-silicon-powder | 4:slice4 | in118 | 0.51 | 74.7% |
| dist:bob-circuit-board | pack3@6:cp_advanced_board:28 | P | 2.26 | 60.0% |
| dist:processing-unit | 7:advanced_processing_unit | in2 | 1.21 | 39.0% |
| dist:processing-unit | 7:advanced_processing_unit | in15 | 3.83 | 36.0% |
| dist:plastic-bar | 5:electronic_components | in41 | 1.94 | 24.6% |
| dist:plastic-bar | 5:electronic_components | in28 | 1.81 | 21.8% |
| dist:bob-solder | pack10@6:cp_advanced_processing_board:7 | Q | 1.64 | 21.4% |
| dist:cp-advanced-circuit-board | pack12@7:advanced_circuit:0 | P | 1.26 | 14.4% |
| dist:bob-solder | pack5@6:cp_processing_board:7 | Q | 2.62 | 9.4% |
| dist:bob-solder | pack10@6:cp_advanced_processing_board:35 | Q | 2.57 | 6.4% |
| dist:bob-resin | 6:phenolic_board | in6 | 2.03 | 5.3% |
| dist:advanced-circuit | 7:processing_unit | in8 | 3.85 | 4.7% |
| dist:bob-silicon-powder | 4:slice4 | in128 | 3.87 | 2.9% |
| dist:bob-silicon-powder | 4:slice4 | in131 | 5.63 | 2.8% |
| dist:cp-electronic-circuit-board | 7:electronic_circuit | in17 | 2.59 | 2.5% |
| dist:bob-solder | pack10@6:cp_advanced_processing_board:49 | Q | 2.80 | 2.4% |
| dist:bob-fibreglass-board | 6:superior_board | in15 | 3.57 | 2.4% |
| dist:bob-phenolic-board | 6:circuit_board | in2 | 3.42 | 1.9% |
| dist:bob-fibreglass-board | 6:superior_board | in2 | 3.50 | 1.5% |
| dist:bob-wooden-board | 6:basic_circuit_board | in54 | 1.89 | 1.4% |
| dist:bob-phenolic-board | 6:circuit_board | in15 | 3.60 | 1.2% |

## Where it stops

See `diag/diag.md`: robot brain 4 <- advanced processing unit <- cp-advanced-processing-board <- solder starved at the four pack10 belts; the solder makers are output-blocked (7.3%) while the solder distributor passes only 301.6 of 309 /s (lane L congested inside it).

## Setup and import

Built from `v2/assembly/final.txt` (md5 7e207dc49b29b94ca89c27db4f210a03, main b72e9e0): 52,397 of 52,397 entities, no shift, 0 differences in position, direction, recipe (1,306), underground types (2,432), loader types and filters (72 / 70), infinity pipe fluids (33), 598 inserters with custom vectors; one electric network (499 poles, 503 wires = design). Only note: 2 water infinity pipes read 15 degrees where the design lists none (default water temperature). The world held 60 water tiles left by stage 2 (4..23 x 241..242 and 22..74 x 460..461); I replaced them with `lab-dark-1` before the import. Saves: `factorio-testworld-v2-before-run-balancers` (+ `backup-2026-12-17-before-run-balancers.zip`) and `factorio-testworld-v2-balancers-run1`.
