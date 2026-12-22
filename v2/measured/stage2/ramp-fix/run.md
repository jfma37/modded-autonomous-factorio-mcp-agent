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
- mean 1.0003 /s, lowest window 0.900, lowest 10-block 0.972
- crude top-up to 300000 every 10 game s (deliberate cheat, state it in the thesis), 3900 spot resets in 780 calls
- mean crude 2878 /s
- mean power 1745 MW

| recipe | crafts/s | need | ratio | idle share |
|---|---|---|---|---|
| bob-carbon-dioxide-oil-processing | 5.0621 | 5.144598930481297 | 0.984 | 0.0981 |
| cp-advanced-circuit-board | 63.3658 | 64.0 | 0.9901 | 0.0569 |
| bob-wooden-board | 51.7057 | 52.0 | 0.9943 | 0.0794 |
| bob-basic-circuit-board | 103.4136 | 104.0 | 0.9944 | 0.0776 |
| bob-circuit-board | 63.7235 | 64.0 | 0.9957 | 0.0521 |
| advanced-circuit | 31.8714 | 32.0 | 0.996 | 0.0618 |
| bob-alumina | 63.7453 | 64.0 | 0.996 | 0.0634 |
| bob-aluminium-plate | 31.8729 | 32.0 | 0.996 | 0.0599 |
| bob-basic-electronic-components | 90.4922 | 90.8 | 0.9966 | 0.0607 |
| cp-electronic-circuit-board | 103.6628 | 104.0 | 0.9968 | 0.0784 |
| bob-solder-alloy | 22.4069 | 22.473 | 0.9971 | 0.0659 |
| bob-solder | 61.6196 | 61.8 | 0.9971 | 0.0942 |
| electronic-circuit | 103.7732 | 104.0 | 0.9978 | 0.0765 |
| bob-electronic-components | 123.7793 | 124.0 | 0.9982 | 0.0492 |
| bob-tin-plate | 539.6096 | 540.3523809523809 | 0.9986 | 0.0496 |
| copper-plate | 820.808 | 821.7142857142857 | 0.9989 | 0.05 |
| copper-cable | 666.5592 | 667.2 | 0.999 | 0.052 |
| bob-synthetic-wood | 88.8776 | 88.9 | 0.9997 | 0.0572 |
| bob-robot-brain-4 | 1.0002 | 1.0 | 1.0002 | 0.1674 |
| bob-resin-wood | 93.8354 | 93.8 | 1.0004 | 0.0752 |
| bob-tinned-copper-cable | 274.2578 | 274.133 | 1.0005 | 0.0459 |
| plastic-bar | 108.6535 | 108.6 | 1.0005 | 0.0875 |
| cp-advanced-processing-board | 18.0114 | 18.0 | 1.0006 | 0.0652 |
| processing-unit | 8.0057 | 8.0 | 1.0007 | 0.0481 |
| bob-advanced-processing-unit | 2.0014 | 2.0 | 1.0007 | 0.0616 |
| bob-silicon-wafer | 75.6704 | 75.4 | 1.0036 | 0.0519 |
| bob-phenolic-board | 32.164 | 32.0 | 1.0051 | 0.3275 |
| carbon | 92.3293 | 91.85 | 1.0052 | 0.057 |
| bob-gold-plate | 80.4162 | 80.0 | 1.0052 | 0.0539 |
| bob-integrated-electronics | 67.6005 | 67.2 | 1.006 | 0.0502 |
| cp-processing-board | 32.1951 | 32.0 | 1.0061 | 0.0438 |
| bob-silver-plate | 54.8814 | 54.476190476190474 | 1.0074 | 0.0448 |
| bob-multi-layer-circuit-board | 18.1477 | 18.0 | 1.0082 | 0.0536 |
| bob-gilded-copper-cable | 24.21 | 24.0 | 1.0088 | 0.2372 |
| bob-processing-electronics | 14.5262 | 14.4 | 1.0088 | 0.0621 |
| bob-fibreglass-board | 25.226 | 25.0 | 1.009 | 0.2424 |
| iron-plate | 129.1367 | 127.972 | 1.0091 | 0.0434 |
| bob-superior-circuit-board | 32.3049 | 32.0 | 1.0095 | 0.0385 |
| bob-glass | 25.2503 | 25.0 | 1.01 | 0.0384 |
| bob-ferric-chloride-solution | 13.3949 | 13.2 | 1.0148 | 0.2629 |
| light-oil-cracking | 42.3259 | 41.678909090909094 | 1.0155 | 0.0416 |
| bob-petroleum-gas-sweetening | 71.558 | 70.26639572192514 | 1.0184 | 0.0521 |
| bob-sulfur-3 | 21.4673 | 21.07991871657754 | 1.0184 | 0.1171 |
| advanced-oil-processing | 23.7177 | 23.212962566844915 | 1.0217 | 0.0303 |
| bob-silicon-plate | 45.9096 | 44.9 | 1.0225 | 0.0479 |
| bob-titanium-plate | 16.3813 | 16.0 | 1.0238 | 0.0642 |
| bob-calcium-chloride | 124.9645 | 121.80000000000001 | 1.026 | 0.0367 |
| bob-limestone | 124.9708 | 121.80000000000001 | 1.026 | 0.0353 |
| bob-hydrogen-chloride | 141.3202 | 137.64000000000001 | 1.0267 | 0.0385 |
| void-bob-carbon-dioxide | 114.8477 | 111.51080213903741 | 1.0299 | 0.094 |
| bob-silicon-nitride | 14.8769 | 14.4 | 1.0331 | 0.0344 |
| sulfuric-acid | 22.8669 | 21.972 | 1.0407 | 0.0698 |
| bob-brine | 128.0001 | 121.86000000000001 | 1.0504 | 0.039 |
| bob-brine-electrolysis | 127.9986 | 121.86000000000001 | 1.0504 | 0.0023 |
| bob-salt | 128.0 | 121.86000000000001 | 1.0504 | 0.0 |
| bob-liquid-air | 2.4454 | 2.3125 | 1.0575 | 0.6375 |
| bob-nitrogen | 9.7816 | 9.25 | 1.0575 | 0.0444 |
| void-bob-hydrogen | 99.975 | 94.06983743315509 | 1.0628 | 0.0017 |
| bob-pure-water | 17.5078 | 16.39198374331551 | 1.0681 | 0.0722 |
| bob-silicon-powder | 15.4 | 14.4 | 1.0694 | 0.0 |
| void-steam | 123.9898 | 115.72000000000004 | 1.0715 | 0.0133 |
| bob-sodium-hydroxide-sink | 62.0044 | 57.860000000000014 | 1.0716 | 0.0111 |
| bob-water-electrolysis | 48.2084 | 42.65983743315508 | 1.1301 | 0.0438 |
| bob-module-case | 1.2 | 1.0 | 1.2 | 0.0 |
| steel-plate | 1.25 | 1.0 | 1.25 | 0.0 |
| sulfur | 3.5 | 2.2302032085561523 | 1.5694 | 0.0 |
| bob-nitric-acid | 0.9533 | 0.5 | 1.9067 | 0.4042 |
| bob-nitrogen-dioxide | 0.9534 | 0.5 | 1.9068 | 0.4292 |
| ammonia | 0.9535 | 0.5 | 1.9069 | 0.9278 |
| bob-nitric-oxide | 0.9535 | 0.5 | 1.9069 | 0.9125 |
| bob-hydrogen-peroxide | 2.447 | 1.25 | 1.9576 | 0.275 |
| item-bob-sodium-hydroxide-incineration | 2.2283 | None | None | 0.9694 |
| void-bob-chlorine | 4.2269 | None | None | 0.7324 |
| void-bob-hydrogen-sulfide | 0.0 | None | None | 1.0 |
| void-bob-oxygen | 0.8004 | None | None | 0.9083 |

| ore | drills | items/s per drill | working | output full |
|---|---|---|---|---|
| copper-ore | 30 | 27.36 | 0.529 | 0.471 |
| bob-quartz | 6 | 19.51 | 0.232 | 0.768 |
| bob-rutile-ore | 2 | 16.38 | 0.928 | 0.072 |
| bob-bauxite-ore | 4 | 15.94 | 0.508 | 0.492 |
| bob-tin-ore | 20 | 26.98 | 0.421 | 0.579 |
| iron-ore | 6 | 23.76 | 0.457 | 0.543 |
| bob-silver-ore | 2 | 27.44 | 0.254 | 0.746 |
| bob-gold-ore | 4 | 20.1 | 0.306 | 0.694 |
| stone | 6 | 20.83 | 0.439 | 0.561 |
| coal | 22 | 24.03 | 0.467 | 0.533 |

| machine type | idle share |
|---|---|
| bob-electric-chemical-mixing-furnace-2 | 0.0494 |
| bob-chemical-plant-4 | 0.0655 |
| bob-oil-refinery-4 | 0.0429 |
| bob-electrolyser-5 | 0.0365 |
| electric-incinerator | 0.9694 |
| bob-void-pump | 0.1352 |
| bob-assembling-machine-6 | 0.0491 |
| bob-electronics-machine-3 | 0.0602 |
| bob-air-pump-4 | 0.6375 |
| bob-distillery-5 | 0.0722 |
