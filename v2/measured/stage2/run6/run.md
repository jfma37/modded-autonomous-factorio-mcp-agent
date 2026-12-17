# Stage 2 whole-chain run

Gate: **FAILED**

- mean >= 0.995 /s: NO
- no 10-window block below 0.98: NO
- every recipe at or above need (0.5% tolerance): NO
- no machine in no_power: yes
- power below 2430 MW: yes

- windows run: 120, stopped early: None
- peak power 1752 MW of 2430
- warm-up: 11 min, reached 0.98: True
- mean 0.9867 /s, lowest window 0.900, lowest 10-block 0.943
- crude top-up to 300000 every 10 game s (deliberate cheat, state it in the thesis), 3930 spot resets in 786 calls
- mean crude 2826 /s
- mean power 1713 MW

| recipe | crafts/s | need | ratio | idle share |
|---|---|---|---|---|
| bob-carbon-dioxide-oil-processing | 4.9385 | 5.144598930481297 | 0.9599 | 0.1161 |
| bob-phenolic-board | 31.3301 | 32.0 | 0.9791 | 0.3479 |
| bob-circuit-board | 62.6711 | 64.0 | 0.9792 | 0.0673 |
| cp-advanced-circuit-board | 62.6813 | 64.0 | 0.9794 | 0.0683 |
| bob-alumina | 62.8323 | 64.0 | 0.9818 | 0.0771 |
| bob-aluminium-plate | 31.4201 | 32.0 | 0.9819 | 0.0731 |
| advanced-circuit | 31.4369 | 32.0 | 0.9824 | 0.0745 |
| bob-resin-wood | 92.189 | 93.8 | 0.9828 | 0.0893 |
| bob-synthetic-wood | 87.3948 | 88.9 | 0.9831 | 0.0637 |
| cp-electronic-circuit-board | 102.3436 | 104.0 | 0.9841 | 0.0874 |
| electronic-circuit | 102.345 | 104.0 | 0.9841 | 0.0913 |
| bob-basic-electronic-components | 89.3756 | 90.8 | 0.9843 | 0.0706 |
| bob-tin-plate | 532.1294 | 540.3523809523809 | 0.9848 | 0.0626 |
| bob-solder-alloy | 22.1316 | 22.473 | 0.9848 | 0.0771 |
| bob-solder | 60.8598 | 61.8 | 0.9848 | 0.1028 |
| cp-advanced-processing-board | 17.744 | 18.0 | 0.9858 | 0.0792 |
| bob-electronic-components | 122.2786 | 124.0 | 0.9861 | 0.0611 |
| bob-wooden-board | 51.2902 | 52.0 | 0.9864 | 0.0859 |
| bob-robot-brain-4 | 0.9866 | 1.0 | 0.9866 | 0.1778 |
| processing-unit | 7.8936 | 8.0 | 0.9867 | 0.0597 |
| bob-titanium-plate | 15.7875 | 16.0 | 0.9867 | 0.0962 |
| ammonia | 0.4933 | 0.5 | 0.9867 | 0.8486 |
| bob-nitric-oxide | 0.4933 | 0.5 | 0.9867 | 0.8472 |
| bob-nitrogen-dioxide | 0.4933 | 0.5 | 0.9867 | 0.8194 |
| bob-hydrogen-peroxide | 1.2333 | 1.25 | 0.9867 | 0.5861 |
| bob-nitric-acid | 0.4933 | 0.5 | 0.9867 | 0.8486 |
| bob-advanced-processing-unit | 1.9735 | 2.0 | 0.9868 | 0.0743 |
| copper-plate | 811.0237 | 821.7142857142857 | 0.987 | 0.0609 |
| copper-cable | 658.569 | 667.2 | 0.9871 | 0.0646 |
| bob-tinned-copper-cable | 270.5986 | 274.133 | 0.9871 | 0.0602 |
| plastic-bar | 107.236 | 108.6 | 0.9874 | 0.0829 |
| bob-basic-circuit-board | 102.7048 | 104.0 | 0.9875 | 0.0805 |
| bob-silicon-wafer | 74.5703 | 75.4 | 0.989 | 0.0656 |
| bob-ferric-chloride-solution | 13.0664 | 13.2 | 0.9899 | 0.0675 |
| carbon | 90.9657 | 91.85 | 0.9904 | 0.0722 |
| bob-integrated-electronics | 66.5659 | 67.2 | 0.9906 | 0.0652 |
| bob-gilded-copper-cable | 23.8157 | 24.0 | 0.9923 | 0.2562 |
| bob-processing-electronics | 14.2904 | 14.4 | 0.9924 | 0.0743 |
| bob-gold-plate | 79.4942 | 80.0 | 0.9937 | 0.0646 |
| iron-plate | 127.1835 | 127.972 | 0.9938 | 0.0578 |
| cp-processing-board | 31.8082 | 32.0 | 0.994 | 0.0553 |
| light-oil-cracking | 41.5681 | 41.678909090909094 | 0.9973 | 0.0647 |
| bob-multi-layer-circuit-board | 17.9596 | 18.0 | 0.9978 | 0.0685 |
| bob-hydrogen-chloride | 137.5188 | 137.64000000000001 | 0.9991 | 0.0561 |
| bob-calcium-chloride | 121.8236 | 121.80000000000001 | 1.0002 | 0.0661 |
| bob-limestone | 121.8301 | 121.80000000000001 | 1.0002 | 0.0591 |
| bob-sulfur-3 | 21.0877 | 21.07991871657754 | 1.0004 | 0.1383 |
| bob-petroleum-gas-sweetening | 70.3018 | 70.26639572192514 | 1.0005 | 0.0593 |
| bob-glass | 25.0353 | 25.0 | 1.0014 | 0.0473 |
| bob-fibreglass-board | 25.0393 | 25.0 | 1.0016 | 0.2198 |
| bob-silver-plate | 54.6031 | 54.476190476190474 | 1.0023 | 0.0507 |
| bob-superior-circuit-board | 32.076 | 32.0 | 1.0024 | 0.0452 |
| void-bob-carbon-dioxide | 111.9547 | 111.51080213903741 | 1.004 | 0.0929 |
| advanced-oil-processing | 23.3214 | 23.212962566844915 | 1.0047 | 0.0443 |
| bob-silicon-plate | 45.1203 | 44.9 | 1.0049 | 0.058 |
| bob-brine | 122.7499 | 121.86000000000001 | 1.0073 | 0.0991 |
| bob-brine-electrolysis | 122.75 | 121.86000000000001 | 1.0073 | 0.0405 |
| bob-salt | 122.7497 | 121.86000000000001 | 1.0073 | 0.0409 |
| sulfuric-acid | 22.3115 | 21.972 | 1.0155 | 0.0919 |
| bob-pure-water | 16.7658 | 16.39198374331551 | 1.0228 | 0.0342 |
| void-bob-hydrogen | 97.4474 | 94.06983743315509 | 1.0359 | 0.0423 |
| bob-sodium-hydroxide-sink | 59.9509 | 57.860000000000014 | 1.0361 | 0.1632 |
| void-steam | 119.937 | 115.72000000000004 | 1.0364 | 0.0519 |
| bob-nitrogen | 9.6093 | 9.25 | 1.0388 | 0.0898 |
| bob-liquid-air | 2.4024 | 2.3125 | 1.0389 | 0.6403 |
| bob-silicon-nitride | 14.9694 | 14.4 | 1.0395 | 0.0339 |
| bob-water-electrolysis | 45.5 | 42.65983743315508 | 1.0666 | 0.0 |
| bob-silicon-powder | 15.3961 | 14.4 | 1.0692 | 0.0004 |
| bob-module-case | 1.2 | 1.0 | 1.2 | 0.0 |
| steel-plate | 1.25 | 1.0 | 1.25 | 0.0 |
| sulfur | 3.2332 | 2.2302032085561523 | 1.4497 | 0.0847 |
| void-bob-chlorine | 1.4354 | None | None | 0.9213 |
| void-bob-oxygen | 1.2632 | None | None | 0.9088 |

| ore | drills | items/s per drill | working | output full |
|---|---|---|---|---|
| copper-ore | 30 | 27.04 | 0.534 | 0.466 |
| bob-quartz | 6 | 19.21 | 0.221 | 0.779 |
| bob-rutile-ore | 2 | 15.79 | 0.85 | 0.15 |
| bob-bauxite-ore | 4 | 15.7 | 0.476 | 0.524 |
| bob-tin-ore | 20 | 26.61 | 0.42 | 0.58 |
| iron-ore | 6 | 23.37 | 0.469 | 0.531 |
| bob-silver-ore | 2 | 27.3 | 0.267 | 0.733 |
| bob-gold-ore | 4 | 19.87 | 0.264 | 0.736 |
| stone | 6 | 20.31 | 0.36 | 0.64 |
| coal | 20 | 25.95 | 0.512 | 0.488 |

| machine type | idle share |
|---|---|
| bob-electric-chemical-mixing-furnace-2 | 0.0613 |
| bob-chemical-plant-4 | 0.0807 |
| bob-oil-refinery-4 | 0.0577 |
| bob-electrolyser-5 | 0.0499 |
| bob-void-pump | 0.1315 |
| bob-assembling-machine-6 | 0.061 |
| bob-electronics-machine-3 | 0.0719 |
| bob-air-pump-4 | 0.6403 |
| bob-distillery-5 | 0.0342 |
