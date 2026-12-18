# Stage 2 whole-chain run

Gate: **FAILED**

- mean >= 0.995 /s: NO
- no 10-window block below 0.98: NO
- every recipe at or above need (0.5% tolerance): NO
- no machine in no_power: yes
- power below 2430 MW: yes

- windows run: 120, stopped early: None
- peak power 1750 MW of 2430
- warm-up: 5 min, reached 0.98: True
- mean 0.9636 /s, lowest window 0.767, lowest 10-block 0.810
- crude top-up to 300000 every 10 game s (deliberate cheat, state it in the thesis), 3750 spot resets in 750 calls
- mean crude 2780 /s
- mean power 1693 MW

| recipe | crafts/s | need | ratio | idle share |
|---|---|---|---|---|
| bob-carbon-dioxide-oil-processing | 4.8018 | 5.144598930481297 | 0.9334 | 0.1398 |
| bob-basic-circuit-board | 99.2027 | 104.0 | 0.9539 | 0.1134 |
| bob-wooden-board | 49.605 | 52.0 | 0.9539 | 0.1173 |
| cp-electronic-circuit-board | 99.5381 | 104.0 | 0.9571 | 0.1122 |
| bob-basic-electronic-components | 87.2336 | 90.8 | 0.9607 | 0.0846 |
| bob-solder-alloy | 21.6151 | 22.473 | 0.9618 | 0.0979 |
| bob-solder | 59.4474 | 61.8 | 0.9619 | 0.1225 |
| bob-synthetic-wood | 85.6028 | 88.9 | 0.9629 | 0.0896 |
| electronic-circuit | 100.165 | 104.0 | 0.9631 | 0.1028 |
| copper-cable | 642.6449 | 667.2 | 0.9632 | 0.0858 |
| bob-robot-brain-4 | 0.9633 | 1.0 | 0.9633 | 0.1965 |
| bob-advanced-processing-unit | 1.9271 | 2.0 | 0.9635 | 0.0924 |
| bob-tin-plate | 520.6633 | 540.3523809523809 | 0.9636 | 0.0824 |
| copper-plate | 791.8796 | 821.7142857142857 | 0.9637 | 0.0832 |
| cp-advanced-circuit-board | 61.6831 | 64.0 | 0.9638 | 0.0826 |
| processing-unit | 7.7129 | 8.0 | 0.9641 | 0.081 |
| advanced-circuit | 30.8669 | 32.0 | 0.9646 | 0.0927 |
| cp-advanced-processing-board | 17.3652 | 18.0 | 0.9647 | 0.0973 |
| bob-resin-wood | 90.5275 | 93.8 | 0.9651 | 0.1103 |
| bob-tinned-copper-cable | 264.7472 | 274.133 | 0.9658 | 0.0799 |
| bob-electronic-components | 119.7635 | 124.0 | 0.9658 | 0.0803 |
| bob-circuit-board | 61.8348 | 64.0 | 0.9662 | 0.0796 |
| bob-alumina | 61.8377 | 64.0 | 0.9662 | 0.0894 |
| bob-aluminium-plate | 30.9207 | 32.0 | 0.9663 | 0.0884 |
| plastic-bar | 104.9884 | 108.6 | 0.9667 | 0.1199 |
| bob-phenolic-board | 30.9818 | 32.0 | 0.9682 | 0.3574 |
| bob-silicon-wafer | 73.0141 | 75.4 | 0.9684 | 0.085 |
| cp-processing-board | 31.006 | 32.0 | 0.9689 | 0.0786 |
| bob-integrated-electronics | 65.1186 | 67.2 | 0.969 | 0.0845 |
| bob-gold-plate | 77.5816 | 80.0 | 0.9698 | 0.0868 |
| carbon | 89.2198 | 91.85 | 0.9714 | 0.0899 |
| bob-sulfur-3 | 20.4885 | 21.07991871657754 | 0.9719 | 0.1438 |
| bob-gilded-copper-cable | 23.3404 | 24.0 | 0.9725 | 0.2726 |
| bob-processing-electronics | 14.005 | 14.4 | 0.9726 | 0.0916 |
| iron-plate | 124.4843 | 127.972 | 0.9727 | 0.0778 |
| bob-multi-layer-circuit-board | 17.6437 | 18.0 | 0.9802 | 0.0788 |
| bob-silver-plate | 53.411 | 54.476190476190474 | 0.9804 | 0.0714 |
| light-oil-cracking | 40.9025 | 41.678909090909094 | 0.9814 | 0.081 |
| bob-glass | 24.5363 | 25.0 | 0.9815 | 0.0649 |
| bob-fibreglass-board | 24.5667 | 25.0 | 0.9827 | 0.2312 |
| bob-superior-circuit-board | 31.4931 | 32.0 | 0.9842 | 0.0625 |
| bob-petroleum-gas-sweetening | 69.2601 | 70.26639572192514 | 0.9857 | 0.0824 |
| bob-titanium-plate | 15.7868 | 16.0 | 0.9867 | 0.1028 |
| advanced-oil-processing | 23.0005 | 23.212962566844915 | 0.9908 | 0.0588 |
| bob-silicon-plate | 44.5258 | 44.9 | 0.9917 | 0.0668 |
| bob-calcium-chloride | 120.9338 | 121.80000000000001 | 0.9929 | 0.0699 |
| bob-limestone | 120.9541 | 121.80000000000001 | 0.9931 | 0.0665 |
| sulfuric-acid | 21.8762 | 21.972 | 0.9956 | 0.1177 |
| void-bob-carbon-dioxide | 111.366 | 111.51080213903741 | 0.9987 | 0.1358 |
| bob-hydrogen-chloride | 137.5689 | 137.64000000000001 | 0.9995 | 0.0591 |
| void-steam | 115.6746 | 115.72000000000004 | 0.9996 | 0.0932 |
| bob-sodium-hydroxide-sink | 57.9374 | 57.860000000000014 | 1.0013 | 0.0903 |
| bob-silicon-nitride | 14.702 | 14.4 | 1.021 | 0.0511 |
| bob-ferric-chloride-solution | 13.6769 | 13.2 | 1.0361 | 0.0228 |
| void-bob-hydrogen | 97.8211 | 94.06983743315509 | 1.0399 | 0.0573 |
| bob-liquid-air | 2.4219 | 2.3125 | 1.0473 | 0.5875 |
| bob-nitrogen | 9.6875 | 9.25 | 1.0473 | 0.0542 |
| bob-brine-electrolysis | 127.8201 | 121.86000000000001 | 1.0489 | 0.0042 |
| bob-brine | 128.0003 | 121.86000000000001 | 1.0504 | 0.0411 |
| bob-salt | 128.0 | 121.86000000000001 | 1.0504 | 0.0 |
| bob-pure-water | 17.2312 | 16.39198374331551 | 1.0512 | 0.0085 |
| bob-silicon-powder | 15.2798 | 14.4 | 1.0611 | 0.0079 |
| bob-water-electrolysis | 45.5 | 42.65983743315508 | 1.0666 | 0.0 |
| bob-module-case | 1.2 | 1.0 | 1.2 | 0.0 |
| steel-plate | 1.25 | 1.0 | 1.25 | 0.0 |
| sulfur | 3.4754 | 2.2302032085561523 | 1.5583 | 0.0028 |
| bob-nitrogen-dioxide | 0.9791 | 0.5 | 1.9581 | 0.4111 |
| bob-nitric-acid | 0.9791 | 0.5 | 1.9581 | 0.3861 |
| ammonia | 0.9792 | 0.5 | 1.9583 | 0.9403 |
| bob-nitric-oxide | 0.9792 | 0.5 | 1.9583 | 0.9194 |
| bob-hydrogen-peroxide | 2.5111 | 1.25 | 2.0089 | 0.2694 |
| item-bob-sodium-hydroxide-incineration | 8.1118 | None | None | 0.8935 |
| void-bob-chlorine | 7.7291 | None | None | 0.4861 |
| void-bob-hydrogen-sulfide | 0.5786 | None | None | 0.9847 |
| void-bob-oxygen | 0.3119 | None | None | 1.0 |

| ore | drills | items/s per drill | working | output full |
|---|---|---|---|---|
| copper-ore | 30 | 26.4 | 0.528 | 0.472 |
| bob-quartz | 6 | 18.93 | 0.224 | 0.776 |
| bob-rutile-ore | 2 | 15.79 | 0.848 | 0.152 |
| bob-bauxite-ore | 4 | 15.46 | 0.451 | 0.549 |
| bob-tin-ore | 20 | 26.04 | 0.384 | 0.616 |
| iron-ore | 6 | 23.03 | 0.428 | 0.572 |
| bob-silver-ore | 2 | 26.7 | 0.319 | 0.681 |
| bob-gold-ore | 4 | 19.4 | 0.28 | 0.72 |
| stone | 6 | 20.16 | 0.349 | 0.651 |
| coal | 20 | 25.63 | 0.509 | 0.491 |

| machine type | idle share |
|---|---|
| bob-electric-chemical-mixing-furnace-2 | 0.0814 |
| bob-chemical-plant-4 | 0.0839 |
| bob-oil-refinery-4 | 0.0739 |
| bob-electrolyser-5 | 0.0439 |
| electric-incinerator | 0.8935 |
| bob-void-pump | 0.1814 |
| bob-assembling-machine-6 | 0.0792 |
| bob-electronics-machine-3 | 0.0899 |
| bob-air-pump-4 | 0.5875 |
| bob-distillery-5 | 0.0085 |
