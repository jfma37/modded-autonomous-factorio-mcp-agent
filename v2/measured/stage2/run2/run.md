# Stage 2 whole-chain run

Gate: **FAILED**

- mean >= 0.995 /s: NO
- no 10-window block below 0.98: NO
- every recipe at or above need (0.5% tolerance): NO
- no machine in no_power: yes
- power below 2430 MW: yes

- windows run: 71, stopped early: robot brains under 0.1 /s for 10 minutes
- peak power 1367 MW of 2430
- warm-up: 30 min, reached 0.98: False
- mean 0.3662 /s, lowest window 0.000, lowest 10-block 0.027
- crude top-up to 300000 every 10 game s (deliberate cheat, state it in the thesis), 3030 spot resets in 606 calls
- mean crude 1212 /s
- mean power 746 MW

| recipe | crafts/s | need | ratio | idle share |
|---|---|---|---|---|
| bob-silicon-nitride | 4.5455 | 14.4 | 0.3157 | 0.7091 |
| bob-liquid-air | 0.7326 | 2.3125 | 0.3168 | 0.8709 |
| bob-nitrogen | 2.9306 | 9.25 | 0.3168 | 0.7058 |
| bob-processing-electronics | 4.6128 | 14.4 | 0.3203 | 0.7031 |
| bob-gilded-copper-cable | 7.6901 | 24.0 | 0.3204 | 0.7658 |
| cp-advanced-processing-board | 6.2426 | 18.0 | 0.3468 | 0.6784 |
| bob-gold-plate | 27.9389 | 80.0 | 0.3492 | 0.672 |
| bob-multi-layer-circuit-board | 6.3536 | 18.0 | 0.353 | 0.6713 |
| bob-silicon-powder | 5.1948 | 14.4 | 0.3607 | 0.6638 |
| bob-nitric-acid | 0.1814 | 0.5 | 0.3627 | 0.939 |
| bob-hydrogen-peroxide | 0.4534 | 1.25 | 0.3628 | 0.8451 |
| ammonia | 0.1815 | 0.5 | 0.3629 | 0.9225 |
| bob-nitric-oxide | 0.1815 | 0.5 | 0.3629 | 0.9178 |
| bob-nitrogen-dioxide | 0.1814 | 0.5 | 0.3629 | 0.9343 |
| bob-advanced-processing-unit | 0.726 | 2.0 | 0.363 | 0.6661 |
| bob-robot-brain-4 | 0.3657 | 1.0 | 0.3657 | 0.6937 |
| bob-carbon-dioxide-oil-processing | 1.9608 | 5.144598930481297 | 0.3811 | 0.6385 |
| electronic-circuit | 41.6165 | 104.0 | 0.4002 | 0.6345 |
| bob-silicon-wafer | 30.2897 | 75.4 | 0.4017 | 0.6208 |
| bob-solder | 24.8269 | 61.8 | 0.4017 | 0.6362 |
| bob-solder-alloy | 9.0316 | 22.473 | 0.4019 | 0.6235 |
| bob-integrated-electronics | 27.0555 | 67.2 | 0.4026 | 0.622 |
| cp-electronic-circuit-board | 42.0658 | 104.0 | 0.4045 | 0.6249 |
| copper-cable | 270.9719 | 667.2 | 0.4061 | 0.6172 |
| bob-basic-circuit-board | 42.3597 | 104.0 | 0.4073 | 0.624 |
| bob-wooden-board | 21.1797 | 52.0 | 0.4073 | 0.6157 |
| bob-alumina | 26.1641 | 64.0 | 0.4088 | 0.6138 |
| bob-fibreglass-board | 10.2205 | 25.0 | 0.4088 | 0.6761 |
| bob-basic-electronic-components | 37.1325 | 90.8 | 0.4089 | 0.6135 |
| bob-tinned-copper-cable | 112.4728 | 274.133 | 0.4103 | 0.6109 |
| bob-glass | 10.2912 | 25.0 | 0.4116 | 0.6065 |
| bob-aluminium-plate | 13.1753 | 32.0 | 0.4117 | 0.613 |
| copper-plate | 339.7435 | 821.7142857142857 | 0.4135 | 0.6073 |
| plastic-bar | 44.9648 | 108.6 | 0.414 | 0.6217 |
| bob-tin-plate | 224.1912 | 540.3523809523809 | 0.4149 | 0.6053 |
| bob-resin-wood | 38.9377 | 93.8 | 0.4151 | 0.6141 |
| bob-ferric-chloride-solution | 5.4921 | 13.2 | 0.4161 | 0.6054 |
| bob-electronic-components | 51.6334 | 124.0 | 0.4164 | 0.6056 |
| bob-synthetic-wood | 37.2852 | 88.9 | 0.4194 | 0.5994 |
| carbon | 38.8476 | 91.85 | 0.4229 | 0.6045 |
| advanced-circuit | 13.5409 | 32.0 | 0.4232 | 0.6025 |
| iron-plate | 54.2105 | 127.972 | 0.4236 | 0.598 |
| processing-unit | 3.4056 | 8.0 | 0.4257 | 0.5977 |
| bob-silver-plate | 23.219 | 54.476190476190474 | 0.4262 | 0.5963 |
| bob-sulfur-3 | 9.0062 | 21.07991871657754 | 0.4272 | 0.6177 |
| bob-petroleum-gas-sweetening | 30.0227 | 70.26639572192514 | 0.4273 | 0.5834 |
| bob-titanium-plate | 6.8373 | 16.0 | 0.4273 | 0.6099 |
| light-oil-cracking | 17.8521 | 41.678909090909094 | 0.4283 | 0.5959 |
| bob-silicon-plate | 19.2447 | 44.9 | 0.4286 | 0.6072 |
| cp-advanced-circuit-board | 27.432 | 64.0 | 0.4286 | 0.5941 |
| cp-processing-board | 13.8239 | 32.0 | 0.432 | 0.5865 |
| bob-brine-electrolysis | 52.8232 | 121.86000000000001 | 0.4335 | 0.5886 |
| bob-brine | 52.8386 | 121.86000000000001 | 0.4336 | 0.6101 |
| bob-calcium-chloride | 53.111 | 121.80000000000001 | 0.4361 | 0.5856 |
| bob-salt | 53.1846 | 121.86000000000001 | 0.4364 | 0.592 |
| advanced-oil-processing | 10.1515 | 23.212962566844915 | 0.4373 | 0.59 |
| void-bob-hydrogen | 41.1358 | 94.06983743315509 | 0.4373 | 0.6236 |
| bob-phenolic-board | 14.015 | 32.0 | 0.438 | 0.725 |
| bob-pure-water | 7.1789 | 16.39198374331551 | 0.438 | 0.5732 |
| bob-circuit-board | 28.065 | 64.0 | 0.4385 | 0.5829 |
| bob-superior-circuit-board | 14.038 | 32.0 | 0.4387 | 0.5832 |
| sulfuric-acid | 9.687 | 21.972 | 0.4409 | 0.5979 |
| bob-hydrogen-chloride | 60.8618 | 137.64000000000001 | 0.4422 | 0.5742 |
| bob-limestone | 53.9171 | 121.80000000000001 | 0.4427 | 0.5842 |
| bob-water-electrolysis | 19.1365 | 42.65983743315508 | 0.4486 | 0.5728 |
| void-bob-carbon-dioxide | 50.0389 | 111.51080213903741 | 0.4487 | 0.6147 |
| bob-sodium-hydroxide-sink | 28.2632 | 57.860000000000014 | 0.4885 | 0.5845 |
| void-steam | 56.5584 | 115.72000000000004 | 0.4888 | 0.5824 |
| bob-module-case | 0.7726 | 1.0 | 0.7726 | 0.3521 |
| sulfur | 1.9363 | 2.2302032085561523 | 0.8682 | 0.439 |
| steel-plate | 1.25 | 1.0 | 1.25 | 0.0 |

| ore | drills | items/s per drill | working | output full |
|---|---|---|---|---|
| copper-ore | 24 | 14.13 | 0.271 | 0.729 |
| bob-quartz | 4 | 12.2 | 0.158 | 0.842 |
| bob-rutile-ore | 2 | 6.88 | 0.378 | 0.622 |
| bob-bauxite-ore | 2 | 13.11 | 0.411 | 0.589 |
| bob-tin-ore | 16 | 13.99 | 0.223 | 0.777 |
| iron-ore | 4 | 14.9 | 0.376 | 0.624 |
| bob-silver-ore | 2 | 11.59 | 0.154 | 0.846 |
| bob-gold-ore | 4 | 6.97 | 0.093 | 0.907 |
| stone | 4 | 13.49 | 0.232 | 0.768 |
| coal | 16 | 14.1 | 0.284 | 0.716 |

| machine type | idle share |
|---|---|
| bob-electric-chemical-mixing-furnace-2 | 0.6104 |
| bob-chemical-plant-4 | 0.5984 |
| bob-oil-refinery-4 | 0.599 |
| bob-electrolyser-5 | 0.5974 |
| bob-assembling-machine-6 | 0.6253 |
| bob-electronics-machine-3 | 0.6148 |
| bob-air-pump-4 | 0.8709 |
| bob-void-pump | 0.6056 |
| bob-distillery-5 | 0.5732 |
