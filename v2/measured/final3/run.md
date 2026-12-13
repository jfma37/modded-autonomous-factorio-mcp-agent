# Whole-chain run, 120 windows of 60 game seconds

Gates: **NOT all passed**

- robot brain mean >= 0.995 /s: NO
- no block of 10 windows below 0.98 /s: NO
- every recipe at or above need (0.5% tolerance): NO
- no machine in no_power: yes
- power below 805 MW: yes

## Numbers

- Warm-up: 4 game min (0.98 /s reached), after the 10 min smoke test.
- Robot brain 4: mean 0.9472 /s, lowest window 0.8833, highest 1.0, lowest 10-window block 0.93; 6820 delivered.
- Power demand: mean 497.7 MW, min 494.3, max 507.9; lowest coal in any boiler 7.
- UPS: 1182 ticks per real second (20x real time), slowest window 1092.5; 390 s wall clock for warm-up and run; most players connected: 0.

## Recipes

| recipe | need crafts/s | mean | mean/need | windows below 99.5% | first such window |
|---|---|---|---|---|---|
| cp-advanced-circuit-board | 64.000 | 60.203 | 0.9407 | 120 | 1 |
| advanced-circuit | 32.000 | 30.183 | 0.9432 | 120 | 1 |
| cp-electronic-circuit-board | 104.000 | 98.144 | 0.9437 | 120 | 1 |
| electronic-circuit | 104.000 | 98.202 | 0.9442 | 120 | 1 |
| bob-basic-electronic-components | 90.800 | 85.744 | 0.9443 | 120 | 1 |
| bob-circuit-board | 64.000 | 60.433 | 0.9443 | 119 | 1 |
| bob-gilded-copper-cable | 24.000 | 22.675 | 0.9448 | 120 | 1 |
| bob-processing-electronics | 14.400 | 13.605 | 0.9448 | 120 | 1 |
| carbon | 45.400 | 42.904 | 0.9450 | 120 | 1 |
| cp-advanced-processing-board | 18.000 | 17.012 | 0.9451 | 120 | 1 |
| bob-basic-circuit-board | 104.000 | 98.347 | 0.9456 | 120 | 1 |
| bob-wooden-board | 52.000 | 49.174 | 0.9456 | 120 | 1 |
| bob-solder-alloy | 22.473 | 21.258 | 0.9459 | 120 | 1 |
| bob-solder | 61.800 | 58.461 | 0.9460 | 120 | 1 |
| copper-cable | 667.200 | 631.412 | 0.9464 | 120 | 1 |
| bob-electronic-components | 124.000 | 117.396 | 0.9467 | 120 | 1 |
| bob-robot-brain-4 | 1.000 | 0.947 | 0.9471 | 115 | 1 |
| processing-unit | 8.000 | 7.577 | 0.9471 | 120 | 1 |
| bob-advanced-processing-unit | 2.000 | 1.895 | 0.9473 | 118 | 2 |
| bob-tinned-copper-cable | 274.133 | 259.680 | 0.9473 | 120 | 1 |
| bob-silicon-wafer | 75.400 | 71.474 | 0.9479 | 120 | 1 |
| bob-integrated-electronics | 67.200 | 63.850 | 0.9501 | 120 | 1 |
| plastic-bar | 108.600 | 103.264 | 0.9509 | 120 | 1 |
| bob-resin-wood | 93.800 | 89.330 | 0.9523 | 119 | 2 |
| bob-synthetic-wood | 88.900 | 84.694 | 0.9527 | 120 | 1 |
| cp-processing-board | 32.000 | 30.535 | 0.9542 | 120 | 1 |
| bob-multi-layer-circuit-board | 18.000 | 17.210 | 0.9561 | 101 | 20 |
| bob-phenolic-board | 32.000 | 30.788 | 0.9621 | 83 | 38 |
| bob-superior-circuit-board | 32.000 | 30.813 | 0.9629 | 95 | 1 |
| bob-fibreglass-board | 25.000 | 24.283 | 0.9713 | 102 | 10 |
| bob-glass | 25.000 | 24.340 | 0.9736 | 90 | 31 |
| bob-silicon-nitride | 14.400 | 14.324 | 0.9947 | 39 | 1 |
| bob-module-case | 1.000 | 1.018 | 1.0181 | 65 | 36 |
| bob-silicon-powder | 14.400 | 14.700 | 1.0208 | 0 | - |

Idle time over all machines: 6.3%.

## Idle time per machine

| machine | not working | why |
|---|---|---|
| bob-chemical-plant-4 | 7.3% | full_output 7.3% |
| bob-electronics-machine-3 | 6.5% | full_output 4.8%, item_ingredient_shortage 1.7% |
| bob-assembling-machine-6 | 5.9% | full_output 5.7%, item_ingredient_shortage 0.2% |
| bob-electric-chemical-mixing-furnace-2 | 4.6% | full_output 4.0%, item_ingredient_shortage 0.6% |

## Idle time per recipe

| recipe | not working | why |
|---|---|---|
| bob-fibreglass-board | 26.6% | full_output 18.8%, item_ingredient_shortage 7.8% |
| bob-module-case | 16.4% | full_output 16.4% |
| bob-wooden-board | 12.1% | full_output 7.5%, item_ingredient_shortage 4.6% |
| bob-advanced-processing-unit | 11.3% | item_ingredient_shortage 11.3% |
| bob-tinned-copper-cable | 10.0% | full_output 9.4%, item_ingredient_shortage 0.6% |
| copper-cable | 9.3% | full_output 7.7%, item_ingredient_shortage 1.6% |
| bob-processing-electronics | 8.4% | full_output 6.8%, item_ingredient_shortage 1.5% |
| bob-solder | 8.2% | full_output 6.2%, item_ingredient_shortage 2.1% |
| plastic-bar | 8.0% | full_output 8.0% |
| cp-advanced-processing-board | 7.5% | full_output 6.6%, item_ingredient_shortage 1.0% |
| bob-silicon-wafer | 7.2% | full_output 6.9%, item_ingredient_shortage 0.3% |
| bob-solder-alloy | 7.1% | full_output 6.2%, item_ingredient_shortage 0.9% |
| carbon | 6.9% | full_output 6.1%, item_ingredient_shortage 0.8% |
| bob-synthetic-wood | 6.5% | full_output 6.5% |
| bob-multi-layer-circuit-board | 6.4% | full_output 6.4%, item_ingredient_shortage 0.0% |
| cp-advanced-circuit-board | 5.9% | item_ingredient_shortage 5.9%, full_output 0.1% |
| electronic-circuit | 5.8% | full_output 4.9%, item_ingredient_shortage 0.9% |
| bob-electronic-components | 5.7% | full_output 5.6%, item_ingredient_shortage 0.1% |
| bob-basic-electronic-components | 5.7% | full_output 5.1%, item_ingredient_shortage 0.6% |
| advanced-circuit | 5.7% | item_ingredient_shortage 5.6%, full_output 0.1% |
| cp-electronic-circuit-board | 5.7% | full_output 5.3%, item_ingredient_shortage 0.4% |
| bob-circuit-board | 5.6% | full_output 5.5%, item_ingredient_shortage 0.1% |
| bob-basic-circuit-board | 5.5% | full_output 4.6%, item_ingredient_shortage 0.9% |
| bob-resin-wood | 5.4% | full_output 5.2%, item_ingredient_shortage 0.2% |
| bob-robot-brain-4 | 5.3% | item_ingredient_shortage 5.3% |
| processing-unit | 5.2% | item_ingredient_shortage 5.2% |
| bob-gilded-copper-cable | 5.1% | full_output 4.6%, item_ingredient_shortage 0.5% |
| bob-integrated-electronics | 5.0% | full_output 4.9%, item_ingredient_shortage 0.1% |
| cp-processing-board | 4.7% | full_output 2.8%, item_ingredient_shortage 1.8% |
| bob-phenolic-board | 4.3% | full_output 2.3%, item_ingredient_shortage 2.0% |
| bob-superior-circuit-board | 3.7% | full_output 3.5%, item_ingredient_shortage 0.2% |
| bob-glass | 2.6% | full_output 2.4%, item_ingredient_shortage 0.2% |
| bob-silicon-nitride | 0.4% | item_ingredient_shortage 0.4% |
| bob-silicon-powder | 0.0% |  |

## Machines more than 2 points below the utilisation their recipe needs

204 of 1244. Grouped by block and recipe:

| block | recipe | machines | lowest utilisation | needed |
|---|---|---|---|---|
| 5:basic_components | bob-basic-electronic-components | 21 | 0.001 | 0.998 |
| 2:solder_slice | bob-solder-alloy | 18 | 0.636 | 0.983 |
| 3:wafer_slice | bob-silicon-wafer | 15 | 0.001 | 0.979 |
| 6:cp_advanced_board | cp-advanced-circuit-board | 12 | 0.121 | 1.000 |
| 2:solder_slice | bob-solder | 10 | 0.000 | 0.966 |
| 6:cp_processing_board | cp-processing-board | 10 | 0.243 | 1.000 |
| 1a:cable_slice_slice | copper-cable | 9 | 0.227 | 0.959 |
| 1b:cable_slice_1b | copper-cable | 9 | 0.459 | 0.959 |
| 5:electronic_components | bob-electronic-components | 8 | 0.000 | 0.995 |
| 7:advanced_circuit | advanced-circuit | 8 | 0.076 | 1.000 |
| 6:circuit_board | bob-circuit-board | 7 | 0.064 | 1.000 |
| 5:integrated_electronics | bob-integrated-electronics | 6 | 0.000 | 1.000 |
| 4:slice4 | plastic-bar | 6 | 0.225 | 0.970 |
| 1a:cable_slice_slice | bob-tinned-copper-cable | 6 | 0.303 | 0.952 |
| 4:slice4 | carbon | 6 | 0.562 | 0.987 |
| 5:processing_electronics | bob-processing-electronics | 5 | 0.009 | 0.969 |
| 6:basic_circuit_board | bob-basic-circuit-board | 5 | 0.512 | 1.000 |
| 6:wooden_board | bob-wooden-board | 5 | 0.722 | 0.929 |
| 6:cp_electronic_board | cp-electronic-circuit-board | 4 | 0.047 | 1.000 |
| 6:superior_board | bob-superior-circuit-board | 4 | 0.364 | 1.000 |
| 6:phenolic_board | bob-phenolic-board | 4 | 0.944 | 1.000 |
| 6:cp_advanced_processing_board | cp-advanced-processing-board | 3 | 0.002 | 0.978 |
| 4:slice4 | bob-synthetic-wood | 3 | 0.261 | 0.977 |
| 7:processing_unit | processing-unit | 3 | 0.314 | 1.000 |
| 7:electronic_circuit | electronic-circuit | 3 | 0.379 | 1.000 |
| 6:multi_layer_board | bob-multi-layer-circuit-board | 2 | 0.159 | 0.978 |
| 4:slice4 | bob-resin-wood | 2 | 0.183 | 0.993 |
| 7:advanced_processing_unit | bob-advanced-processing-unit | 2 | 0.554 | 0.938 |
| 6:fibreglass_board | bob-fibreglass-board | 2 | 0.468 | 0.781 |
| 4:slice4 | bob-glass | 2 | 0.734 | 1.000 |
| 8:module_case | bob-module-case | 1 | 0.545 | 0.833 |
| 8:robot_brain_4 | bob-robot-brain-4 | 1 | 0.738 | 1.000 |
| 1b:cable_slice_1b | bob-gilded-copper-cable | 1 | 0.834 | 1.000 |
| 4:slice4 | bob-silicon-nitride | 1 | 0.870 | 1.000 |

## Distributor outputs: belt tile in front of the consumer

236 outputs, 720 samples each (every 10 s). Empty in more than 1% of samples: 24.

| distributor | consumer | port | mean items on the tile (max 8) | samples empty |
|---|---|---|---|---|
| dist:bob-multi-layer-circuit-board | pack6@6:cp_advanced_processing_board:21 | P | 0.00 | 100.0% |
| dist:processing-unit | 7:advanced_processing_unit | in2 | 0.01 | 98.6% |
| dist:bob-advanced-processing-unit | pack13@8:robot_brain_4:7 | Q | 0.02 | 97.9% |
| dist:processing-unit | 7:advanced_processing_unit | in15 | 0.24 | 77.2% |
| dist:bob-silicon-powder | 4:slice4 | in115 | 1.70 | 57.1% |
| dist:cp-advanced-circuit-board | pack11@7:advanced_circuit:0 | P | 0.58 | 54.0% |
| dist:bob-silicon-nitride | 5:processing_electronics | in2 | 1.11 | 41.0% |
| dist:bob-multi-layer-circuit-board | pack6@6:cp_advanced_processing_board:7 | P | 1.54 | 32.9% |
| dist:bob-silicon-nitride | 5:processing_electronics | in15 | 1.76 | 26.7% |
| dist:bob-basic-circuit-board | 6:cp_electronic_board | in13 | 2.19 | 26.2% |
| dist:bob-superior-circuit-board | pack3@6:cp_processing_board:49 | P | 1.94 | 24.0% |
| dist:bob-fibreglass-board | 6:superior_board | in2 | 2.22 | 21.1% |
| dist:bob-basic-circuit-board | 6:cp_electronic_board | in0 | 2.26 | 20.6% |
| dist:bob-superior-circuit-board | pack3@6:cp_processing_board:21 | P | 3.76 | 11.9% |
| dist:bob-processing-electronics | pack7@6:cp_advanced_processing_board:0 | Q | 3.67 | 10.0% |
| dist:bob-superior-circuit-board | pack3@6:cp_processing_board:7 | P | 2.03 | 6.5% |
| dist:bob-circuit-board | pack2@6:cp_advanced_board:13 | P | 2.04 | 3.6% |
| dist:bob-circuit-board | pack2@6:cp_advanced_board:14 | P | 2.18 | 3.3% |
| dist:bob-multi-layer-circuit-board | pack6@6:cp_advanced_processing_board:35 | P | 2.21 | 3.3% |
| dist:bob-processing-electronics | pack7@6:cp_advanced_processing_board:14 | Q | 4.34 | 2.6% |
| dist:bob-processing-electronics | pack7@6:cp_advanced_processing_board:13 | Q | 4.34 | 1.8% |
| dist:bob-silicon-powder | 4:slice4 | in102 | 2.45 | 1.8% |
| dist:bob-superior-circuit-board | pack3@6:cp_processing_board:35 | P | 4.30 | 1.4% |
| dist:bob-fibreglass-board | 6:superior_board | in15 | 5.00 | 1.1% |

## Against the second run (../final2/run.md)

| | second run | this run |
|---|---|---|
| robot brain 4 /s, mean | 0.9233 | 0.9472 |
| lowest 60 s window | 0.8667 | 0.8833 |
| lowest 10-window block | 0.9117 | 0.9300 |
| idle time, all machines | 7.2% | 6.3% |
| power demand, mean MW | 492.9 | 497.7 |

## Where the shortfall sits (short.py, 120 game seconds; cause not confirmed)

Share of machine samples short of one ingredient, traced upwards from the product:
robot brain 5.8% (advanced processing unit) <- advanced processing unit 10.5% (processing unit) <- processing unit 5.9%
(advanced circuit) <- advanced circuit 5.8% (cp advanced circuit board) <- cp advanced circuit board 5.8%
(electronic components). The distributor belts into those columns were never empty at their first tile in the run, but
deliver 59.2 to 61.9 of 64 /s (rates.md). Whether the belt, the machines' inserters or something in the column limits
it is not decided by these measurements.

Lane packers (packers.md): the P-side shortage of packer 7 from the second run is gone on 6 of its 7 copies (1.02 of
design; the last copy, at column 42, moves 0.54 with both inputs equally low). 49 of 92 packer sides move less than
98% of design; their inserters mostly wait for space in the destination, the exceptions being packer 13 Q (91% working,
output equals input) and packer 11 at column 0 P (73% working, 19% waiting for items).
