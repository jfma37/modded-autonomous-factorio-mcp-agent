# Whole-chain run, 120 windows of 60 game seconds

Gates: **NOT all passed**

- robot brain mean >= 0.995 /s: NO
- no block of 10 windows below 0.98 /s: NO
- every recipe at or above need (0.5% tolerance): NO
- no machine in no_power: yes
- power below 805 MW: yes

## Numbers

- Warm-up: 8 game min (0.98 /s reached), after the 10 min smoke test.
- Robot brain 4: mean 0.9471 /s, lowest window 0.8667, highest 1.0333, lowest 10-window block 0.905; 6819 delivered.
- Power demand: mean 500.6 MW, min 491.2, max 517.6; lowest coal in any boiler 7.
- UPS: 1335 ticks per real second (22x real time), slowest window 1176.3; 358 s wall clock for warm-up and run; most players connected: 0.

## Recipes

| recipe | need crafts/s | mean | mean/need | windows below 99.5% | first such window |
|---|---|---|---|---|---|
| cp-processing-board | 32.000 | 29.990 | 0.9372 | 120 | 1 |
| bob-integrated-electronics | 67.200 | 63.183 | 0.9402 | 120 | 1 |
| bob-superior-circuit-board | 32.000 | 30.102 | 0.9407 | 116 | 5 |
| bob-silicon-wafer | 75.400 | 71.222 | 0.9446 | 120 | 1 |
| cp-advanced-processing-board | 18.000 | 17.034 | 0.9464 | 115 | 1 |
| bob-gilded-copper-cable | 24.000 | 22.715 | 0.9465 | 116 | 1 |
| bob-processing-electronics | 14.400 | 13.630 | 0.9465 | 117 | 1 |
| bob-tinned-copper-cable | 274.133 | 259.475 | 0.9465 | 120 | 1 |
| bob-advanced-processing-unit | 2.000 | 1.894 | 0.9468 | 114 | 1 |
| processing-unit | 8.000 | 7.576 | 0.9470 | 117 | 1 |
| bob-robot-brain-4 | 1.000 | 0.947 | 0.9471 | 109 | 1 |
| copper-cable | 667.200 | 632.421 | 0.9479 | 120 | 1 |
| bob-electronic-components | 124.000 | 117.647 | 0.9488 | 120 | 1 |
| bob-solder | 61.800 | 58.659 | 0.9492 | 120 | 1 |
| bob-solder-alloy | 22.473 | 21.331 | 0.9492 | 120 | 1 |
| plastic-bar | 108.600 | 103.098 | 0.9493 | 120 | 1 |
| bob-basic-circuit-board | 104.000 | 98.803 | 0.9500 | 114 | 1 |
| cp-electronic-circuit-board | 104.000 | 98.816 | 0.9501 | 114 | 1 |
| electronic-circuit | 104.000 | 98.814 | 0.9501 | 114 | 1 |
| bob-wooden-board | 52.000 | 49.413 | 0.9503 | 113 | 1 |
| bob-basic-electronic-components | 90.800 | 86.406 | 0.9516 | 120 | 1 |
| advanced-circuit | 32.000 | 30.469 | 0.9521 | 109 | 1 |
| bob-fibreglass-board | 25.000 | 23.988 | 0.9595 | 108 | 13 |
| carbon | 45.400 | 43.593 | 0.9602 | 98 | 23 |
| cp-advanced-circuit-board | 64.000 | 61.603 | 0.9625 | 98 | 1 |
| bob-glass | 25.000 | 24.117 | 0.9647 | 105 | 16 |
| bob-resin-wood | 93.800 | 90.576 | 0.9656 | 98 | 23 |
| bob-multi-layer-circuit-board | 18.000 | 17.385 | 0.9658 | 102 | 19 |
| bob-synthetic-wood | 88.900 | 85.927 | 0.9666 | 97 | 24 |
| bob-circuit-board | 64.000 | 62.191 | 0.9717 | 89 | 1 |
| bob-phenolic-board | 32.000 | 31.544 | 0.9858 | 87 | 34 |
| bob-silicon-nitride | 14.400 | 14.339 | 0.9957 | 63 | 58 |
| bob-silicon-powder | 14.400 | 15.050 | 1.0452 | 30 | 85 |
| bob-module-case | 1.000 | 1.200 | 1.2000 | 0 | - |

Idle time over all machines: 12.4%.

## Idle time per machine

| machine | not working | why |
|---|---|---|
| bob-electronics-machine-3 | 12.8% | full_output 9.7%, item_ingredient_shortage 3.1% |
| bob-chemical-plant-4 | 11.8% | full_output 11.8% |
| bob-assembling-machine-6 | 11.2% | full_output 11.0%, item_ingredient_shortage 0.2% |
| bob-electric-chemical-mixing-furnace-2 | 10.6% | full_output 9.9%, item_ingredient_shortage 0.7% |

## Idle time per recipe

| recipe | not working | why |
|---|---|---|
| bob-phenolic-board | 33.8% | full_output 27.6%, item_ingredient_shortage 6.1% |
| bob-gilded-copper-cable | 28.5% | full_output 27.2%, item_ingredient_shortage 1.3% |
| bob-fibreglass-board | 26.2% | full_output 17.2%, item_ingredient_shortage 9.0% |
| bob-robot-brain-4 | 21.0% | item_ingredient_shortage 21.0% |
| cp-processing-board | 15.0% | item_ingredient_shortage 14.6%, full_output 0.3% |
| bob-superior-circuit-board | 14.5% | full_output 14.4%, item_ingredient_shortage 0.1% |
| bob-tinned-copper-cable | 14.3% | full_output 13.7%, item_ingredient_shortage 0.6% |
| bob-solder | 14.1% | full_output 11.5%, item_ingredient_shortage 2.6% |
| processing-unit | 13.8% | item_ingredient_shortage 13.8% |
| plastic-bar | 13.2% | full_output 13.2% |
| bob-integrated-electronics | 13.1% | full_output 10.1%, item_ingredient_shortage 2.9% |
| bob-silicon-wafer | 13.0% | full_output 12.8%, item_ingredient_shortage 0.3% |
| copper-cable | 13.0% | full_output 11.3%, item_ingredient_shortage 1.7% |
| carbon | 12.8% | full_output 12.1%, item_ingredient_shortage 0.7% |
| bob-electronic-components | 12.8% | full_output 8.5%, item_ingredient_shortage 4.3% |
| bob-basic-electronic-components | 12.7% | full_output 12.2%, item_ingredient_shortage 0.5% |
| bob-wooden-board | 12.7% | full_output 6.5%, item_ingredient_shortage 6.2% |
| bob-glass | 12.3% | full_output 11.9%, item_ingredient_shortage 0.4% |
| advanced-circuit | 12.3% | full_output 10.5%, item_ingredient_shortage 1.8% |
| cp-electronic-circuit-board | 12.1% | full_output 6.9%, item_ingredient_shortage 5.2% |
| bob-processing-electronics | 11.7% | full_output 11.5%, item_ingredient_shortage 0.2% |
| bob-basic-circuit-board | 11.6% | full_output 11.0%, item_ingredient_shortage 0.7% |
| cp-advanced-circuit-board | 11.6% | full_output 8.6%, item_ingredient_shortage 2.9% |
| electronic-circuit | 11.5% | full_output 7.8%, item_ingredient_shortage 3.7% |
| bob-advanced-processing-unit | 11.4% | item_ingredient_shortage 11.4% |
| cp-advanced-processing-board | 11.2% | full_output 9.4%, item_ingredient_shortage 1.8% |
| bob-solder-alloy | 11.1% | full_output 10.1%, item_ingredient_shortage 1.0% |
| bob-resin-wood | 10.8% | full_output 10.6%, item_ingredient_shortage 0.2% |
| bob-circuit-board | 10.7% | full_output 9.5%, item_ingredient_shortage 1.1% |
| bob-synthetic-wood | 10.0% | full_output 10.0% |
| bob-multi-layer-circuit-board | 9.4% | full_output 9.2%, item_ingredient_shortage 0.2% |
| bob-silicon-nitride | 6.5% | full_output 5.9%, item_ingredient_shortage 0.6% |
| bob-silicon-powder | 2.3% | full_output 2.3% |
| bob-module-case | 0.0% |  |

## Machines more than 2 points below the utilisation their recipe needs

313 of 1337. Grouped by block and recipe:

| block | recipe | machines | lowest utilisation | needed |
|---|---|---|---|---|
| ? | bob-silicon-wafer | 28 | 0.000 | 0.921 |
| ? | cp-advanced-circuit-board | 23 | 0.033 | 0.920 |
| ? | copper-cable | 22 | 0.022 | 0.916 |
| ? | bob-basic-electronic-components | 22 | 0.036 | 0.917 |
| ? | bob-electronic-components | 21 | 0.000 | 0.919 |
| ? | cp-electronic-circuit-board | 18 | 0.707 | 0.929 |
| ? | bob-integrated-electronics | 16 | 0.000 | 0.923 |
| ? | bob-circuit-board | 15 | 0.057 | 0.920 |
| ? | cp-processing-board | 13 | 0.029 | 0.909 |
| ? | advanced-circuit | 12 | 0.051 | 0.923 |
| ? | bob-tinned-copper-cable | 11 | 0.029 | 0.902 |
| ? | bob-solder-alloy | 11 | 0.274 | 0.936 |
| ? | bob-solder | 11 | 0.320 | 0.909 |
| ? | bob-superior-circuit-board | 8 | 0.017 | 0.909 |
| ? | carbon | 7 | 0.002 | 0.908 |
| ? | plastic-bar | 7 | 0.042 | 0.913 |
| ? | bob-synthetic-wood | 7 | 0.075 | 0.941 |
| ? | bob-basic-circuit-board | 6 | 0.066 | 0.929 |
| ? | bob-glass | 6 | 0.121 | 0.909 |
| ? | bob-silicon-nitride | 6 | 0.393 | 0.931 |
| ? | bob-resin-wood | 5 | 0.036 | 0.924 |
| ? | electronic-circuit | 5 | 0.637 | 0.929 |
| ? | bob-processing-electronics | 4 | 0.055 | 0.933 |
| ? | processing-unit | 4 | 0.032 | 0.909 |
| ? | cp-advanced-processing-board | 4 | 0.342 | 0.937 |
| ? | bob-multi-layer-circuit-board | 4 | 0.376 | 0.937 |
| ? | bob-wooden-board | 4 | 0.783 | 0.929 |
| ? | bob-phenolic-board | 3 | 0.143 | 0.667 |
| ? | bob-robot-brain-4 | 2 | 0.057 | 0.833 |
| ? | bob-advanced-processing-unit | 2 | 0.551 | 0.938 |
| ? | bob-gilded-copper-cable | 2 | 0.420 | 0.750 |
| ? | bob-silicon-powder | 2 | 0.691 | 0.935 |
| ? | bob-fibreglass-board | 2 | 0.712 | 0.781 |

## Distributor outputs: belt tile in front of the consumer

0 outputs, 720 samples each (every 10 s). Empty in more than 1% of samples: 0.

| distributor | consumer | port | mean items on the tile (max 8) | samples empty |
|---|---|---|---|---|
