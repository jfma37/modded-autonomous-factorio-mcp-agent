# Stage 2 whole-chain run

Gate: **FAILED**

- mean >= 0.995 /s: yes
- no 10-window block below 0.98: NO
- every recipe at or above need (0.5% tolerance): NO
- no machine in no_power: yes
- power below 2430 MW: yes

- windows run: 120, stopped early: None
- peak power 1751 MW of 2430
- warm-up: 11 min, reached 0.98: True
- mean 1.0047 /s, lowest window 0.917, lowest 10-block 0.948
- crude top-up to 300000 every 10 game s (deliberate cheat, state it in the thesis), 3930 spot resets in 786 calls
- mean crude 2878 /s
- mean power 1736 MW

| recipe | crafts/s | need | ratio | idle share |
|---|---|---|---|---|
| bob-carbon-dioxide-oil-processing | 5.0112 | 5.144598930481297 | 0.9741 | 0.1 |
| cp-advanced-processing-board | 17.9099 | 18.0 | 0.995 | 0.0675 |
| bob-sulfur-3 | 20.9863 | 21.07991871657754 | 0.9956 | 0.1452 |
| bob-resin-wood | 93.7617 | 93.8 | 0.9996 | 0.0761 |
| bob-phenolic-board | 31.9971 | 32.0 | 0.9999 | 0.3421 |
| bob-circuit-board | 64.0109 | 64.0 | 1.0002 | 0.0474 |
| cp-advanced-circuit-board | 64.0313 | 64.0 | 1.0005 | 0.0469 |
| bob-solder-alloy | 22.4907 | 22.473 | 1.0008 | 0.0616 |
| bob-tin-plate | 540.8255 | 540.3523809523809 | 1.0009 | 0.0469 |
| bob-solder | 61.8545 | 61.8 | 1.0009 | 0.088 |
| bob-synthetic-wood | 88.9847 | 88.9 | 1.001 | 0.0683 |
| bob-gilded-copper-cable | 24.0314 | 24.0 | 1.0013 | 0.2625 |
| bob-processing-electronics | 14.4188 | 14.4 | 1.0013 | 0.0638 |
| bob-basic-electronic-components | 91.0081 | 90.8 | 1.0023 | 0.0505 |
| bob-alumina | 64.1679 | 64.0 | 1.0026 | 0.0558 |
| cp-electronic-circuit-board | 104.2809 | 104.0 | 1.0027 | 0.0681 |
| bob-integrated-electronics | 67.3819 | 67.2 | 1.0027 | 0.0543 |
| bob-tinned-copper-cable | 274.9045 | 274.133 | 1.0028 | 0.0473 |
| bob-aluminium-plate | 32.0898 | 32.0 | 1.0028 | 0.0541 |
| copper-plate | 824.1885 | 821.7142857142857 | 1.003 | 0.0457 |
| bob-silicon-wafer | 75.6232 | 75.4 | 1.003 | 0.0523 |
| copper-cable | 669.503 | 667.2 | 1.0035 | 0.0507 |
| advanced-circuit | 32.1118 | 32.0 | 1.0035 | 0.0556 |
| bob-electronic-components | 124.4933 | 124.0 | 1.004 | 0.0451 |
| electronic-circuit | 104.4218 | 104.0 | 1.0041 | 0.0712 |
| bob-robot-brain-4 | 1.0046 | 1.0 | 1.0046 | 0.1646 |
| bob-gold-plate | 80.3706 | 80.0 | 1.0046 | 0.0538 |
| bob-wooden-board | 52.2511 | 52.0 | 1.0048 | 0.0696 |
| bob-advanced-processing-unit | 2.01 | 2.0 | 1.005 | 0.059 |
| ammonia | 0.5025 | 0.5 | 1.005 | 0.8972 |
| bob-nitric-oxide | 0.5025 | 0.5 | 1.005 | 0.8819 |
| bob-nitrogen-dioxide | 0.5025 | 0.5 | 1.005 | 0.7875 |
| bob-hydrogen-peroxide | 1.2562 | 1.25 | 1.005 | 0.6069 |
| bob-nitric-acid | 0.5025 | 0.5 | 1.005 | 0.7917 |
| bob-basic-circuit-board | 104.5923 | 104.0 | 1.0057 | 0.0669 |
| plastic-bar | 109.2214 | 108.6 | 1.0057 | 0.0847 |
| bob-multi-layer-circuit-board | 18.1163 | 18.0 | 1.0065 | 0.0569 |
| carbon | 92.4516 | 91.85 | 1.0065 | 0.0561 |
| bob-ferric-chloride-solution | 13.2942 | 13.2 | 1.0071 | 0.05 |
| bob-brine | 122.7499 | 121.86000000000001 | 1.0073 | 0.0963 |
| bob-brine-electrolysis | 122.7503 | 121.86000000000001 | 1.0073 | 0.0392 |
| bob-salt | 122.7497 | 121.86000000000001 | 1.0073 | 0.0411 |
| processing-unit | 8.0612 | 8.0 | 1.0076 | 0.0402 |
| bob-titanium-plate | 16.1222 | 16.0 | 1.0076 | 0.0778 |
| iron-plate | 129.0259 | 127.972 | 1.0082 | 0.044 |
| sulfuric-acid | 22.1933 | 21.972 | 1.0101 | 0.0887 |
| bob-hydrogen-chloride | 139.1324 | 137.64000000000001 | 1.0108 | 0.0172 |
| cp-processing-board | 32.3866 | 32.0 | 1.0121 | 0.0372 |
| bob-calcium-chloride | 123.4424 | 121.80000000000001 | 1.0135 | 0.0314 |
| bob-limestone | 123.4444 | 121.80000000000001 | 1.0135 | 0.0469 |
| bob-sodium-hydroxide-sink | 58.66 | 57.860000000000014 | 1.0138 | 0.1646 |
| void-steam | 117.3192 | 115.72000000000004 | 1.0138 | 0.0823 |
| light-oil-cracking | 42.3434 | 41.678909090909094 | 1.0159 | 0.0466 |
| bob-glass | 25.4095 | 25.0 | 1.0164 | 0.0322 |
| bob-fibreglass-board | 25.4099 | 25.0 | 1.0164 | 0.2094 |
| bob-silicon-plate | 45.6563 | 44.9 | 1.0168 | 0.054 |
| void-bob-carbon-dioxide | 113.4196 | 111.51080213903741 | 1.0171 | 0.0834 |
| bob-petroleum-gas-sweetening | 71.652 | 70.26639572192514 | 1.0197 | 0.0576 |
| bob-silver-plate | 55.5798 | 54.476190476190474 | 1.0203 | 0.033 |
| bob-superior-circuit-board | 32.7012 | 32.0 | 1.0219 | 0.0269 |
| bob-pure-water | 16.7647 | 16.39198374331551 | 1.0227 | 0.0308 |
| advanced-oil-processing | 23.7746 | 23.212962566844915 | 1.0242 | 0.0276 |
| void-bob-hydrogen | 97.4221 | 94.06983743315509 | 1.0356 | 0.0447 |
| bob-nitrogen | 9.6555 | 9.25 | 1.0438 | 0.0745 |
| bob-liquid-air | 2.4139 | 2.3125 | 1.0439 | 0.6153 |
| bob-silicon-nitride | 15.0469 | 14.4 | 1.0449 | 0.0238 |
| bob-water-electrolysis | 45.5 | 42.65983743315508 | 1.0666 | 0.0 |
| bob-silicon-powder | 15.3867 | 14.4 | 1.0685 | 0.0 |
| bob-module-case | 1.2 | 1.0 | 1.2 | 0.0 |
| steel-plate | 1.25 | 1.0 | 1.25 | 0.0 |
| sulfur | 3.2015 | 2.2302032085561523 | 1.4355 | 0.0847 |
| void-bob-chlorine | 0.0 | None | None | 1.0 |
| void-bob-hydrogen-sulfide | 0.9126 | None | None | 0.9671 |
| void-bob-oxygen | 1.3722 | None | None | 0.8986 |

| ore | drills | items/s per drill | working | output full |
|---|---|---|---|---|
| copper-ore | 30 | 27.47 | 0.538 | 0.462 |
| bob-quartz | 6 | 19.45 | 0.231 | 0.769 |
| bob-rutile-ore | 2 | 16.12 | 0.86 | 0.14 |
| bob-bauxite-ore | 4 | 16.03 | 0.483 | 0.517 |
| bob-tin-ore | 20 | 27.04 | 0.435 | 0.565 |
| iron-ore | 6 | 23.72 | 0.481 | 0.519 |
| bob-silver-ore | 2 | 27.79 | 0.278 | 0.722 |
| bob-gold-ore | 4 | 20.09 | 0.285 | 0.715 |
| stone | 6 | 20.57 | 0.396 | 0.604 |
| coal | 20 | 26.32 | 0.528 | 0.472 |

| machine type | idle share |
|---|---|
| bob-electric-chemical-mixing-furnace-2 | 0.0462 |
| bob-chemical-plant-4 | 0.0669 |
| bob-oil-refinery-4 | 0.0411 |
| bob-electrolyser-5 | 0.0433 |
| bob-void-pump | 0.1737 |
| bob-assembling-machine-6 | 0.0495 |
| bob-electronics-machine-3 | 0.0556 |
| bob-air-pump-4 | 0.6153 |
| bob-distillery-5 | 0.0308 |
