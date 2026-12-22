# Stage 2 whole-chain run

Gate: **FAILED**

- all 120 measurement windows completed: yes
- mean >= 0.995 /s: yes
- no 10-window block below 0.98: NO
- every recipe at or above need (0.5% tolerance): NO
- no machine in no_power: yes
- power below 2430 MW: yes

- measured windows: 120 of 120, stopped early: None
- peak power 1782 MW of 2430
- warm-up: 10 min, reached 0.98: True
- mean 1.0014 /s, lowest window 0.933, lowest 10-block 0.967
- crude top-up to 300000 every 10 game s (deliberate cheat, state it in the thesis), 3900 spot resets in 780 calls
- mean crude 2880 /s
- mean power 1746 MW

| recipe | crafts/s | need | ratio | idle share |
|---|---|---|---|---|
| bob-carbon-dioxide-oil-processing | 5.0599 | 5.144598930481297 | 0.9835 | 0.0924 |
| cp-advanced-circuit-board | 63.4519 | 64.0 | 0.9914 | 0.0555 |
| bob-basic-circuit-board | 103.5043 | 104.0 | 0.9952 | 0.0748 |
| bob-wooden-board | 51.7521 | 52.0 | 0.9952 | 0.0732 |
| bob-circuit-board | 63.7747 | 64.0 | 0.9965 | 0.051 |
| advanced-circuit | 31.8967 | 32.0 | 0.9968 | 0.0621 |
| bob-alumina | 63.7959 | 64.0 | 0.9968 | 0.061 |
| bob-aluminium-plate | 31.8974 | 32.0 | 0.9968 | 0.0591 |
| cp-electronic-circuit-board | 103.7236 | 104.0 | 0.9973 | 0.0711 |
| bob-basic-electronic-components | 90.5638 | 90.8 | 0.9974 | 0.0533 |
| bob-solder-alloy | 22.4257 | 22.473 | 0.9979 | 0.0653 |
| bob-solder | 61.671 | 61.8 | 0.9979 | 0.0911 |
| electronic-circuit | 103.8496 | 104.0 | 0.9986 | 0.0715 |
| bob-electronic-components | 123.9002 | 124.0 | 0.9992 | 0.049 |
| bob-tin-plate | 540.0529 | 540.3523809523809 | 0.9994 | 0.0483 |
| copper-plate | 821.4569 | 821.7142857142857 | 0.9997 | 0.0487 |
| copper-cable | 667.1084 | 667.2 | 0.9999 | 0.0526 |
| bob-synthetic-wood | 88.9111 | 88.9 | 1.0001 | 0.06 |
| bob-resin-wood | 93.8715 | 93.8 | 1.0008 | 0.0752 |
| bob-tinned-copper-cable | 274.4848 | 274.133 | 1.0013 | 0.0461 |
| bob-advanced-processing-unit | 2.0026 | 2.0 | 1.0013 | 0.0589 |
| bob-robot-brain-4 | 1.0013 | 1.0 | 1.0013 | 0.1623 |
| processing-unit | 8.0113 | 8.0 | 1.0014 | 0.0464 |
| plastic-bar | 108.7534 | 108.6 | 1.0014 | 0.0859 |
| cp-advanced-processing-board | 18.0245 | 18.0 | 1.0014 | 0.0619 |
| bob-silicon-wafer | 75.7261 | 75.4 | 1.0043 | 0.051 |
| bob-phenolic-board | 32.148 | 32.0 | 1.0046 | 0.328 |
| carbon | 92.3789 | 91.85 | 1.0058 | 0.0577 |
| bob-gold-plate | 80.472 | 80.0 | 1.0059 | 0.0533 |
| bob-integrated-electronics | 67.6472 | 67.2 | 1.0067 | 0.0498 |
| cp-processing-board | 32.2173 | 32.0 | 1.0068 | 0.0415 |
| bob-silver-plate | 54.9145 | 54.476190476190474 | 1.008 | 0.0453 |
| bob-multi-layer-circuit-board | 18.1611 | 18.0 | 1.0089 | 0.0546 |
| bob-gilded-copper-cable | 24.2252 | 24.0 | 1.0094 | 0.2389 |
| bob-processing-electronics | 14.5354 | 14.4 | 1.0094 | 0.0559 |
| bob-fibreglass-board | 25.2414 | 25.0 | 1.0097 | 0.199 |
| iron-plate | 129.2315 | 127.972 | 1.0098 | 0.0431 |
| bob-superior-circuit-board | 32.3217 | 32.0 | 1.0101 | 0.0382 |
| bob-glass | 25.2564 | 25.0 | 1.0103 | 0.0382 |
| bob-ferric-chloride-solution | 13.4048 | 13.2 | 1.0155 | 0.2646 |
| light-oil-cracking | 42.3598 | 41.678909090909094 | 1.0163 | 0.0496 |
| bob-petroleum-gas-sweetening | 71.6236 | 70.26639572192514 | 1.0193 | 0.0568 |
| bob-sulfur-3 | 21.487 | 21.07991871657754 | 1.0193 | 0.0579 |
| advanced-oil-processing | 23.7423 | 23.212962566844915 | 1.0228 | 0.0279 |
| bob-silicon-plate | 45.938 | 44.9 | 1.0231 | 0.0401 |
| bob-titanium-plate | 16.3919 | 16.0 | 1.0245 | 0.0638 |
| bob-calcium-chloride | 125.0431 | 121.80000000000001 | 1.0266 | 0.0352 |
| bob-limestone | 125.0382 | 121.80000000000001 | 1.0266 | 0.0349 |
| bob-hydrogen-chloride | 141.4102 | 137.64000000000001 | 1.0274 | 0.0379 |
| void-bob-carbon-dioxide | 114.9184 | 111.51080213903741 | 1.0306 | 0.0958 |
| bob-silicon-nitride | 14.8785 | 14.4 | 1.0332 | 0.0458 |
| sulfuric-acid | 22.8866 | 21.972 | 1.0416 | 0.0671 |
| bob-brine | 128.0003 | 121.86000000000001 | 1.0504 | 0.0159 |
| bob-brine-electrolysis | 127.9986 | 121.86000000000001 | 1.0504 | 0.0023 |
| bob-salt | 128.0 | 121.86000000000001 | 1.0504 | 0.0 |
| bob-liquid-air | 2.4457 | 2.3125 | 1.0576 | 0.6278 |
| bob-nitrogen | 9.7829 | 9.25 | 1.0576 | 0.0741 |
| void-bob-hydrogen | 99.9748 | 94.06983743315509 | 1.0628 | 0.0016 |
| bob-pure-water | 17.5084 | 16.39198374331551 | 1.0681 | 0.0755 |
| bob-silicon-powder | 15.4 | 14.4 | 1.0694 | 0.0 |
| void-steam | 124.1075 | 115.72000000000004 | 1.0725 | 0.0125 |
| bob-sodium-hydroxide-sink | 62.0674 | 57.860000000000014 | 1.0727 | 0.0139 |
| bob-water-electrolysis | 48.2147 | 42.65983743315508 | 1.1302 | 0.0458 |
| bob-module-case | 1.2 | 1.0 | 1.2 | 0.0 |
| steel-plate | 1.25 | 1.0 | 1.25 | 0.0 |
| sulfur | 3.5 | 2.2302032085561523 | 1.5694 | 0.0 |
| ammonia | 0.9537 | 0.5 | 1.9075 | 0.9417 |
| bob-nitric-oxide | 0.9537 | 0.5 | 1.9075 | 0.9236 |
| bob-nitrogen-dioxide | 0.9538 | 0.5 | 1.9075 | 0.4681 |
| bob-nitric-acid | 0.9538 | 0.5 | 1.9075 | 0.4139 |
| bob-hydrogen-peroxide | 2.4478 | 1.25 | 1.9582 | 0.3 |
| item-bob-sodium-hydroxide-incineration | 2.1179 | None | None | 0.9698 |
| void-bob-chlorine | 4.1352 | None | None | 0.7532 |
| void-bob-hydrogen-sulfide | 0.0 | None | None | 1.0 |
| void-bob-oxygen | 0.7833 | None | None | 0.9454 |

| ore | drills | items/s per drill | working | output full |
|---|---|---|---|---|
| copper-ore | 30 | 27.38 | 0.548 | 0.452 |
| bob-quartz | 6 | 19.52 | 0.231 | 0.769 |
| bob-rutile-ore | 2 | 16.39 | 0.899 | 0.101 |
| bob-bauxite-ore | 4 | 15.95 | 0.492 | 0.508 |
| bob-tin-ore | 20 | 27.0 | 0.434 | 0.566 |
| iron-ore | 6 | 23.78 | 0.469 | 0.531 |
| bob-silver-ore | 2 | 27.45 | 0.323 | 0.677 |
| bob-gold-ore | 4 | 20.12 | 0.301 | 0.699 |
| stone | 6 | 20.84 | 0.357 | 0.643 |
| coal | 22 | 24.04 | 0.461 | 0.539 |

| machine type | idle share |
|---|---|
| bob-electric-chemical-mixing-furnace-2 | 0.0486 |
| bob-chemical-plant-4 | 0.0642 |
| bob-oil-refinery-4 | 0.0399 |
| bob-electrolyser-5 | 0.0347 |
| electric-incinerator | 0.9698 |
| bob-void-pump | 0.1377 |
| bob-assembling-machine-6 | 0.0485 |
| bob-electronics-machine-3 | 0.0581 |
| bob-air-pump-4 | 0.6278 |
| bob-distillery-5 | 0.0755 |
