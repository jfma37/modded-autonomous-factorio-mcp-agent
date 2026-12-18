# Stage 2 whole-chain run

Gate: **FAILED**

- mean >= 0.995 /s: NO
- no 10-window block below 0.98: NO
- every recipe at or above need (0.5% tolerance): NO
- no machine in no_power: yes
- power below 2430 MW: yes

- windows run: 120, stopped early: None
- peak power 1747 MW of 2430
- warm-up: 5 min, reached 0.98: True
- mean 0.9900 /s, lowest window 0.900, lowest 10-block 0.930
- crude top-up to 300000 every 10 game s (deliberate cheat, state it in the thesis), 3750 spot resets in 750 calls
- mean crude 2870 /s
- mean power 1736 MW

| recipe | crafts/s | need | ratio | idle share |
|---|---|---|---|---|
| bob-sulfur-3 | 20.6074 | 21.07991871657754 | 0.9776 | 0.101 |
| bob-carbon-dioxide-oil-processing | 5.0383 | 5.144598930481297 | 0.9793 | 0.0972 |
| cp-advanced-processing-board | 17.7176 | 18.0 | 0.9843 | 0.0786 |
| void-steam | 114.0208 | 115.72000000000004 | 0.9853 | 0.1151 |
| bob-gilded-copper-cable | 23.683 | 24.0 | 0.9868 | 0.2538 |
| bob-processing-electronics | 14.2107 | 14.4 | 0.9869 | 0.078 |
| bob-sodium-hydroxide-sink | 57.111 | 57.860000000000014 | 0.9871 | 0.1104 |
| bob-basic-circuit-board | 102.7549 | 104.0 | 0.988 | 0.0818 |
| bob-wooden-board | 51.3786 | 52.0 | 0.988 | 0.0819 |
| bob-gold-plate | 79.1037 | 80.0 | 0.9888 | 0.069 |
| bob-robot-brain-4 | 0.9897 | 1.0 | 0.9897 | 0.1799 |
| bob-advanced-processing-unit | 1.9802 | 2.0 | 0.9901 | 0.0729 |
| cp-electronic-circuit-board | 103.0226 | 104.0 | 0.9906 | 0.0788 |
| bob-solder-alloy | 22.2971 | 22.473 | 0.9922 | 0.0695 |
| bob-solder | 61.3168 | 61.8 | 0.9922 | 0.1036 |
| bob-basic-electronic-components | 90.1157 | 90.8 | 0.9925 | 0.0611 |
| cp-advanced-circuit-board | 63.5539 | 64.0 | 0.993 | 0.055 |
| electronic-circuit | 103.3109 | 104.0 | 0.9934 | 0.0814 |
| copper-cable | 663.4466 | 667.2 | 0.9944 | 0.0589 |
| copper-plate | 817.4955 | 821.7142857142857 | 0.9949 | 0.0532 |
| bob-tin-plate | 537.6421 | 540.3523809523809 | 0.995 | 0.0524 |
| bob-circuit-board | 63.6844 | 64.0 | 0.9951 | 0.0523 |
| advanced-circuit | 31.854 | 32.0 | 0.9954 | 0.0639 |
| bob-silicon-wafer | 75.1968 | 75.4 | 0.9973 | 0.0555 |
| bob-tinned-copper-cable | 273.393 | 274.133 | 0.9973 | 0.0532 |
| bob-synthetic-wood | 88.6711 | 88.9 | 0.9974 | 0.053 |
| bob-electronic-components | 123.7128 | 124.0 | 0.9977 | 0.0508 |
| iron-plate | 127.7475 | 127.972 | 0.9982 | 0.0534 |
| plastic-bar | 108.4201 | 108.6 | 0.9983 | 0.0882 |
| bob-resin-wood | 93.6707 | 93.8 | 0.9986 | 0.0774 |
| bob-multi-layer-circuit-board | 17.9748 | 18.0 | 0.9986 | 0.0634 |
| bob-aluminium-plate | 31.9795 | 32.0 | 0.9994 | 0.0568 |
| processing-unit | 8.0004 | 8.0 | 1.0 | 0.048 |
| bob-integrated-electronics | 67.204 | 67.2 | 1.0001 | 0.055 |
| bob-alumina | 64.0116 | 64.0 | 1.0002 | 0.059 |
| sulfuric-acid | 21.9794 | 21.972 | 1.0003 | 0.1071 |
| carbon | 92.008 | 91.85 | 1.0017 | 0.0631 |
| bob-phenolic-board | 32.1312 | 32.0 | 1.0041 | 0.3296 |
| cp-processing-board | 32.2647 | 32.0 | 1.0083 | 0.0374 |
| bob-glass | 25.2353 | 25.0 | 1.0094 | 0.0386 |
| light-oil-cracking | 42.2079 | 41.678909090909094 | 1.0127 | 0.0527 |
| bob-fibreglass-board | 25.3188 | 25.0 | 1.0128 | 0.2285 |
| bob-silver-plate | 55.2997 | 54.476190476190474 | 1.0151 | 0.0382 |
| bob-petroleum-gas-sweetening | 71.3711 | 70.26639572192514 | 1.0157 | 0.0581 |
| bob-silicon-plate | 45.7334 | 44.9 | 1.0186 | 0.058 |
| advanced-oil-processing | 23.6603 | 23.212962566844915 | 1.0193 | 0.0316 |
| bob-superior-circuit-board | 32.6672 | 32.0 | 1.0209 | 0.0279 |
| bob-calcium-chloride | 124.7314 | 121.80000000000001 | 1.0241 | 0.0366 |
| bob-limestone | 124.7382 | 121.80000000000001 | 1.0241 | 0.0367 |
| bob-titanium-plate | 16.433 | 16.0 | 1.0271 | 0.0604 |
| bob-hydrogen-chloride | 141.3806 | 137.64000000000001 | 1.0272 | 0.0265 |
| void-bob-carbon-dioxide | 114.6628 | 111.51080213903741 | 1.0283 | 0.0969 |
| bob-silicon-nitride | 14.8337 | 14.4 | 1.0301 | 0.037 |
| bob-ferric-chloride-solution | 13.64 | 13.2 | 1.0333 | 0.2528 |
| void-bob-hydrogen | 97.9138 | 94.06983743315509 | 1.0409 | 0.0581 |
| bob-brine-electrolysis | 127.9927 | 121.86000000000001 | 1.0503 | 0.001 |
| bob-brine | 127.9982 | 121.86000000000001 | 1.0504 | 0.0435 |
| bob-salt | 128.0 | 121.86000000000001 | 1.0504 | 0.0 |
| bob-pure-water | 17.2294 | 16.39198374331551 | 1.0511 | 0.0101 |
| bob-liquid-air | 2.4435 | 2.3125 | 1.0566 | 0.6056 |
| bob-nitrogen | 9.7742 | 9.25 | 1.0567 | 0.0569 |
| bob-water-electrolysis | 45.5 | 42.65983743315508 | 1.0666 | 0.0 |
| bob-silicon-powder | 15.3926 | 14.4 | 1.0689 | 0.0005 |
| bob-module-case | 1.2 | 1.0 | 1.2 | 0.0 |
| steel-plate | 1.25 | 1.0 | 1.25 | 0.0 |
| sulfur | 3.4592 | 2.2302032085561523 | 1.5511 | 0.0153 |
| bob-nitrogen-dioxide | 0.9924 | 0.5 | 1.9848 | 0.3889 |
| bob-nitric-acid | 0.9924 | 0.5 | 1.9848 | 0.4056 |
| ammonia | 0.9925 | 0.5 | 1.985 | 0.9639 |
| bob-nitric-oxide | 0.9925 | 0.5 | 1.985 | 0.9819 |
| bob-hydrogen-peroxide | 2.5445 | 1.25 | 2.0356 | 0.2861 |
| item-bob-sodium-hydroxide-incineration | 6.9359 | None | None | 0.9032 |
| void-bob-chlorine | 4.4418 | None | None | 0.6731 |
| void-bob-hydrogen-sulfide | 1.6074 | None | None | 0.8569 |
| void-bob-oxygen | 0.1489 | None | None | 0.9986 |

| ore | drills | items/s per drill | working | output full |
|---|---|---|---|---|
| copper-ore | 30 | 27.25 | 0.549 | 0.451 |
| bob-quartz | 6 | 19.45 | 0.221 | 0.779 |
| bob-rutile-ore | 2 | 16.43 | 0.898 | 0.102 |
| bob-bauxite-ore | 4 | 16.0 | 0.47 | 0.53 |
| bob-tin-ore | 20 | 26.88 | 0.4 | 0.6 |
| iron-ore | 6 | 23.57 | 0.468 | 0.532 |
| bob-silver-ore | 2 | 27.65 | 0.322 | 0.678 |
| bob-gold-ore | 4 | 19.78 | 0.292 | 0.708 |
| stone | 6 | 20.79 | 0.447 | 0.553 |
| coal | 20 | 26.3 | 0.524 | 0.476 |

| machine type | idle share |
|---|---|
| bob-electric-chemical-mixing-furnace-2 | 0.053 |
| bob-chemical-plant-4 | 0.0667 |
| bob-oil-refinery-4 | 0.0438 |
| bob-electrolyser-5 | 0.031 |
| electric-incinerator | 0.9032 |
| bob-void-pump | 0.1789 |
| bob-assembling-machine-6 | 0.052 |
| bob-electronics-machine-3 | 0.0628 |
| bob-air-pump-4 | 0.6056 |
| bob-distillery-5 | 0.0101 |
