# Whole-chain run, 120 windows of 60 game seconds

Gates: **NOT all passed**

- robot brain mean >= 0.995 /s: NO
- no block of 10 windows below 0.98 /s: NO
- every recipe at or above need (0.5% tolerance): NO
- no machine in no_power: yes
- power below 805 MW: yes

## Numbers

- Warm-up: 30 game min (0.98 /s not reached), after the 10 min smoke test.
- Robot brain 4: mean 0.696 /s, lowest window 0.6667, highest 0.7333, lowest 10-window block 0.6917; 5011 delivered.
- Power demand: mean 368.5 MW, min 365.3, max 374.2; lowest coal in any boiler 7.
- UPS: 1379 ticks per real second (23x real time), slowest window 1239.3; 409 s wall clock for warm-up and run; most players connected: 0.

## Recipes

| recipe | need crafts/s | mean | mean/need | windows below 99.5% | first such window |
|---|---|---|---|---|---|
| bob-integrated-electronics | 67.200 | 46.760 | 0.6958 | 120 | 1 |
| cp-processing-board | 32.000 | 22.265 | 0.6958 | 120 | 1 |
| bob-silicon-wafer | 75.400 | 52.471 | 0.6959 | 120 | 1 |
| bob-tinned-copper-cable | 274.133 | 190.783 | 0.6959 | 120 | 1 |
| bob-electronic-components | 124.000 | 86.303 | 0.6960 | 120 | 1 |
| bob-solder-alloy | 22.473 | 15.641 | 0.6960 | 120 | 1 |
| copper-cable | 667.200 | 464.380 | 0.6960 | 120 | 1 |
| advanced-circuit | 32.000 | 22.274 | 0.6961 | 120 | 1 |
| bob-basic-circuit-board | 104.000 | 72.397 | 0.6961 | 120 | 1 |
| bob-basic-electronic-components | 90.800 | 63.203 | 0.6961 | 120 | 1 |
| bob-gilded-copper-cable | 24.000 | 16.707 | 0.6961 | 120 | 1 |
| bob-phenolic-board | 32.000 | 22.276 | 0.6961 | 120 | 1 |
| bob-processing-electronics | 14.400 | 10.024 | 0.6961 | 120 | 1 |
| bob-resin-wood | 93.800 | 65.296 | 0.6961 | 120 | 1 |
| bob-robot-brain-4 | 1.000 | 0.696 | 0.6961 | 120 | 1 |
| bob-solder | 61.800 | 43.017 | 0.6961 | 120 | 1 |
| bob-synthetic-wood | 88.900 | 61.884 | 0.6961 | 120 | 1 |
| bob-wooden-board | 52.000 | 36.197 | 0.6961 | 120 | 1 |
| cp-advanced-circuit-board | 64.000 | 44.550 | 0.6961 | 120 | 1 |
| cp-electronic-circuit-board | 104.000 | 72.394 | 0.6961 | 120 | 1 |
| electronic-circuit | 104.000 | 72.400 | 0.6961 | 120 | 1 |
| processing-unit | 8.000 | 5.569 | 0.6961 | 120 | 1 |
| bob-advanced-processing-unit | 2.000 | 1.393 | 0.6962 | 120 | 1 |
| bob-circuit-board | 64.000 | 44.556 | 0.6962 | 120 | 1 |
| cp-advanced-processing-board | 18.000 | 12.532 | 0.6962 | 120 | 1 |
| plastic-bar | 108.600 | 75.704 | 0.6971 | 120 | 1 |
| bob-multi-layer-circuit-board | 18.000 | 12.550 | 0.6972 | 120 | 1 |
| carbon | 45.400 | 31.656 | 0.6973 | 120 | 1 |
| bob-superior-circuit-board | 32.000 | 22.380 | 0.6994 | 120 | 1 |
| bob-fibreglass-board | 25.000 | 17.490 | 0.6996 | 120 | 1 |
| bob-silicon-nitride | 14.400 | 10.110 | 0.7021 | 120 | 1 |
| bob-glass | 25.000 | 17.570 | 0.7028 | 120 | 1 |
| bob-silicon-powder | 14.400 | 10.657 | 0.7401 | 106 | 15 |
| bob-module-case | 1.000 | 0.777 | 0.7768 | 120 | 1 |

Idle time over all machines: 31.3%.

## Idle time per machine

| machine | not working | why |
|---|---|---|
| bob-chemical-plant-4 | 33.4% | full_output 33.4% |
| bob-electronics-machine-3 | 31.3% | full_output 22.2%, item_ingredient_shortage 9.1% |
| bob-assembling-machine-6 | 31.1% | full_output 30.9%, item_ingredient_shortage 0.3% |
| bob-electric-chemical-mixing-furnace-2 | 30.8% | full_output 29.8%, item_ingredient_shortage 1.0% |

## Idle time per recipe

| recipe | not working | why |
|---|---|---|
| bob-fibreglass-board | 47.7% | full_output 42.2%, item_ingredient_shortage 5.5% |
| bob-wooden-board | 35.8% | full_output 26.9%, item_ingredient_shortage 8.8% |
| bob-module-case | 35.3% | full_output 35.2%, item_ingredient_shortage 0.1% |
| bob-advanced-processing-unit | 34.7% | item_ingredient_shortage 34.7% |
| bob-synthetic-wood | 34.6% | full_output 34.6% |
| bob-tinned-copper-cable | 33.7% | full_output 32.3%, item_ingredient_shortage 1.5% |
| copper-cable | 33.6% | full_output 30.9%, item_ingredient_shortage 2.8% |
| bob-solder | 33.2% | full_output 32.0%, item_ingredient_shortage 1.2% |
| bob-processing-electronics | 32.6% | full_output 32.3%, item_ingredient_shortage 0.3% |
| plastic-bar | 32.4% | full_output 32.4% |
| cp-advanced-processing-board | 32.0% | full_output 28.4%, item_ingredient_shortage 3.6% |
| bob-silicon-wafer | 31.9% | full_output 31.6%, item_ingredient_shortage 0.2% |
| bob-multi-layer-circuit-board | 31.8% | full_output 31.7%, item_ingredient_shortage 0.1% |
| carbon | 31.6% | full_output 30.8%, item_ingredient_shortage 0.8% |
| bob-solder-alloy | 31.4% | full_output 29.5%, item_ingredient_shortage 1.9% |
| bob-resin-wood | 31.0% | full_output 30.5%, item_ingredient_shortage 0.4% |
| bob-electronic-components | 30.8% | full_output 30.4%, item_ingredient_shortage 0.3% |
| electronic-circuit | 30.6% | full_output 26.3%, item_ingredient_shortage 4.3% |
| bob-basic-electronic-components | 30.6% | full_output 30.3%, item_ingredient_shortage 0.3% |
| processing-unit | 30.5% | item_ingredient_shortage 30.5% |
| bob-circuit-board | 30.5% | item_ingredient_shortage 30.5% |
| cp-advanced-circuit-board | 30.5% | item_ingredient_shortage 30.5% |
| advanced-circuit | 30.4% | item_ingredient_shortage 30.4% |
| bob-robot-brain-4 | 30.4% | item_ingredient_shortage 30.4% |
| bob-basic-circuit-board | 30.4% | full_output 28.1%, item_ingredient_shortage 2.2% |
| bob-integrated-electronics | 30.3% | full_output 30.2%, item_ingredient_shortage 0.1% |
| cp-electronic-circuit-board | 30.2% | full_output 28.1%, item_ingredient_shortage 2.2% |
| cp-processing-board | 30.2% | full_output 27.2%, item_ingredient_shortage 2.9% |
| bob-superior-circuit-board | 30.1% | full_output 30.0%, item_ingredient_shortage 0.1% |
| bob-glass | 30.0% | full_output 29.4%, item_ingredient_shortage 0.6% |
| bob-gilded-copper-cable | 30.0% | full_output 29.6%, item_ingredient_shortage 0.4% |
| bob-phenolic-board | 29.8% | item_ingredient_shortage 29.8% |
| bob-silicon-nitride | 29.8% | full_output 29.6%, item_ingredient_shortage 0.1% |
| bob-silicon-powder | 27.5% | full_output 27.3%, item_ingredient_shortage 0.2% |

## Machines more than 2 points below the utilisation their recipe needs

581 of 1244. Grouped by block and recipe:

| block | recipe | machines | lowest utilisation | needed |
|---|---|---|---|---|
| 6:cp_advanced_board | cp-advanced-circuit-board | 51 | 0.000 | 1.000 |
| 5:electronic_components | bob-electronic-components | 44 | 0.000 | 0.995 |
| 3:wafer_slice | bob-silicon-wafer | 43 | 0.000 | 0.979 |
| 5:basic_components | bob-basic-electronic-components | 40 | 0.000 | 0.998 |
| 6:circuit_board | bob-circuit-board | 37 | 0.000 | 1.000 |
| 5:integrated_electronics | bob-integrated-electronics | 30 | 0.000 | 1.000 |
| 1a:cable_slice_slice | copper-cable | 29 | 0.000 | 0.959 |
| 2:solder_slice | bob-solder-alloy | 27 | 0.000 | 0.983 |
| 1a:cable_slice_slice | bob-tinned-copper-cable | 24 | 0.000 | 0.952 |
| 7:advanced_circuit | advanced-circuit | 21 | 0.000 | 1.000 |
| 6:cp_processing_board | cp-processing-board | 20 | 0.000 | 1.000 |
| 1b:cable_slice_1b | copper-cable | 17 | 0.000 | 0.959 |
| 6:basic_circuit_board | bob-basic-circuit-board | 16 | 0.000 | 1.000 |
| 2:solder_slice | bob-solder | 16 | 0.000 | 0.966 |
| 4:slice4 | plastic-bar | 15 | 0.000 | 0.970 |
| 6:superior_board | bob-superior-circuit-board | 13 | 0.000 | 1.000 |
| 6:cp_advanced_processing_board | cp-advanced-processing-board | 12 | 0.000 | 0.978 |
| 4:slice4 | bob-synthetic-wood | 12 | 0.000 | 0.977 |
| 6:cp_electronic_board | cp-electronic-circuit-board | 12 | 0.035 | 1.000 |
| 4:slice4 | bob-silicon-nitride | 11 | 0.000 | 1.000 |
| 4:slice4 | bob-resin-wood | 10 | 0.000 | 0.993 |
| 4:slice4 | carbon | 10 | 0.002 | 0.987 |
| 5:processing_electronics | bob-processing-electronics | 10 | 0.000 | 0.969 |
| 7:electronic_circuit | electronic-circuit | 9 | 0.000 | 1.000 |
| 7:processing_unit | processing-unit | 8 | 0.000 | 1.000 |
| 4:slice4 | bob-glass | 8 | 0.000 | 1.000 |
| 6:multi_layer_board | bob-multi-layer-circuit-board | 8 | 0.000 | 0.978 |
| 3:wafer_slice | bob-silicon-powder | 8 | 0.116 | 0.980 |
| 6:wooden_board | bob-wooden-board | 6 | 0.511 | 0.929 |
| 7:advanced_processing_unit | bob-advanced-processing-unit | 4 | 0.000 | 0.938 |
| 6:phenolic_board | bob-phenolic-board | 3 | 0.415 | 1.000 |
| 6:fibreglass_board | bob-fibreglass-board | 3 | 0.294 | 0.781 |
| 8:robot_brain_4 | bob-robot-brain-4 | 2 | 0.009 | 1.000 |
| 1b:cable_slice_1b | bob-gilded-copper-cable | 1 | 0.088 | 1.000 |
| 8:module_case | bob-module-case | 1 | 0.002 | 0.833 |

## Distributor outputs: belt tile in front of the consumer

236 outputs, 720 samples each (every 10 s). Empty in more than 1% of samples: 22.

| distributor | consumer | port | mean items on the tile (max 8) | samples empty |
|---|---|---|---|---|
| dist:processing-unit | pack13@8:robot_brain_4:7 | P | 0.01 | 98.9% |
| dist:processing-unit | 7:advanced_processing_unit | in15 | 0.01 | 98.6% |
| dist:bob-advanced-processing-unit | pack13@8:robot_brain_4:7 | Q | 0.03 | 96.8% |
| dist:processing-unit | 7:advanced_processing_unit | in2 | 0.04 | 96.0% |
| dist:bob-circuit-board | pack2@6:cp_advanced_board:42 | P | 0.04 | 95.6% |
| dist:bob-circuit-board | pack2@6:cp_advanced_board:0 | P | 0.23 | 77.9% |
| dist:cp-advanced-circuit-board | pack11@7:advanced_circuit:0 | P | 0.24 | 77.4% |
| dist:bob-circuit-board | pack2@6:cp_advanced_board:41 | P | 0.23 | 76.7% |
| dist:bob-circuit-board | pack2@6:cp_advanced_board:27 | P | 0.31 | 71.5% |
| dist:bob-circuit-board | pack2@6:cp_advanced_board:13 | P | 0.31 | 70.7% |
| dist:bob-circuit-board | pack2@6:cp_advanced_board:14 | P | 0.41 | 66.8% |
| dist:bob-phenolic-board | 6:circuit_board | in2 | 0.47 | 57.4% |
| dist:bob-phenolic-board | 6:circuit_board | in20 | 0.57 | 50.6% |
| dist:cp-advanced-circuit-board | pack11@7:advanced_circuit:13 | P | 0.71 | 41.4% |
| dist:cp-advanced-circuit-board | pack11@7:advanced_circuit:14 | P | 0.81 | 34.3% |
| dist:bob-circuit-board | pack2@6:cp_advanced_board:28 | P | 0.73 | 34.3% |
| dist:bob-circuit-board | pack2@6:cp_advanced_board:55 | P | 0.72 | 31.9% |
| dist:bob-phenolic-board | 6:circuit_board | in15 | 0.88 | 26.7% |
| dist:bob-resin | 6:phenolic_board | in6 | 1.07 | 21.5% |
| dist:bob-integrated-electronics | pack4@6:cp_processing_board:13 | P | 0.82 | 18.3% |
| dist:bob-phenolic-board | 6:circuit_board | in33 | 1.31 | 16.9% |
| dist:bob-superior-circuit-board | pack3@6:cp_processing_board:21 | P | 1.99 | 5.4% |

## Cause of the 0.696 /s (diagnosis added after the run)

The resin distributor `dist:bob-resin` (4 inputs, 9 outputs, a brick of 16 splitters) cannot carry 32 resin/s to its
9th output, the one feeding the 4 phenolic board machines.

- Phenolic board: 22.28 crafts/s of 32 needed (= 22.3 resin/s); machines short of items 29.8%, never blocked.
  Its wood belt is full (8 items on the consumer tile), its resin belt nearly empty (1.07, empty in 21.5% of samples).
- Resin itself is there to be made: resin machines stand on full output 30.5% of the time.
- Distributor inputs: i0 (mean 6.99 items on the tile) and i1 (4.0) are backed up, i2 (1.43) and i3 (1.65) run sparse.
- Layout: a splitter brick shifts an item at most one column per splitter row (4 rows). Output column 8 is reachable
  only from inputs in columns 4 and 6 (i2 and i3, 45.2 /s), which also feed the solder outputs beside it. The inputs
  that have spare resin (i0, i1) cannot reach it. The design check (max flow, "93.76 feasible") did not predict this.
- Every other recipe then runs at the same 69.6% (boards, circuits, robot brain), so the rest is starvation or
  back-up caused by this one link. Other limits may be hidden behind it and would only show after it is fixed.

The slice tests did not cover this: they fed each block from test sources, not through the distributors.
Nothing in the world or in the design was changed for this diagnosis (read only).

## Deviation from final.txt at import

`final.txt` stores temperature 15 on every infinity pipe. For the non-water fluids (default and maximum 25) the game
drops the pipe on import (27 of 31 pipes missing, `import_stack` returns -1). The world was built from
`final_import.txt`: the same blueprint with those 29 pipes at 25 degrees (`fix_bp.py`, `import_fix.json`).
