# Stage 2 whole-chain run

Gate: **FAILED**

- all 120 measurement windows completed: NO
- mean >= 0.995 /s: NO
- no 10-window block below 0.98: NO
- every recipe at or above need (0.5% tolerance): NO
- no machine in no_power: yes
- power below 2430 MW: yes

- measured windows: 60 of 120, stopped early: None
- peak power 1747 MW of 2430
- warm-up: 5 min, reached 0.98: True
- mean 0.9756 /s, lowest window 0.883, lowest 10-block 0.923
- crude top-up to 300000 every 10 game s (deliberate cheat, state it in the thesis), 1950 spot resets in 390 calls
- mean crude 2878 /s
- mean power 1740 MW

| recipe | crafts/s | need | ratio | idle share |
|---|---|---|---|---|
| void-steam | 105.474 | 115.72000000000004 | 0.9115 | 0.1876 |
| bob-sodium-hydroxide-sink | 52.7466 | 57.860000000000014 | 0.9116 | 0.1222 |
| bob-sulfur-3 | 19.8331 | 21.07991871657754 | 0.9409 | 0.1413 |
| cp-advanced-processing-board | 17.3871 | 18.0 | 0.9659 | 0.0965 |
| sulfuric-acid | 21.2369 | 21.972 | 0.9665 | 0.1456 |
| bob-robot-brain-4 | 0.9757 | 1.0 | 0.9757 | 0.1866 |
| bob-advanced-processing-unit | 1.9533 | 2.0 | 0.9766 | 0.0878 |
| bob-gold-plate | 78.2299 | 80.0 | 0.9779 | 0.0792 |
| bob-basic-circuit-board | 101.9059 | 104.0 | 0.9799 | 0.0886 |
| bob-wooden-board | 50.9557 | 52.0 | 0.9799 | 0.0921 |
| bob-gilded-copper-cable | 23.5875 | 24.0 | 0.9828 | 0.2632 |
| bob-processing-electronics | 14.153 | 14.4 | 0.9828 | 0.0819 |
| cp-electronic-circuit-board | 102.3678 | 104.0 | 0.9843 | 0.0803 |
| bob-solder-alloy | 22.1704 | 22.473 | 0.9865 | 0.0751 |
| bob-solder | 60.9746 | 61.8 | 0.9866 | 0.1001 |
| bob-basic-electronic-components | 89.744 | 90.8 | 0.9884 | 0.0621 |
| electronic-circuit | 102.9353 | 104.0 | 0.9898 | 0.0847 |
| iron-plate | 126.6952 | 127.972 | 0.99 | 0.0617 |
| copper-cable | 661.5879 | 667.2 | 0.9916 | 0.0613 |
| copper-plate | 815.6638 | 821.7142857142857 | 0.9926 | 0.0557 |
| bob-tin-plate | 536.3579 | 540.3523809523809 | 0.9926 | 0.0547 |
| bob-multi-layer-circuit-board | 17.8979 | 18.0 | 0.9943 | 0.0682 |
| cp-advanced-circuit-board | 63.6415 | 64.0 | 0.9944 | 0.0542 |
| bob-tinned-copper-cable | 273.0013 | 274.133 | 0.9959 | 0.0521 |
| bob-silicon-wafer | 75.0949 | 75.4 | 0.996 | 0.0591 |
| plastic-bar | 108.2371 | 108.6 | 0.9967 | 0.09 |
| bob-integrated-electronics | 66.998 | 67.2 | 0.997 | 0.0605 |
| advanced-circuit | 31.9345 | 32.0 | 0.998 | 0.0627 |
| bob-electronic-components | 123.8384 | 124.0 | 0.9987 | 0.0497 |
| bob-circuit-board | 63.9704 | 64.0 | 0.9995 | 0.0492 |
| bob-synthetic-wood | 89.0014 | 88.9 | 1.0011 | 0.0503 |
| bob-resin-wood | 94.1393 | 93.8 | 1.0036 | 0.0709 |
| bob-aluminium-plate | 32.1796 | 32.0 | 1.0056 | 0.0517 |
| carbon | 92.4272 | 91.85 | 1.0063 | 0.0557 |
| processing-unit | 8.0562 | 8.0 | 1.007 | 0.0405 |
| bob-alumina | 64.4634 | 64.0 | 1.0072 | 0.052 |
| advanced-oil-processing | 23.4325 | 23.212962566844915 | 1.0095 | 0.0428 |
| bob-petroleum-gas-sweetening | 71.1464 | 70.26639572192514 | 1.0125 | 0.0553 |
| light-oil-cracking | 42.2798 | 41.678909090909094 | 1.0144 | 0.0488 |
| bob-glass | 25.3668 | 25.0 | 1.0147 | 0.0336 |
| cp-processing-board | 32.5641 | 32.0 | 1.0176 | 0.0291 |
| bob-phenolic-board | 32.6207 | 32.0 | 1.0194 | 0.3213 |
| bob-fibreglass-board | 25.5541 | 25.0 | 1.0222 | 0.2125 |
| void-bob-hydrogen | 96.2871 | 94.06983743315509 | 1.0236 | 0.105 |
| bob-silicon-plate | 46.0476 | 44.9 | 1.0256 | 0.0479 |
| bob-silver-plate | 56.0347 | 54.476190476190474 | 1.0286 | 0.0253 |
| bob-silicon-nitride | 14.9238 | 14.4 | 1.0364 | 0.0397 |
| bob-superior-circuit-board | 33.207 | 32.0 | 1.0377 | 0.0117 |
| bob-carbon-dioxide-oil-processing | 5.3491 | 5.144598930481297 | 1.0398 | 0.0514 |
| bob-calcium-chloride | 126.7597 | 121.80000000000001 | 1.0407 | 0.017 |
| void-bob-carbon-dioxide | 116.0658 | 111.51080213903741 | 1.0408 | 0.0797 |
| bob-limestone | 126.769 | 121.80000000000001 | 1.0408 | 0.0203 |
| bob-hydrogen-chloride | 144.1771 | 137.64000000000001 | 1.0475 | 0.0187 |
| bob-pure-water | 17.181 | 16.39198374331551 | 1.0481 | 0.0122 |
| bob-brine-electrolysis | 127.9893 | 121.86000000000001 | 1.0503 | 0.0006 |
| bob-brine | 127.9997 | 121.86000000000001 | 1.0504 | 0.0481 |
| bob-salt | 128.0 | 121.86000000000001 | 1.0504 | 0.0 |
| bob-titanium-plate | 16.9476 | 16.0 | 1.0592 | 0.0323 |
| bob-ferric-chloride-solution | 14.0633 | 13.2 | 1.0654 | 0.2256 |
| bob-water-electrolysis | 45.5 | 42.65983743315508 | 1.0666 | 0.0 |
| bob-silicon-powder | 15.4 | 14.4 | 1.0694 | 0.0 |
| bob-nitrogen | 10.0274 | 9.25 | 1.084 | 0.0454 |
| bob-liquid-air | 2.5069 | 2.3125 | 1.0841 | 0.5833 |
| bob-module-case | 1.2 | 1.0 | 1.2 | 0.0 |
| steel-plate | 1.25 | 1.0 | 1.25 | 0.0 |
| sulfur | 3.5 | 2.2302032085561523 | 1.5694 | 0.0 |
| ammonia | 1.4 | 0.5 | 2.8 | 1.0 |
| bob-nitric-oxide | 1.4 | 0.5 | 2.8 | 1.0 |
| bob-nitrogen-dioxide | 1.4 | 0.5 | 2.8 | 0.0 |
| bob-hydrogen-peroxide | 3.5 | 1.25 | 2.8 | 0.0 |
| bob-nitric-acid | 1.4 | 0.5 | 2.8 | 0.0 |
| item-bob-sodium-hydroxide-incineration | 10.8812 | None | None | 0.854 |
| void-bob-chlorine | 3.2196 | None | None | 0.7954 |
| void-bob-hydrogen-sulfide | 2.7353 | None | None | 0.8194 |
| void-bob-oxygen | 0.0 | None | None | 1.0 |

| ore | drills | items/s per drill | working | output full |
|---|---|---|---|---|
| copper-ore | 30 | 27.19 | 0.54 | 0.46 |
| bob-quartz | 6 | 19.58 | 0.22 | 0.78 |
| bob-rutile-ore | 2 | 16.95 | 0.936 | 0.064 |
| bob-bauxite-ore | 4 | 16.12 | 0.477 | 0.523 |
| bob-tin-ore | 20 | 26.82 | 0.428 | 0.572 |
| iron-ore | 6 | 23.46 | 0.456 | 0.544 |
| bob-silver-ore | 2 | 28.02 | 0.25 | 0.75 |
| bob-gold-ore | 4 | 19.56 | 0.263 | 0.738 |
| stone | 6 | 21.13 | 0.475 | 0.525 |
| coal | 22 | 23.97 | 0.46 | 0.54 |

| machine type | idle share |
|---|---|
| bob-electric-chemical-mixing-furnace-2 | 0.0552 |
| bob-chemical-plant-4 | 0.0566 |
| bob-oil-refinery-4 | 0.0444 |
| bob-electrolyser-5 | 0.0248 |
| electric-incinerator | 0.854 |
| bob-void-pump | 0.2121 |
| bob-assembling-machine-6 | 0.0533 |
| bob-electronics-machine-3 | 0.0628 |
| bob-air-pump-4 | 0.5833 |
| bob-distillery-5 | 0.0122 |
