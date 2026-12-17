# Stage 2 whole-chain run

Gate: **FAILED**

- mean >= 0.995 /s: NO
- no 10-window block below 0.98: NO
- every recipe at or above need (0.5% tolerance): NO
- no machine in no_power: yes
- power below 2430 MW: yes

- windows run: 120, stopped early: None
- peak power 1747 MW of 2430
- warm-up: 30 min, reached 0.98: False
- mean 0.9364 /s, lowest window 0.550, lowest 10-block 0.612
- crude top-up to 300000 every 10 game s (deliberate cheat, state it in the thesis), 4500 spot resets in 900 calls
- mean crude 2709 /s
- mean power 1653 MW

| recipe | crafts/s | need | ratio | idle share |
|---|---|---|---|---|
| bob-carbon-dioxide-oil-processing | 4.5223 | 5.144598930481297 | 0.879 | 0.1906 |
| bob-gold-plate | 74.2866 | 80.0 | 0.9286 | 0.1262 |
| bob-wooden-board | 48.6222 | 52.0 | 0.935 | 0.1337 |
| bob-basic-circuit-board | 97.2583 | 104.0 | 0.9352 | 0.1321 |
| bob-silver-plate | 50.9956 | 54.476190476190474 | 0.9361 | 0.1125 |
| bob-robot-brain-4 | 0.9366 | 1.0 | 0.9366 | 0.2208 |
| bob-glass | 23.4497 | 25.0 | 0.938 | 0.1071 |
| bob-advanced-processing-unit | 1.8765 | 2.0 | 0.9383 | 0.1194 |
| bob-gilded-copper-cable | 22.5507 | 24.0 | 0.9396 | 0.3 |
| bob-multi-layer-circuit-board | 16.9145 | 18.0 | 0.9397 | 0.1182 |
| bob-processing-electronics | 13.5327 | 14.4 | 0.9398 | 0.1215 |
| bob-synthetic-wood | 83.5786 | 88.9 | 0.9401 | 0.112 |
| cp-electronic-circuit-board | 97.8126 | 104.0 | 0.9405 | 0.122 |
| cp-advanced-processing-board | 16.9478 | 18.0 | 0.9415 | 0.1211 |
| copper-plate | 773.8225 | 821.7142857142857 | 0.9417 | 0.104 |
| bob-fibreglass-board | 23.5733 | 25.0 | 0.9429 | 0.2816 |
| bob-solder-alloy | 21.1929 | 22.473 | 0.943 | 0.1168 |
| bob-resin-wood | 88.485 | 93.8 | 0.9433 | 0.126 |
| bob-solder | 58.2966 | 61.8 | 0.9433 | 0.1428 |
| plastic-bar | 102.4663 | 108.6 | 0.9435 | 0.1392 |
| bob-tin-plate | 509.9303 | 540.3523809523809 | 0.9437 | 0.1014 |
| bob-superior-circuit-board | 30.2221 | 32.0 | 0.9444 | 0.0999 |
| bob-basic-electronic-components | 85.7571 | 90.8 | 0.9445 | 0.1056 |
| bob-alumina | 60.4936 | 64.0 | 0.9452 | 0.11 |
| copper-cable | 630.7553 | 667.2 | 0.9454 | 0.1043 |
| bob-aluminium-plate | 30.2739 | 32.0 | 0.9461 | 0.1073 |
| electronic-circuit | 98.4384 | 104.0 | 0.9465 | 0.1218 |
| cp-processing-board | 30.3064 | 32.0 | 0.9471 | 0.0965 |
| bob-ferric-chloride-solution | 12.5025 | 13.2 | 0.9472 | 0.1038 |
| bob-tinned-copper-cable | 260.0195 | 274.133 | 0.9485 | 0.0938 |
| bob-integrated-electronics | 63.7693 | 67.2 | 0.9489 | 0.104 |
| bob-electronic-components | 117.8555 | 124.0 | 0.9504 | 0.0952 |
| bob-silicon-wafer | 71.7508 | 75.4 | 0.9516 | 0.1001 |
| processing-unit | 7.6235 | 8.0 | 0.9529 | 0.0922 |
| bob-circuit-board | 61.0157 | 64.0 | 0.9534 | 0.0919 |
| carbon | 87.5699 | 91.85 | 0.9534 | 0.1047 |
| bob-phenolic-board | 30.5121 | 32.0 | 0.9535 | 0.3685 |
| advanced-circuit | 30.533 | 32.0 | 0.9542 | 0.1014 |
| cp-advanced-circuit-board | 61.1435 | 64.0 | 0.9554 | 0.0899 |
| iron-plate | 122.2716 | 127.972 | 0.9555 | 0.0943 |
| light-oil-cracking | 39.8853 | 41.678909090909094 | 0.957 | 0.105 |
| bob-sulfur-3 | 20.3214 | 21.07991871657754 | 0.964 | 0.179 |
| bob-petroleum-gas-sweetening | 67.7436 | 70.26639572192514 | 0.9641 | 0.1013 |
| advanced-oil-processing | 22.573 | 23.212962566844915 | 0.9724 | 0.0775 |
| bob-salt | 118.9356 | 121.86000000000001 | 0.976 | 0.0707 |
| bob-brine | 119.2314 | 121.86000000000001 | 0.9784 | 0.1048 |
| bob-brine-electrolysis | 119.2471 | 121.86000000000001 | 0.9786 | 0.0703 |
| bob-silicon-plate | 43.9532 | 44.9 | 0.9789 | 0.0909 |
| bob-silicon-nitride | 14.1543 | 14.4 | 0.9829 | 0.0909 |
| bob-hydrogen-chloride | 135.5106 | 137.64000000000001 | 0.9845 | 0.0697 |
| bob-limestone | 119.9392 | 121.80000000000001 | 0.9847 | 0.0732 |
| bob-module-case | 0.9856 | 1.0 | 0.9856 | 0.1648 |
| bob-calcium-chloride | 120.1821 | 121.80000000000001 | 0.9867 | 0.0624 |
| sulfuric-acid | 21.6905 | 21.972 | 0.9872 | 0.1194 |
| bob-titanium-plate | 15.8172 | 16.0 | 0.9886 | 0.0957 |
| bob-liquid-air | 2.2961 | 2.3125 | 0.9929 | 0.6722 |
| bob-nitrogen | 9.1844 | 9.25 | 0.9929 | 0.1074 |
| void-bob-carbon-dioxide | 110.873 | 111.51080213903741 | 0.9943 | 0.119 |
| bob-pure-water | 16.3812 | 16.39198374331551 | 0.9993 | 0.0531 |
| void-bob-hydrogen | 95.1647 | 94.06983743315509 | 1.0116 | 0.0874 |
| void-steam | 118.3833 | 115.72000000000004 | 1.023 | 0.0674 |
| bob-sodium-hydroxide-sink | 59.224 | 57.860000000000014 | 1.0236 | 0.0403 |
| bob-silicon-powder | 14.7544 | 14.4 | 1.0246 | 0.0428 |
| bob-water-electrolysis | 45.5 | 42.65983743315508 | 1.0666 | 0.0 |
| steel-plate | 1.25 | 1.0 | 1.25 | 0.0 |
| bob-nitric-acid | 0.6898 | 0.5 | 1.3796 | 0.6653 |
| ammonia | 0.6899 | 0.5 | 1.3797 | 0.9139 |
| bob-nitric-oxide | 0.6899 | 0.5 | 1.3797 | 0.8958 |
| bob-nitrogen-dioxide | 0.6898 | 0.5 | 1.3797 | 0.6097 |
| bob-hydrogen-peroxide | 1.8 | 1.25 | 1.44 | 0.4736 |
| sulfur | 3.5 | 2.2302032085561523 | 1.5694 | 0.0 |
| void-bob-chlorine | 1.2897 | None | None | 0.9181 |
| void-bob-hydrogen-sulfide | 0.0 | None | None | 1.0 |
| void-bob-oxygen | 1.3607 | None | None | 0.9176 |

| ore | drills | items/s per drill | working | output full |
|---|---|---|---|---|
| copper-ore | 30 | 25.8 | 0.504 | 0.496 |
| bob-quartz | 6 | 18.56 | 0.183 | 0.817 |
| bob-rutile-ore | 2 | 15.8 | 0.852 | 0.148 |
| bob-bauxite-ore | 4 | 15.13 | 0.474 | 0.526 |
| bob-tin-ore | 20 | 25.5 | 0.395 | 0.605 |
| iron-ore | 6 | 22.47 | 0.483 | 0.517 |
| bob-silver-ore | 2 | 25.5 | 0.359 | 0.641 |
| bob-gold-ore | 4 | 18.57 | 0.251 | 0.749 |
| stone | 6 | 19.99 | 0.411 | 0.589 |
| coal | 20 | 25.04 | 0.492 | 0.508 |

| machine type | idle share |
|---|---|
| bob-electric-chemical-mixing-furnace-2 | 0.1037 |
| bob-chemical-plant-4 | 0.1027 |
| bob-oil-refinery-4 | 0.0986 |
| bob-electrolyser-5 | 0.074 |
| bob-void-pump | 0.1897 |
| bob-assembling-machine-6 | 0.097 |
| bob-electronics-machine-3 | 0.1083 |
| bob-air-pump-4 | 0.6722 |
| bob-distillery-5 | 0.0531 |
