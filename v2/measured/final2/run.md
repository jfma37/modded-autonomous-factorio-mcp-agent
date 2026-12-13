# Whole-chain run, 120 windows of 60 game seconds

Gates: **NOT all passed**

- robot brain mean >= 0.995 /s: NO
- no block of 10 windows below 0.98 /s: NO
- every recipe at or above need (0.5% tolerance): NO
- no machine in no_power: yes
- power below 805 MW: yes

## Numbers

- Warm-up: 6 game min (0.98 /s reached), after the 10 min smoke test.
- Robot brain 4: mean 0.9233 /s, lowest window 0.8667, highest 1.0, lowest 10-window block 0.9117; 6648 delivered.
- Power demand: mean 492.9 MW, min 479.2, max 504.3; lowest coal in any boiler 7.
- UPS: 1174 ticks per real second (20x real time), slowest window 1072.7; 398 s wall clock for warm-up and run; most players connected: 0.

## Recipes

| recipe | need crafts/s | mean | mean/need | windows below 99.5% | first such window |
|---|---|---|---|---|---|
| bob-gilded-copper-cable | 24.000 | 21.970 | 0.9154 | 120 | 1 |
| bob-processing-electronics | 14.400 | 13.182 | 0.9154 | 120 | 1 |
| cp-advanced-processing-board | 18.000 | 16.478 | 0.9154 | 120 | 1 |
| bob-advanced-processing-unit | 2.000 | 1.845 | 0.9227 | 117 | 1 |
| bob-robot-brain-4 | 1.000 | 0.923 | 0.9234 | 116 | 2 |
| bob-multi-layer-circuit-board | 18.000 | 16.773 | 0.9319 | 109 | 12 |
| cp-electronic-circuit-board | 104.000 | 97.149 | 0.9341 | 120 | 1 |
| bob-silicon-wafer | 75.400 | 70.448 | 0.9343 | 120 | 1 |
| electronic-circuit | 104.000 | 97.192 | 0.9345 | 120 | 1 |
| bob-integrated-electronics | 67.200 | 62.826 | 0.9349 | 120 | 1 |
| bob-basic-circuit-board | 104.000 | 97.272 | 0.9353 | 120 | 1 |
| bob-wooden-board | 52.000 | 48.637 | 0.9353 | 120 | 1 |
| bob-solder | 61.800 | 57.817 | 0.9356 | 120 | 1 |
| bob-solder-alloy | 22.473 | 21.025 | 0.9356 | 120 | 1 |
| bob-basic-electronic-components | 90.800 | 84.993 | 0.9361 | 120 | 1 |
| copper-cable | 667.200 | 624.606 | 0.9362 | 120 | 1 |
| bob-tinned-copper-cable | 274.133 | 257.017 | 0.9376 | 120 | 1 |
| carbon | 45.400 | 42.645 | 0.9393 | 120 | 1 |
| bob-electronic-components | 124.000 | 116.575 | 0.9401 | 120 | 1 |
| advanced-circuit | 32.000 | 30.110 | 0.9409 | 120 | 1 |
| plastic-bar | 108.600 | 102.184 | 0.9409 | 120 | 1 |
| cp-advanced-circuit-board | 64.000 | 60.231 | 0.9411 | 120 | 1 |
| processing-unit | 8.000 | 7.537 | 0.9421 | 120 | 1 |
| bob-resin-wood | 93.800 | 88.630 | 0.9449 | 120 | 1 |
| bob-circuit-board | 64.000 | 60.484 | 0.9451 | 120 | 1 |
| bob-synthetic-wood | 88.900 | 84.080 | 0.9458 | 120 | 1 |
| cp-processing-board | 32.000 | 30.378 | 0.9493 | 120 | 1 |
| bob-superior-circuit-board | 32.000 | 30.645 | 0.9577 | 90 | 1 |
| bob-fibreglass-board | 25.000 | 23.984 | 0.9593 | 109 | 12 |
| bob-glass | 25.000 | 24.049 | 0.9620 | 93 | 28 |
| bob-phenolic-board | 32.000 | 30.791 | 0.9622 | 84 | 37 |
| bob-silicon-nitride | 14.400 | 13.966 | 0.9699 | 82 | 1 |
| bob-module-case | 1.000 | 0.991 | 0.9906 | 83 | 32 |
| bob-silicon-powder | 14.400 | 14.700 | 1.0208 | 0 | - |

Idle time over all machines: 7.2%.

## Idle time per machine

| machine | not working | why |
|---|---|---|
| bob-chemical-plant-4 | 8.8% | full_output 8.8% |
| bob-electronics-machine-3 | 7.3% | full_output 5.7%, item_ingredient_shortage 1.6% |
| bob-assembling-machine-6 | 7.0% | full_output 6.8%, item_ingredient_shortage 0.2% |
| bob-electric-chemical-mixing-furnace-2 | 5.9% | full_output 5.2%, item_ingredient_shortage 0.6% |

## Idle time per recipe

| recipe | not working | why |
|---|---|---|
| bob-fibreglass-board | 24.0% | full_output 17.8%, item_ingredient_shortage 6.2% |
| bob-module-case | 18.5% | full_output 16.4%, item_ingredient_shortage 2.0% |
| bob-wooden-board | 13.6% | full_output 9.2%, item_ingredient_shortage 4.3% |
| bob-advanced-processing-unit | 13.2% | item_ingredient_shortage 13.2% |
| bob-processing-electronics | 11.3% | full_output 11.2%, item_ingredient_shortage 0.1% |
| cp-advanced-processing-board | 10.9% | item_ingredient_shortage 10.9% |
| bob-tinned-copper-cable | 10.5% | full_output 9.9%, item_ingredient_shortage 0.7% |
| copper-cable | 10.5% | full_output 8.8%, item_ingredient_shortage 1.7% |
| bob-solder | 9.4% | full_output 7.7%, item_ingredient_shortage 1.7% |
| plastic-bar | 8.8% | full_output 8.8% |
| bob-multi-layer-circuit-board | 8.8% | full_output 8.7%, item_ingredient_shortage 0.1% |
| bob-synthetic-wood | 8.6% | full_output 8.6% |
| bob-silicon-wafer | 8.5% | full_output 8.2%, item_ingredient_shortage 0.3% |
| bob-solder-alloy | 7.9% | full_output 7.1%, item_ingredient_shortage 0.8% |
| bob-gilded-copper-cable | 7.7% | full_output 7.2%, item_ingredient_shortage 0.6% |
| bob-robot-brain-4 | 7.6% | item_ingredient_shortage 7.6% |
| carbon | 7.4% | full_output 6.7%, item_ingredient_shortage 0.7% |
| bob-basic-electronic-components | 6.7% | full_output 6.5%, item_ingredient_shortage 0.2% |
| cp-electronic-circuit-board | 6.7% | full_output 6.3%, item_ingredient_shortage 0.4% |
| electronic-circuit | 6.6% | full_output 5.9%, item_ingredient_shortage 0.8% |
| bob-basic-circuit-board | 6.6% | full_output 5.7%, item_ingredient_shortage 0.9% |
| bob-integrated-electronics | 6.5% | full_output 6.5%, item_ingredient_shortage 0.0% |
| bob-electronic-components | 6.4% | full_output 6.3%, item_ingredient_shortage 0.1% |
| bob-resin-wood | 6.3% | full_output 6.0%, item_ingredient_shortage 0.3% |
| processing-unit | 6.0% | item_ingredient_shortage 3.7%, full_output 2.3% |
| cp-advanced-circuit-board | 5.9% | item_ingredient_shortage 4.8%, full_output 1.1% |
| advanced-circuit | 5.9% | item_ingredient_shortage 4.2%, full_output 1.8% |
| bob-circuit-board | 5.5% | full_output 5.4%, item_ingredient_shortage 0.1% |
| cp-processing-board | 5.0% | full_output 4.2%, item_ingredient_shortage 0.8% |
| bob-phenolic-board | 4.2% | item_ingredient_shortage 2.4%, full_output 1.8% |
| bob-superior-circuit-board | 4.2% | full_output 4.1%, item_ingredient_shortage 0.2% |
| bob-glass | 3.9% | full_output 3.7%, item_ingredient_shortage 0.2% |
| bob-silicon-nitride | 2.9% | full_output 2.5%, item_ingredient_shortage 0.4% |
| bob-silicon-powder | 0.0% |  |

## Machines more than 2 points below the utilisation their recipe needs

240 of 1244. Grouped by block and recipe:

| block | recipe | machines | lowest utilisation | needed |
|---|---|---|---|---|
| 5:basic_components | bob-basic-electronic-components | 22 | 0.005 | 0.998 |
| 2:solder_slice | bob-solder-alloy | 18 | 0.636 | 0.983 |
| 3:wafer_slice | bob-silicon-wafer | 17 | 0.004 | 0.979 |
| 6:cp_advanced_board | cp-advanced-circuit-board | 16 | 0.290 | 1.000 |
| 6:cp_advanced_processing_board | cp-advanced-processing-board | 16 | 0.810 | 0.978 |
| 6:circuit_board | bob-circuit-board | 12 | 0.158 | 1.000 |
| 5:electronic_components | bob-electronic-components | 11 | 0.000 | 0.995 |
| 1a:cable_slice_slice | copper-cable | 11 | 0.221 | 0.959 |
| 5:integrated_electronics | bob-integrated-electronics | 9 | 0.000 | 1.000 |
| 2:solder_slice | bob-solder | 9 | 0.000 | 0.966 |
| 7:advanced_circuit | advanced-circuit | 9 | 0.259 | 1.000 |
| 1b:cable_slice_1b | copper-cable | 9 | 0.420 | 0.959 |
| 1a:cable_slice_slice | bob-tinned-copper-cable | 8 | 0.292 | 0.952 |
| 4:slice4 | plastic-bar | 6 | 0.056 | 0.970 |
| 6:cp_processing_board | cp-processing-board | 6 | 0.314 | 1.000 |
| 4:slice4 | bob-resin-wood | 5 | 0.170 | 0.993 |
| 4:slice4 | bob-synthetic-wood | 5 | 0.254 | 0.977 |
| 6:superior_board | bob-superior-circuit-board | 5 | 0.349 | 1.000 |
| 4:slice4 | carbon | 5 | 0.475 | 0.987 |
| 6:basic_circuit_board | bob-basic-circuit-board | 5 | 0.521 | 1.000 |
| 6:wooden_board | bob-wooden-board | 5 | 0.670 | 0.929 |
| 5:processing_electronics | bob-processing-electronics | 4 | 0.000 | 0.969 |
| 6:cp_electronic_board | cp-electronic-circuit-board | 4 | 0.146 | 1.000 |
| 6:multi_layer_board | bob-multi-layer-circuit-board | 3 | 0.091 | 0.978 |
| 7:processing_unit | processing-unit | 3 | 0.259 | 1.000 |
| 7:electronic_circuit | electronic-circuit | 3 | 0.263 | 1.000 |
| 6:phenolic_board | bob-phenolic-board | 3 | 0.945 | 1.000 |
| 7:advanced_processing_unit | bob-advanced-processing-unit | 2 | 0.414 | 0.938 |
| 4:slice4 | bob-silicon-nitride | 2 | 0.571 | 1.000 |
| 4:slice4 | bob-glass | 2 | 0.613 | 1.000 |
| 6:fibreglass_board | bob-fibreglass-board | 2 | 0.509 | 0.781 |
| 8:robot_brain_4 | bob-robot-brain-4 | 1 | 0.621 | 1.000 |
| 8:module_case | bob-module-case | 1 | 0.477 | 0.833 |
| 1b:cable_slice_1b | bob-gilded-copper-cable | 1 | 0.746 | 1.000 |

## Distributor outputs: belt tile in front of the consumer

236 outputs, 720 samples each (every 10 s). Empty in more than 1% of samples: 17.

| distributor | consumer | port | mean items on the tile (max 8) | samples empty |
|---|---|---|---|---|
| dist:bob-advanced-processing-unit | pack13@8:robot_brain_4:7 | Q | 0.10 | 90.0% |
| dist:bob-silicon-powder | 4:slice4 | in115 | 2.12 | 57.6% |
| dist:cp-advanced-circuit-board | pack11@7:advanced_circuit:0 | P | 1.01 | 35.4% |
| dist:bob-superior-circuit-board | pack3@6:cp_processing_board:49 | P | 1.98 | 27.8% |
| dist:bob-fibreglass-board | 6:superior_board | in2 | 2.35 | 23.6% |
| dist:advanced-circuit | 7:processing_unit | in8 | 3.49 | 18.8% |
| dist:processing-unit | 7:advanced_processing_unit | in15 | 4.61 | 16.8% |
| dist:processing-unit | 7:advanced_processing_unit | in2 | 2.27 | 13.5% |
| dist:bob-basic-circuit-board | 6:cp_electronic_board | in41 | 1.26 | 13.5% |
| dist:bob-multi-layer-circuit-board | pack6@6:cp_advanced_processing_board:35 | P | 2.25 | 10.3% |
| dist:cp-advanced-processing-board | pack12@7:advanced_processing_unit:9 | P | 2.30 | 8.5% |
| dist:bob-fibreglass-board | 6:superior_board | in15 | 4.92 | 8.3% |
| dist:bob-basic-circuit-board | 6:cp_electronic_board | in28 | 1.38 | 7.2% |
| dist:bob-superior-circuit-board | pack3@6:cp_processing_board:35 | P | 4.18 | 4.0% |
| dist:bob-superior-circuit-board | pack3@6:cp_processing_board:7 | P | 4.78 | 2.6% |
| dist:bob-circuit-board | pack2@6:cp_advanced_board:14 | P | 2.09 | 1.5% |
| dist:bob-silicon-powder | 4:slice4 | in102 | 3.24 | 1.5% |

## Against the first run (../final/run.md)

| | first run | this run |
|---|---|---|
| robot brain 4 /s, mean | 0.6960 | 0.9233 |
| lowest 60 s window | 0.6667 | 0.8667 |
| idle time, all machines | 31.3% | 7.2% |
| power demand, mean MW | 368.5 | 492.9 |

## Where the shortfall sits (observed, cause not confirmed)

- Almost every recipe runs at 91.5 to 96% of need, so one or a few links hold the chain and the rest backs up.
- Traced from the robot brain upwards (diag.json, 60 samples): the robot brain waits for the advanced processing unit,
  that waits for the cp advanced processing board, and that waits for integrated electronics and processing electronics
  (through lane packer 7). The producers of both stand partly on full output.
- Integrated electronics distributor: inputs backed up (3 to 8 items on the tile), outputs 8 to 14 sparse at 89 to 92%
  of demand, outputs 6 and 7 at 70 and 64%, outputs 0 to 5 at 100%. Whether the distributor or the lane packers behind
  it limit the flow needs a splitter-level test; this run does not decide it.
- Of the outputs below 98% (rates.md), those with a full belt tile are not short of supply: the consumer does not take.

## Fidelity and import

`final.txt` imported as committed. 28,513 of 28,513 entities, no differences in position, direction, recipe, filters,
underground types, inserter vectors (all 572) or wires (489, one network). The two entries in fidelity.json are water
pipes for which the design gives no temperature and the game shows 15.
