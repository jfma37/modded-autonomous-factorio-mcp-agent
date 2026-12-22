# Stage 2 whole-chain run

Gate: **FAILED**

- all 120 measurement windows completed: yes
- mean >= 0.995 /s: yes
- no 10-window block below 0.98: NO
- every recipe at or above need (0.5% tolerance): NO
- no machine in no_power: yes
- power below 2430 MW: yes

- measured windows: 120 of 120, stopped early: None
- peak power 1785 MW of 2430
- warm-up: 10 min, reached 0.98: True
- mean 1.0011 /s, lowest window 0.917, lowest 10-block 0.968
- crude top-up to 300000 every 10 game s (deliberate cheat, state it in the thesis), 3900 spot resets in 780 calls
- mean crude 2880 /s
- mean power 1746 MW

| recipe | crafts/s | need | ratio | idle share |
|---|---|---|---|---|
| bob-carbon-dioxide-oil-processing | 5.0735 | 5.144598930481297 | 0.9862 | 0.0911 |
| cp-advanced-circuit-board | 63.3772 | 64.0 | 0.9903 | 0.0567 |
| bob-basic-circuit-board | 103.5141 | 104.0 | 0.9953 | 0.075 |
| bob-wooden-board | 51.7571 | 52.0 | 0.9953 | 0.073 |
| bob-circuit-board | 63.7441 | 64.0 | 0.996 | 0.0512 |
| advanced-circuit | 31.8869 | 32.0 | 0.9965 | 0.0626 |
| bob-alumina | 63.7791 | 64.0 | 0.9965 | 0.0612 |
| bob-aluminium-plate | 31.8909 | 32.0 | 0.9966 | 0.0586 |
| bob-basic-electronic-components | 90.5723 | 90.8 | 0.9975 | 0.0553 |
| bob-solder-alloy | 22.4261 | 22.473 | 0.9979 | 0.0661 |
| bob-solder | 61.6728 | 61.8 | 0.9979 | 0.0938 |
| electronic-circuit | 103.8224 | 104.0 | 0.9983 | 0.0745 |
| cp-electronic-circuit-board | 103.8213 | 104.0 | 0.9983 | 0.0763 |
| bob-electronic-components | 123.8463 | 124.0 | 0.9988 | 0.0498 |
| bob-tin-plate | 539.9507 | 540.3523809523809 | 0.9993 | 0.0487 |
| copper-plate | 821.3476 | 821.7142857142857 | 0.9996 | 0.0491 |
| copper-cable | 667.012 | 667.2 | 0.9997 | 0.0515 |
| bob-synthetic-wood | 88.9578 | 88.9 | 1.0007 | 0.0537 |
| bob-tinned-copper-cable | 274.4293 | 274.133 | 1.0011 | 0.0464 |
| plastic-bar | 108.7176 | 108.6 | 1.0011 | 0.0851 |
| bob-advanced-processing-unit | 2.0023 | 2.0 | 1.0012 | 0.0606 |
| bob-robot-brain-4 | 1.0012 | 1.0 | 1.0012 | 0.1669 |
| cp-advanced-processing-board | 18.0222 | 18.0 | 1.0012 | 0.0574 |
| processing-unit | 8.0101 | 8.0 | 1.0013 | 0.0464 |
| bob-resin-wood | 93.9316 | 93.8 | 1.0014 | 0.0739 |
| bob-silicon-wafer | 75.7081 | 75.4 | 1.0041 | 0.0516 |
| bob-phenolic-board | 32.1753 | 32.0 | 1.0055 | 0.3306 |
| bob-gold-plate | 80.4526 | 80.0 | 1.0057 | 0.0535 |
| carbon | 92.3868 | 91.85 | 1.0058 | 0.0577 |
| bob-integrated-electronics | 67.6439 | 67.2 | 1.0066 | 0.0503 |
| cp-processing-board | 32.2201 | 32.0 | 1.0069 | 0.0392 |
| bob-silver-plate | 54.91 | 54.476190476190474 | 1.008 | 0.045 |
| bob-multi-layer-circuit-board | 18.1559 | 18.0 | 1.0087 | 0.0545 |
| bob-gilded-copper-cable | 24.2215 | 24.0 | 1.0092 | 0.2427 |
| bob-processing-electronics | 14.5335 | 14.4 | 1.0093 | 0.0674 |
| iron-plate | 129.201 | 127.972 | 1.0096 | 0.0427 |
| bob-fibreglass-board | 25.2388 | 25.0 | 1.0096 | 0.2003 |
| bob-superior-circuit-board | 32.3174 | 32.0 | 1.0099 | 0.0382 |
| bob-glass | 25.2578 | 25.0 | 1.0103 | 0.0375 |
| bob-ferric-chloride-solution | 13.3975 | 13.2 | 1.015 | 0.2652 |
| light-oil-cracking | 42.3531 | 41.678909090909094 | 1.0162 | 0.0441 |
| bob-petroleum-gas-sweetening | 71.5946 | 70.26639572192514 | 1.0189 | 0.0571 |
| bob-sulfur-3 | 21.4782 | 21.07991871657754 | 1.0189 | 0.0282 |
| advanced-oil-processing | 23.7256 | 23.212962566844915 | 1.0221 | 0.0282 |
| bob-silicon-plate | 45.9253 | 44.9 | 1.0228 | 0.0479 |
| bob-titanium-plate | 16.3894 | 16.0 | 1.0243 | 0.0631 |
| bob-calcium-chloride | 125.0104 | 121.80000000000001 | 1.0264 | 0.0391 |
| bob-limestone | 125.0171 | 121.80000000000001 | 1.0264 | 0.0347 |
| bob-hydrogen-chloride | 141.3697 | 137.64000000000001 | 1.0271 | 0.0385 |
| void-bob-carbon-dioxide | 114.871 | 111.51080213903741 | 1.0301 | 0.0958 |
| bob-silicon-nitride | 14.8763 | 14.4 | 1.0331 | 0.0345 |
| sulfuric-acid | 22.8779 | 21.972 | 1.0412 | 0.0679 |
| bob-brine | 127.9997 | 121.86000000000001 | 1.0504 | 0.0138 |
| bob-brine-electrolysis | 127.9986 | 121.86000000000001 | 1.0504 | 0.0024 |
| bob-salt | 128.0 | 121.86000000000001 | 1.0504 | 0.0 |
| bob-liquid-air | 2.4453 | 2.3125 | 1.0574 | 0.6486 |
| bob-nitrogen | 9.7812 | 9.25 | 1.0574 | 0.0653 |
| void-bob-hydrogen | 99.9751 | 94.06983743315509 | 1.0628 | 0.0018 |
| bob-pure-water | 17.508 | 16.39198374331551 | 1.0681 | 0.0725 |
| bob-silicon-powder | 15.4 | 14.4 | 1.0694 | 0.0 |
| void-steam | 124.0322 | 115.72000000000004 | 1.0718 | 0.0148 |
| bob-sodium-hydroxide-sink | 62.0283 | 57.860000000000014 | 1.072 | 0.0118 |
| bob-water-electrolysis | 48.2106 | 42.65983743315508 | 1.1301 | 0.0405 |
| bob-module-case | 1.2 | 1.0 | 1.2 | 0.0 |
| steel-plate | 1.25 | 1.0 | 1.25 | 0.0 |
| sulfur | 3.5 | 2.2302032085561523 | 1.5694 | 0.0 |
| bob-nitrogen-dioxide | 0.9535 | 0.5 | 1.9069 | 0.9 |
| bob-nitric-acid | 0.9535 | 0.5 | 1.9069 | 0.8972 |
| ammonia | 0.9536 | 0.5 | 1.9072 | 0.9292 |
| bob-nitric-oxide | 0.9536 | 0.5 | 1.9072 | 0.4278 |
| bob-hydrogen-peroxide | 2.4472 | 1.25 | 1.9577 | 0.2931 |
| item-bob-sodium-hydroxide-incineration | 2.1817 | None | None | 0.9694 |
| void-bob-chlorine | 4.1718 | None | None | 0.6847 |
| void-bob-hydrogen-sulfide | 0.0 | None | None | 1.0 |
| void-bob-oxygen | 0.7903 | None | None | 0.9662 |

| ore | drills | items/s per drill | working | output full |
|---|---|---|---|---|
| copper-ore | 30 | 27.38 | 0.535 | 0.465 |
| bob-quartz | 6 | 19.52 | 0.228 | 0.772 |
| bob-rutile-ore | 2 | 16.39 | 0.901 | 0.099 |
| bob-bauxite-ore | 4 | 15.94 | 0.49 | 0.51 |
| bob-tin-ore | 20 | 27.0 | 0.421 | 0.579 |
| iron-ore | 6 | 23.77 | 0.471 | 0.529 |
| bob-silver-ore | 2 | 27.45 | 0.3 | 0.7 |
| bob-gold-ore | 4 | 20.11 | 0.322 | 0.678 |
| stone | 6 | 20.84 | 0.479 | 0.521 |
| coal | 22 | 24.04 | 0.469 | 0.531 |

| machine type | idle share |
|---|---|
| bob-electric-chemical-mixing-furnace-2 | 0.0487 |
| bob-chemical-plant-4 | 0.064 |
| bob-oil-refinery-4 | 0.0399 |
| bob-electrolyser-5 | 0.0357 |
| electric-incinerator | 0.9694 |
| bob-void-pump | 0.1366 |
| bob-assembling-machine-6 | 0.0486 |
| bob-electronics-machine-3 | 0.059 |
| bob-air-pump-4 | 0.6486 |
| bob-distillery-5 | 0.0725 |
