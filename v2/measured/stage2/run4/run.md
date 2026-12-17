# Stage 2 whole-chain run

Gate: **FAILED**

- mean >= 0.995 /s: NO
- no 10-window block below 0.98: NO
- every recipe at or above need (0.5% tolerance): NO
- no machine in no_power: yes
- power below 2430 MW: yes

- windows run: 120, stopped early: None
- peak power 1672 MW of 2430
- warm-up: 7 min, reached 0.98: True
- mean 0.9428 /s, lowest window 0.800, lowest 10-block 0.873
- crude top-up to 300000 every 10 game s (deliberate cheat, state it in the thesis), 3810 spot resets in 762 calls
- mean crude 2723 /s
- mean power 1650 MW

| recipe | crafts/s | need | ratio | idle share |
|---|---|---|---|---|
| bob-carbon-dioxide-oil-processing | 4.6903 | 5.144598930481297 | 0.9117 | 0.1618 |
| bob-alumina | 58.9426 | 64.0 | 0.921 | 0.1332 |
| bob-aluminium-plate | 29.4722 | 32.0 | 0.921 | 0.1305 |
| bob-circuit-board | 59.8969 | 64.0 | 0.9359 | 0.1087 |
| cp-advanced-circuit-board | 59.8962 | 64.0 | 0.9359 | 0.1087 |
| advanced-circuit | 29.9805 | 32.0 | 0.9369 | 0.1182 |
| bob-phenolic-board | 29.9818 | 32.0 | 0.9369 | 0.3662 |
| cp-electronic-circuit-board | 97.6827 | 104.0 | 0.9393 | 0.1318 |
| electronic-circuit | 97.693 | 104.0 | 0.9394 | 0.1205 |
| bob-basic-electronic-components | 85.4902 | 90.8 | 0.9415 | 0.1098 |
| processing-unit | 7.5329 | 8.0 | 0.9416 | 0.1028 |
| bob-basic-circuit-board | 98.0139 | 104.0 | 0.9424 | 0.1279 |
| bob-wooden-board | 49.0077 | 52.0 | 0.9425 | 0.1244 |
| bob-robot-brain-4 | 0.9428 | 1.0 | 0.9428 | 0.215 |
| bob-resin-wood | 88.4611 | 93.8 | 0.9431 | 0.1295 |
| bob-advanced-processing-unit | 1.8862 | 2.0 | 0.9431 | 0.1163 |
| ammonia | 0.4715 | 0.5 | 0.9431 | 0.8306 |
| bob-nitric-oxide | 0.4715 | 0.5 | 0.9431 | 0.8583 |
| bob-nitrogen-dioxide | 0.4715 | 0.5 | 0.9431 | 0.85 |
| bob-hydrogen-peroxide | 1.1789 | 1.25 | 0.9431 | 0.65 |
| bob-nitric-acid | 0.4715 | 0.5 | 0.9431 | 0.8431 |
| bob-synthetic-wood | 83.9045 | 88.9 | 0.9438 | 0.1164 |
| bob-titanium-plate | 15.1078 | 16.0 | 0.9442 | 0.1398 |
| bob-solder-alloy | 21.2192 | 22.473 | 0.9442 | 0.1148 |
| bob-solder | 58.3553 | 61.8 | 0.9443 | 0.1458 |
| bob-tin-plate | 510.4906 | 540.3523809523809 | 0.9447 | 0.1008 |
| bob-electronic-components | 117.1511 | 124.0 | 0.9448 | 0.1005 |
| copper-cable | 630.9134 | 667.2 | 0.9456 | 0.1038 |
| copper-plate | 777.4512 | 821.7142857142857 | 0.9461 | 0.1 |
| bob-tinned-copper-cable | 259.7287 | 274.133 | 0.9475 | 0.0981 |
| cp-processing-board | 30.4062 | 32.0 | 0.9502 | 0.0953 |
| carbon | 87.3046 | 91.85 | 0.9505 | 0.1089 |
| bob-ferric-chloride-solution | 12.5536 | 13.2 | 0.951 | 0.1011 |
| plastic-bar | 103.2863 | 108.6 | 0.9511 | 0.1317 |
| bob-silicon-wafer | 71.742 | 75.4 | 0.9515 | 0.0981 |
| iron-plate | 121.7629 | 127.972 | 0.9515 | 0.0981 |
| bob-processing-electronics | 13.7334 | 14.4 | 0.9537 | 0.1115 |
| cp-advanced-processing-board | 17.1681 | 18.0 | 0.9538 | 0.1057 |
| bob-gilded-copper-cable | 22.8903 | 24.0 | 0.9538 | 0.2882 |
| bob-integrated-electronics | 64.1964 | 67.2 | 0.9553 | 0.0988 |
| bob-gold-plate | 76.4756 | 80.0 | 0.9559 | 0.1004 |
| light-oil-cracking | 40.072 | 41.678909090909094 | 0.9614 | 0.1028 |
| bob-superior-circuit-board | 30.8362 | 32.0 | 0.9636 | 0.0823 |
| bob-brine | 117.4452 | 121.86000000000001 | 0.9638 | 0.1214 |
| bob-brine-electrolysis | 117.445 | 121.86000000000001 | 0.9638 | 0.0853 |
| bob-salt | 117.4472 | 121.86000000000001 | 0.9638 | 0.0836 |
| bob-silver-plate | 52.5466 | 54.476190476190474 | 0.9646 | 0.0866 |
| bob-fibreglass-board | 24.1312 | 25.0 | 0.9652 | 0.2542 |
| bob-glass | 24.1403 | 25.0 | 0.9656 | 0.0799 |
| bob-petroleum-gas-sweetening | 67.8631 | 70.26639572192514 | 0.9658 | 0.101 |
| bob-sulfur-3 | 20.3746 | 21.07991871657754 | 0.9665 | 0.1571 |
| bob-multi-layer-circuit-board | 17.402 | 18.0 | 0.9668 | 0.0931 |
| advanced-oil-processing | 22.5454 | 23.212962566844915 | 0.9712 | 0.0777 |
| bob-hydrogen-chloride | 133.7021 | 137.64000000000001 | 0.9714 | 0.0478 |
| bob-calcium-chloride | 118.3529 | 121.80000000000001 | 0.9717 | 0.0457 |
| bob-limestone | 118.3708 | 121.80000000000001 | 0.9718 | 0.0861 |
| void-bob-carbon-dioxide | 108.9946 | 111.51080213903741 | 0.9774 | 0.1247 |
| bob-silicon-plate | 43.9997 | 44.9 | 0.9799 | 0.0844 |
| sulfuric-acid | 21.6188 | 21.972 | 0.9839 | 0.128 |
| bob-pure-water | 16.238 | 16.39198374331551 | 0.9906 | 0.0637 |
| void-bob-hydrogen | 95.0381 | 94.06983743315509 | 1.0103 | 0.0804 |
| bob-sodium-hydroxide-sink | 58.5 | 57.860000000000014 | 1.0111 | 0.3333 |
| void-steam | 117.0003 | 115.72000000000004 | 1.0111 | 0.0454 |
| bob-liquid-air | 2.3453 | 2.3125 | 1.0142 | 0.7083 |
| bob-nitrogen | 9.3814 | 9.25 | 1.0142 | 0.0954 |
| bob-silicon-nitride | 14.6225 | 14.4 | 1.0155 | 0.0547 |
| bob-silicon-powder | 15.3144 | 14.4 | 1.0635 | 0.0083 |
| bob-water-electrolysis | 45.5 | 42.65983743315508 | 1.0666 | 0.0 |
| bob-module-case | 1.2 | 1.0 | 1.2 | 0.0 |
| steel-plate | 1.25 | 1.0 | 1.25 | 0.0 |
| sulfur | 3.1066 | 2.2302032085561523 | 1.393 | 0.1208 |
| void-bob-chlorine | 0.0 | None | None | 1.0 |
| void-bob-oxygen | 2.0182 | None | None | 0.8542 |

| ore | drills | items/s per drill | working | output full |
|---|---|---|---|---|
| copper-ore | 24 | 32.39 | 0.633 | 0.367 |
| bob-quartz | 4 | 28.04 | 0.336 | 0.664 |
| bob-rutile-ore | 2 | 15.11 | 0.821 | 0.179 |
| bob-bauxite-ore | 2 | 29.47 | 0.867 | 0.133 |
| bob-tin-ore | 16 | 31.91 | 0.496 | 0.504 |
| iron-ore | 4 | 33.58 | 0.661 | 0.339 |
| bob-silver-ore | 2 | 26.27 | 0.297 | 0.703 |
| bob-gold-ore | 4 | 19.12 | 0.263 | 0.737 |
| stone | 4 | 29.59 | 0.604 | 0.396 |
| coal | 16 | 31.25 | 0.611 | 0.389 |

| machine type | idle share |
|---|---|
| bob-electric-chemical-mixing-furnace-2 | 0.0998 |
| bob-chemical-plant-4 | 0.1044 |
| bob-oil-refinery-4 | 0.0933 |
| bob-electrolyser-5 | 0.0854 |
| bob-void-pump | 0.1506 |
| bob-assembling-machine-6 | 0.0917 |
| bob-electronics-machine-3 | 0.1105 |
| bob-air-pump-4 | 0.7083 |
| bob-distillery-5 | 0.0637 |
