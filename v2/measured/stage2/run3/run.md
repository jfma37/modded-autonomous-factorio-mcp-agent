# Stage 2 whole-chain run

Gate: **FAILED**

- mean >= 0.995 /s: NO
- no 10-window block below 0.98: NO
- every recipe at or above need (0.5% tolerance): NO
- no machine in no_power: yes
- power below 2430 MW: yes

- windows run: 120, stopped early: None
- peak power 1204 MW of 2430
- warm-up: 30 min, reached 0.98: False
- mean 0.5256 /s, lowest window 0.350, lowest 10-block 0.377
- crude top-up to 300000 every 10 game s (deliberate cheat, state it in the thesis), 4500 spot resets in 900 calls
- mean crude 1551 /s
- mean power 989 MW

| recipe | crafts/s | need | ratio | idle share |
|---|---|---|---|---|
| bob-carbon-dioxide-oil-processing | 2.3508 | 5.144598930481297 | 0.4569 | 0.5813 |
| bob-alumina | 33.2838 | 64.0 | 0.5201 | 0.5114 |
| bob-aluminium-plate | 16.6654 | 32.0 | 0.5208 | 0.5094 |
| advanced-circuit | 16.7594 | 32.0 | 0.5237 | 0.5072 |
| electronic-circuit | 54.5204 | 104.0 | 0.5242 | 0.5175 |
| processing-unit | 4.1952 | 8.0 | 0.5244 | 0.5011 |
| ammonia | 0.2624 | 0.5 | 0.5247 | 0.9292 |
| bob-nitric-oxide | 0.2624 | 0.5 | 0.5247 | 0.9153 |
| bob-nitrogen-dioxide | 0.2624 | 0.5 | 0.5247 | 0.9222 |
| bob-hydrogen-peroxide | 0.6558 | 1.25 | 0.5247 | 0.8167 |
| bob-nitric-acid | 0.2624 | 0.5 | 0.5247 | 0.925 |
| bob-advanced-processing-unit | 1.0496 | 2.0 | 0.5248 | 0.5005 |
| bob-titanium-plate | 8.3977 | 16.0 | 0.5249 | 0.521 |
| bob-robot-brain-4 | 0.5255 | 1.0 | 0.5255 | 0.563 |
| cp-advanced-circuit-board | 33.6449 | 64.0 | 0.5257 | 0.5004 |
| cp-processing-board | 16.8382 | 32.0 | 0.5262 | 0.5005 |
| cp-electronic-circuit-board | 54.799 | 104.0 | 0.5269 | 0.5109 |
| bob-basic-electronic-components | 47.9315 | 90.8 | 0.5279 | 0.5004 |
| bob-phenolic-board | 16.8974 | 32.0 | 0.528 | 0.6683 |
| bob-basic-circuit-board | 54.9237 | 104.0 | 0.5281 | 0.5081 |
| bob-electronic-components | 65.4841 | 124.0 | 0.5281 | 0.4977 |
| bob-wooden-board | 27.4603 | 52.0 | 0.5281 | 0.5127 |
| bob-circuit-board | 33.8036 | 64.0 | 0.5282 | 0.4972 |
| bob-superior-circuit-board | 16.9204 | 32.0 | 0.5288 | 0.4965 |
| bob-synthetic-wood | 47.0263 | 88.9 | 0.529 | 0.5178 |
| bob-resin-wood | 49.6378 | 93.8 | 0.5292 | 0.5137 |
| bob-solder-alloy | 11.8961 | 22.473 | 0.5293 | 0.5053 |
| bob-solder | 32.7088 | 61.8 | 0.5293 | 0.5172 |
| copper-cable | 353.3324 | 667.2 | 0.5296 | 0.4993 |
| bob-silver-plate | 28.853 | 54.476190476190474 | 0.5296 | 0.4989 |
| bob-tinned-copper-cable | 145.3436 | 274.133 | 0.5302 | 0.4934 |
| bob-tin-plate | 286.9373 | 540.3523809523809 | 0.531 | 0.4944 |
| bob-ferric-chloride-solution | 7.0144 | 13.2 | 0.5314 | 0.4996 |
| plastic-bar | 57.7579 | 108.6 | 0.5318 | 0.517 |
| copper-plate | 437.3761 | 821.7142857142857 | 0.5323 | 0.4938 |
| bob-fibreglass-board | 13.3377 | 25.0 | 0.5335 | 0.5917 |
| bob-silicon-wafer | 40.2721 | 75.4 | 0.5341 | 0.4951 |
| bob-glass | 13.3546 | 25.0 | 0.5342 | 0.4901 |
| bob-integrated-electronics | 35.9024 | 67.2 | 0.5343 | 0.4966 |
| bob-gold-plate | 42.8905 | 80.0 | 0.5361 | 0.4962 |
| cp-advanced-processing-board | 9.6782 | 18.0 | 0.5377 | 0.4954 |
| bob-processing-electronics | 7.7493 | 14.4 | 0.5381 | 0.4972 |
| bob-gilded-copper-cable | 12.9141 | 24.0 | 0.5381 | 0.5941 |
| bob-multi-layer-circuit-board | 9.6997 | 18.0 | 0.5389 | 0.4946 |
| carbon | 49.6874 | 91.85 | 0.541 | 0.4936 |
| iron-plate | 69.5681 | 127.972 | 0.5436 | 0.4846 |
| light-oil-cracking | 22.8686 | 41.678909090909094 | 0.5487 | 0.4868 |
| bob-petroleum-gas-sweetening | 38.7812 | 70.26639572192514 | 0.5519 | 0.4795 |
| bob-sulfur-3 | 11.6339 | 21.07991871657754 | 0.5519 | 0.5062 |
| bob-brine | 67.6595 | 121.86000000000001 | 0.5552 | 0.496 |
| bob-brine-electrolysis | 67.6521 | 121.86000000000001 | 0.5552 | 0.4697 |
| bob-salt | 67.7194 | 121.86000000000001 | 0.5557 | 0.4706 |
| bob-liquid-air | 1.299 | 2.3125 | 0.5617 | 0.7389 |
| bob-nitrogen | 5.1962 | 9.25 | 0.5618 | 0.5403 |
| bob-silicon-nitride | 8.0936 | 14.4 | 0.5621 | 0.478 |
| bob-calcium-chloride | 68.5776 | 121.80000000000001 | 0.563 | 0.4596 |
| bob-hydrogen-chloride | 77.5662 | 137.64000000000001 | 0.5635 | 0.4599 |
| bob-limestone | 68.9878 | 121.80000000000001 | 0.5664 | 0.4677 |
| advanced-oil-processing | 13.1548 | 23.212962566844915 | 0.5667 | 0.4579 |
| bob-silicon-plate | 25.6156 | 44.9 | 0.5705 | 0.4648 |
| sulfuric-acid | 12.628 | 21.972 | 0.5747 | 0.4829 |
| void-bob-carbon-dioxide | 64.2997 | 111.51080213903741 | 0.5766 | 0.5118 |
| bob-sodium-hydroxide-sink | 35.1619 | 57.860000000000014 | 0.6077 | 0.4431 |
| void-steam | 70.3251 | 115.72000000000004 | 0.6077 | 0.4784 |
| bob-silicon-powder | 9.2504 | 14.4 | 0.6424 | 0.3996 |
| bob-pure-water | 11.2876 | 16.39198374331551 | 0.6886 | 0.3431 |
| bob-module-case | 0.7196 | 1.0 | 0.7196 | 0.3815 |
| void-bob-hydrogen | 74.0008 | 94.06983743315509 | 0.7867 | 0.3223 |
| bob-water-electrolysis | 45.5 | 42.65983743315508 | 1.0666 | 0.0 |
| steel-plate | 1.1541 | 1.0 | 1.1541 | 0.0833 |
| sulfur | 2.5936 | 2.2302032085561523 | 1.1629 | 0.275 |
| void-bob-oxygen | 10.7989 | None | None | 0.294 |

| ore | drills | items/s per drill | working | output full |
|---|---|---|---|---|
| copper-ore | 24 | 18.22 | 0.364 | 0.636 |
| bob-quartz | 4 | 16.15 | 0.204 | 0.796 |
| bob-rutile-ore | 2 | 8.43 | 0.494 | 0.506 |
| bob-bauxite-ore | 2 | 16.66 | 0.499 | 0.501 |
| bob-tin-ore | 16 | 17.93 | 0.276 | 0.724 |
| iron-ore | 4 | 19.14 | 0.463 | 0.537 |
| bob-silver-ore | 2 | 14.42 | 0.218 | 0.782 |
| bob-gold-ore | 4 | 10.72 | 0.143 | 0.857 |
| stone | 4 | 17.25 | 0.349 | 0.651 |
| coal | 16 | 18.56 | 0.36 | 0.64 |

| machine type | idle share |
|---|---|
| bob-electric-chemical-mixing-furnace-2 | 0.4934 |
| bob-chemical-plant-4 | 0.4884 |
| bob-oil-refinery-4 | 0.4808 |
| bob-electrolyser-5 | 0.4094 |
| bob-assembling-machine-6 | 0.4857 |
| bob-electronics-machine-3 | 0.5022 |
| bob-air-pump-4 | 0.7389 |
| bob-void-pump | 0.4385 |
| bob-distillery-5 | 0.3431 |
