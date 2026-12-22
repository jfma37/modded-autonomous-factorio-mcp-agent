# Stage 2 whole-chain run

Gate: **FAILED**

- all 120 measurement windows completed: yes
- mean >= 0.995 /s: yes
- no 10-window block below 0.98: NO
- every recipe at or above need (0.5% tolerance): NO
- no machine in no_power: yes
- power below 2430 MW: yes

- measured windows: 120 of 120, stopped early: None
- peak power 1784 MW of 2430
- warm-up: 9 min, reached 0.98: True
- mean 1.0003 /s, lowest window 0.933, lowest 10-block 0.967
- crude top-up to 300000 every 10 game s (deliberate cheat, state it in the thesis), 3870 spot resets in 774 calls
- mean crude 2879 /s
- mean power 1746 MW

| recipe | crafts/s | need | ratio | idle share |
|---|---|---|---|---|
| bob-carbon-dioxide-oil-processing | 5.0532 | 5.144598930481297 | 0.9822 | 0.096 |
| cp-advanced-circuit-board | 63.3285 | 64.0 | 0.9895 | 0.0583 |
| bob-basic-circuit-board | 103.503 | 104.0 | 0.9952 | 0.0761 |
| bob-circuit-board | 63.6912 | 64.0 | 0.9952 | 0.0519 |
| bob-wooden-board | 51.752 | 52.0 | 0.9952 | 0.0788 |
| advanced-circuit | 31.8609 | 32.0 | 0.9957 | 0.0633 |
| bob-aluminium-plate | 31.8624 | 32.0 | 0.9957 | 0.0607 |
| bob-alumina | 63.7421 | 64.0 | 0.996 | 0.0633 |
| bob-basic-electronic-components | 90.5284 | 90.8 | 0.997 | 0.0585 |
| electronic-circuit | 103.7428 | 104.0 | 0.9975 | 0.0742 |
| cp-electronic-circuit-board | 103.742 | 104.0 | 0.9975 | 0.0736 |
| bob-solder-alloy | 22.4191 | 22.473 | 0.9976 | 0.0673 |
| bob-solder | 61.652 | 61.8 | 0.9976 | 0.0911 |
| bob-electronic-components | 123.8579 | 124.0 | 0.9989 | 0.0491 |
| bob-tin-plate | 539.8685 | 540.3523809523809 | 0.9991 | 0.049 |
| copper-plate | 821.2984 | 821.7142857142857 | 0.9995 | 0.0492 |
| bob-synthetic-wood | 88.8622 | 88.9 | 0.9996 | 0.0595 |
| copper-cable | 666.9907 | 667.2 | 0.9997 | 0.0531 |
| bob-robot-brain-4 | 1.0002 | 1.0 | 1.0002 | 0.1644 |
| processing-unit | 8.0041 | 8.0 | 1.0005 | 0.0471 |
| bob-resin-wood | 93.8477 | 93.8 | 1.0005 | 0.0755 |
| bob-advanced-processing-unit | 2.0011 | 2.0 | 1.0005 | 0.063 |
| cp-advanced-processing-board | 18.011 | 18.0 | 1.0006 | 0.0603 |
| plastic-bar | 108.7068 | 108.6 | 1.001 | 0.0865 |
| bob-tinned-copper-cable | 274.4611 | 274.133 | 1.0012 | 0.0497 |
| bob-phenolic-board | 32.1265 | 32.0 | 1.004 | 0.3322 |
| bob-silicon-wafer | 75.7333 | 75.4 | 1.0044 | 0.0507 |
| bob-gold-plate | 80.4108 | 80.0 | 1.0051 | 0.0537 |
| carbon | 92.3652 | 91.85 | 1.0056 | 0.0623 |
| bob-integrated-electronics | 67.6804 | 67.2 | 1.0071 | 0.0496 |
| cp-processing-board | 32.2585 | 32.0 | 1.0081 | 0.041 |
| bob-multi-layer-circuit-board | 18.1596 | 18.0 | 1.0089 | 0.056 |
| iron-plate | 129.1209 | 127.972 | 1.009 | 0.0435 |
| bob-gilded-copper-cable | 24.2181 | 24.0 | 1.0091 | 0.2538 |
| bob-processing-electronics | 14.5309 | 14.4 | 1.0091 | 0.0547 |
| bob-silver-plate | 55.0245 | 54.476190476190474 | 1.0101 | 0.0433 |
| bob-fibreglass-board | 25.2888 | 25.0 | 1.0116 | 0.2146 |
| bob-glass | 25.2913 | 25.0 | 1.0117 | 0.0363 |
| bob-superior-circuit-board | 32.4182 | 32.0 | 1.0131 | 0.0354 |
| light-oil-cracking | 42.3393 | 41.678909090909094 | 1.0158 | 0.0583 |
| bob-ferric-chloride-solution | 13.4459 | 13.2 | 1.0186 | 0.2582 |
| bob-petroleum-gas-sweetening | 71.5935 | 70.26639572192514 | 1.0189 | 0.0552 |
| bob-sulfur-3 | 21.478 | 21.07991871657754 | 1.0189 | 0.1411 |
| advanced-oil-processing | 23.7345 | 23.212962566844915 | 1.0225 | 0.0286 |
| bob-silicon-plate | 45.9587 | 44.9 | 1.0236 | 0.0386 |
| bob-titanium-plate | 16.38 | 16.0 | 1.0237 | 0.0637 |
| bob-limestone | 125.0563 | 121.80000000000001 | 1.0267 | 0.035 |
| bob-calcium-chloride | 125.0584 | 121.80000000000001 | 1.0268 | 0.0277 |
| bob-hydrogen-chloride | 141.4754 | 137.64000000000001 | 1.0279 | 0.0339 |
| void-bob-carbon-dioxide | 114.9528 | 111.51080213903741 | 1.0309 | 0.0959 |
| bob-silicon-nitride | 14.88 | 14.4 | 1.0333 | 0.034 |
| sulfuric-acid | 22.8773 | 21.972 | 1.0412 | 0.0661 |
| bob-brine | 127.9995 | 121.86000000000001 | 1.0504 | 0.023 |
| bob-brine-electrolysis | 127.9981 | 121.86000000000001 | 1.0504 | 0.0017 |
| bob-salt | 128.0 | 121.86000000000001 | 1.0504 | 0.0 |
| bob-liquid-air | 2.4468 | 2.3125 | 1.0581 | 0.7514 |
| bob-nitrogen | 9.7873 | 9.25 | 1.0581 | 0.062 |
| void-bob-hydrogen | 99.9684 | 94.06983743315509 | 1.0627 | 0.0019 |
| bob-pure-water | 17.5116 | 16.39198374331551 | 1.0683 | 0.0678 |
| bob-silicon-powder | 15.4 | 14.4 | 1.0694 | 0.0 |
| void-steam | 123.9955 | 115.72000000000004 | 1.0715 | 0.0117 |
| bob-sodium-hydroxide-sink | 62.0133 | 57.860000000000014 | 1.0718 | 0.0125 |
| bob-water-electrolysis | 48.257 | 42.65983743315508 | 1.1312 | 0.0498 |
| bob-module-case | 1.2 | 1.0 | 1.2 | 0.0 |
| steel-plate | 1.25 | 1.0 | 1.25 | 0.0 |
| sulfur | 3.5 | 2.2302032085561523 | 1.5694 | 0.0 |
| bob-nitrogen-dioxide | 0.9608 | 0.5 | 1.9217 | 0.9208 |
| bob-nitric-acid | 0.9608 | 0.5 | 1.9217 | 0.9208 |
| ammonia | 0.961 | 0.5 | 1.9219 | 0.925 |
| bob-nitric-oxide | 0.961 | 0.5 | 1.9219 | 0.3847 |
| bob-hydrogen-peroxide | 2.4656 | 1.25 | 1.9725 | 0.2958 |
| item-bob-sodium-hydroxide-incineration | 2.224 | None | None | 0.9697 |
| void-bob-chlorine | 4.1272 | None | None | 0.7199 |
| void-bob-hydrogen-sulfide | 0.0 | None | None | 1.0 |
| void-bob-oxygen | 0.7898 | None | None | 0.9681 |

| ore | drills | items/s per drill | working | output full |
|---|---|---|---|---|
| copper-ore | 30 | 27.38 | 0.558 | 0.442 |
| bob-quartz | 6 | 19.53 | 0.225 | 0.775 |
| bob-rutile-ore | 2 | 16.38 | 0.896 | 0.104 |
| bob-bauxite-ore | 4 | 15.94 | 0.443 | 0.557 |
| bob-tin-ore | 20 | 26.99 | 0.426 | 0.574 |
| iron-ore | 6 | 23.76 | 0.501 | 0.499 |
| bob-silver-ore | 2 | 27.51 | 0.24 | 0.76 |
| bob-gold-ore | 4 | 20.1 | 0.317 | 0.683 |
| stone | 6 | 20.84 | 0.401 | 0.599 |
| coal | 22 | 24.04 | 0.473 | 0.527 |

| machine type | idle share |
|---|---|
| bob-electric-chemical-mixing-furnace-2 | 0.049 |
| bob-chemical-plant-4 | 0.0665 |
| bob-oil-refinery-4 | 0.0411 |
| bob-electrolyser-5 | 0.0351 |
| electric-incinerator | 0.9697 |
| bob-void-pump | 0.1371 |
| bob-assembling-machine-6 | 0.0483 |
| bob-electronics-machine-3 | 0.0594 |
| bob-air-pump-4 | 0.7514 |
| bob-distillery-5 | 0.0678 |
