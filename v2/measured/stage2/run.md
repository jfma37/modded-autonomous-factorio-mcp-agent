# Stage 2 whole-chain run

Gate: **FAILED**

- mean >= 0.995 /s: NO
- no 10-window block below 0.98: NO
- every recipe at or above need (0.5% tolerance): NO
- no machine in no_power: yes
- power below 2430 MW: yes

- windows run: 120, stopped early: None
- peak power 1742 MW of 2430
- warm-up: 11 min, reached 0.98: True
- mean 0.9821 /s, lowest window 0.900, lowest 10-block 0.970
- crude top-up to 300000 every 10 game s (deliberate cheat, state it in the thesis), 3930 spot resets in 786 calls
- mean crude 2802 /s
- mean power 1702 MW

| recipe | crafts/s | need | ratio | idle share |
|---|---|---|---|---|
| bob-carbon-dioxide-oil-processing | 4.9966 | 5.144598930481297 | 0.9712 | 0.1092 |
| bob-phenolic-board | 31.1847 | 32.0 | 0.9745 | 0.3264 |
| bob-circuit-board | 62.3933 | 64.0 | 0.9749 | 0.0717 |
| cp-advanced-circuit-board | 62.4032 | 64.0 | 0.975 | 0.0711 |
| bob-alumina | 62.5639 | 64.0 | 0.9776 | 0.0799 |
| bob-aluminium-plate | 31.2835 | 32.0 | 0.9776 | 0.0772 |
| advanced-circuit | 31.299 | 32.0 | 0.9781 | 0.0797 |
| bob-resin-wood | 91.8087 | 93.8 | 0.9788 | 0.0984 |
| bob-synthetic-wood | 87.0447 | 88.9 | 0.9791 | 0.0792 |
| cp-electronic-circuit-board | 101.8554 | 104.0 | 0.9794 | 0.0921 |
| electronic-circuit | 101.8662 | 104.0 | 0.9795 | 0.0941 |
| bob-basic-electronic-components | 88.9635 | 90.8 | 0.9798 | 0.0746 |
| bob-solder-alloy | 22.0295 | 22.473 | 0.9803 | 0.0821 |
| bob-solder | 60.5824 | 61.8 | 0.9803 | 0.108 |
| bob-tin-plate | 529.8479 | 540.3523809523809 | 0.9806 | 0.0664 |
| bob-electronic-components | 121.7002 | 124.0 | 0.9815 | 0.0658 |
| bob-robot-brain-4 | 0.982 | 1.0 | 0.982 | 0.1817 |
| ammonia | 0.4911 | 0.5 | 0.9822 | 0.8722 |
| bob-nitric-oxide | 0.4911 | 0.5 | 0.9822 | 0.8542 |
| copper-cable | 655.4198 | 667.2 | 0.9823 | 0.0717 |
| processing-unit | 7.8584 | 8.0 | 0.9823 | 0.0661 |
| bob-hydrogen-peroxide | 1.2279 | 1.25 | 0.9823 | 0.6306 |
| bob-titanium-plate | 15.7185 | 16.0 | 0.9824 | 0.1037 |
| bob-advanced-processing-unit | 1.965 | 2.0 | 0.9825 | 0.0748 |
| bob-nitrogen-dioxide | 0.4912 | 0.5 | 0.9825 | 0.8833 |
| cp-advanced-processing-board | 17.6841 | 18.0 | 0.9825 | 0.0792 |
| bob-nitric-acid | 0.4913 | 0.5 | 0.9825 | 0.8403 |
| copper-plate | 807.4253 | 821.7142857142857 | 0.9826 | 0.0652 |
| bob-tinned-copper-cable | 269.3768 | 274.133 | 0.9827 | 0.0666 |
| bob-basic-circuit-board | 102.2193 | 104.0 | 0.9829 | 0.0872 |
| bob-wooden-board | 51.1239 | 52.0 | 0.9832 | 0.0921 |
| bob-gilded-copper-cable | 23.6001 | 24.0 | 0.9833 | 0.2691 |
| bob-processing-electronics | 14.1609 | 14.4 | 0.9834 | 0.0828 |
| plastic-bar | 106.8191 | 108.6 | 0.9836 | 0.0926 |
| bob-silicon-wafer | 74.1907 | 75.4 | 0.984 | 0.0706 |
| carbon | 90.5267 | 91.85 | 0.9856 | 0.0759 |
| bob-ferric-chloride-solution | 13.0117 | 13.2 | 0.9857 | 0.0717 |
| bob-integrated-electronics | 66.2701 | 67.2 | 0.9862 | 0.0697 |
| iron-plate | 126.3042 | 127.972 | 0.987 | 0.0642 |
| bob-gold-plate | 79.0032 | 80.0 | 0.9875 | 0.0698 |
| cp-processing-board | 31.6291 | 32.0 | 0.9884 | 0.0574 |
| light-oil-cracking | 41.2007 | 41.678909090909094 | 0.9885 | 0.0742 |
| bob-sulfur-3 | 20.862 | 21.07991871657754 | 0.9897 | 0.1472 |
| bob-petroleum-gas-sweetening | 69.5615 | 70.26639572192514 | 0.99 | 0.0865 |
| advanced-oil-processing | 23.0253 | 23.212962566844915 | 0.9919 | 0.0565 |
| bob-multi-layer-circuit-board | 17.865 | 18.0 | 0.9925 | 0.0696 |
| bob-brine-electrolysis | 121.0566 | 121.86000000000001 | 0.9934 | 0.0576 |
| bob-brine | 121.4189 | 121.86000000000001 | 0.9964 | 0.0931 |
| bob-hydrogen-chloride | 137.1944 | 137.64000000000001 | 0.9968 | 0.0382 |
| bob-calcium-chloride | 121.5355 | 121.80000000000001 | 0.9978 | 0.0439 |
| bob-limestone | 121.5532 | 121.80000000000001 | 0.998 | 0.0619 |
| bob-salt | 121.6592 | 121.86000000000001 | 0.9984 | 0.0493 |
| bob-glass | 24.9631 | 25.0 | 0.9985 | 0.0481 |
| bob-fibreglass-board | 24.9636 | 25.0 | 0.9985 | 0.2198 |
| sulfuric-acid | 21.9452 | 21.972 | 0.9988 | 0.1109 |
| bob-silver-plate | 54.4277 | 54.476190476190474 | 0.9991 | 0.054 |
| bob-superior-circuit-board | 31.9923 | 32.0 | 0.9998 | 0.048 |
| void-bob-carbon-dioxide | 111.5671 | 111.51080213903741 | 1.0005 | 0.1048 |
| bob-silicon-plate | 45.0472 | 44.9 | 1.0033 | 0.0621 |
| bob-sodium-hydroxide-sink | 58.5 | 57.860000000000014 | 1.0111 | 0.1667 |
| void-steam | 116.9988 | 115.72000000000004 | 1.0111 | 0.0451 |
| bob-pure-water | 16.633 | 16.39198374331551 | 1.0147 | 0.0428 |
| bob-liquid-air | 2.3641 | 2.3125 | 1.0223 | 0.4292 |
| bob-nitrogen | 9.4566 | 9.25 | 1.0223 | 0.113 |
| bob-silicon-nitride | 14.7273 | 14.4 | 1.0227 | 0.0528 |
| void-bob-hydrogen | 96.6214 | 94.06983743315509 | 1.0271 | 0.0552 |
| bob-silicon-powder | 15.2962 | 14.4 | 1.0622 | 0.0106 |
| bob-water-electrolysis | 45.5 | 42.65983743315508 | 1.0666 | 0.0 |
| bob-module-case | 1.2 | 1.0 | 1.2 | 0.0 |
| steel-plate | 1.25 | 1.0 | 1.25 | 0.0 |
| sulfur | 2.8181 | 2.2302032085561523 | 1.2636 | 0.1833 |
| void-bob-chlorine | 0.1071 | None | None | 0.9944 |
| void-bob-oxygen | 1.4659 | None | None | 0.8875 |

| ore | drills | items/s per drill | working | output full |
|---|---|---|---|---|
| copper-ore | 30 | 26.91 | 0.529 | 0.471 |
| bob-quartz | 6 | 19.18 | 0.208 | 0.792 |
| bob-rutile-ore | 2 | 15.72 | 0.907 | 0.093 |
| bob-bauxite-ore | 4 | 15.63 | 0.452 | 0.548 |
| bob-tin-ore | 20 | 26.49 | 0.417 | 0.583 |
| iron-ore | 6 | 23.22 | 0.477 | 0.523 |
| bob-silver-ore | 2 | 27.21 | 0.367 | 0.633 |
| bob-gold-ore | 4 | 19.75 | 0.275 | 0.725 |
| stone | 6 | 20.26 | 0.355 | 0.645 |
| coal | 20 | 25.81 | 0.517 | 0.483 |

| machine type | idle share |
|---|---|
| bob-electric-chemical-mixing-furnace-2 | 0.0658 |
| bob-chemical-plant-4 | 0.0828 |
| bob-oil-refinery-4 | 0.0663 |
| bob-electrolyser-5 | 0.0579 |
| bob-void-pump | 0.1386 |
| bob-assembling-machine-6 | 0.0675 |
| bob-electronics-machine-3 | 0.0763 |
| bob-air-pump-4 | 0.4292 |
| bob-distillery-5 | 0.0428 |
