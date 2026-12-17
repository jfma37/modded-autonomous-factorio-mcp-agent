# Start-up analysis, stage 2 balancers run 1 (read only, no game run)

Source: `run_warmup_windows.json` (windows 1-30, the warm-up) and `run.json` `windows` (windows 31-150, the 2 hour run), each window 60 game seconds, machine statuses sampled 6 times per window. Overall window k = minute k. Run 7 (`../run7`) for comparison: warm-up 11 windows then 120.

## Summary of the data

| minutes | balancers run 1: brains/s | MW | run 7: brains/s | MW |
|---|---|---|---|---|
| 1-10 | 0.278 | 644 | 0.853 | 1650 |
| 11-20 | 0.115 | 391 | 1.027 | 1731 |
| 21-30 | 0.417 | 930 | 1.025 | 1744 |
| 31-45 | 0.663 | 1268 | 0.996 | 1734 |
| 46-60 | 0.872 | 1590 | 0.970 | 1733 |
| 61-90 | 0.967 | 1712 | 1.011 | 1736 |
| 91-120 | 1.008 | 1738 | 1.007 | 1735 |
| 121-150 | 1.002 | 1732 | 1.009 | 1736 |

Brains per second and power for each of the first 30 windows, then the 12 recipes: cell = working% / item-or-fluid-short% / full-output% of the machine samples (machines per recipe in the header).

| min | brains/s | MW | titanium-plate (16) | silicon-plate (44) | silicon-wafer (114) | silicon-nitride (29) | electronic-components (114) | cp-adv-circ-board (84) | processing-unit (21) | hydrogen-chloride (42) | sulfuric-acid (7) | sulfur-3 (7) | CO2-oil (8) | gold-plate (68) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.50 | 1058 | 43/57/0 | 49/51/0 | 57/43/0 | 56/44/0 | 55/45/0 | 50/50/0 | 44/56/0 | 46/54/0 | 67/33/0 | 60/40/0 | 79/0/21 | 74/0/26 |
| 2 | 0.42 | 976 | 24/76/0 | 27/73/0 | 40/60/0 | 55/45/0 | 51/49/0 | 53/47/0 | 53/47/0 | 35/65/0 | 62/38/0 | 62/38/0 | 67/0/33 | 71/0/29 |
| 3 | 0.48 | 845 | 19/81/0 | 20/80/0 | 24/76/0 | 32/68/0 | 29/71/0 | 31/69/0 | 47/53/0 | 33/67/0 | 50/50/0 | 36/64/0 | 62/0/38 | 62/0/38 |
| 4 | 0.35 | 687 | 21/79/0 | 24/76/0 | 23/77/0 | 21/79/0 | 22/78/0 | 18/82/0 | 24/76/0 | 35/65/0 | 50/50/0 | 29/71/0 | 50/0/50 | 42/0/58 |
| 5 | 0.22 | 572 | 21/79/0 | 22/78/0 | 23/77/0 | 21/79/0 | 24/76/0 | 19/81/0 | 17/83/0 | 33/67/0 | 31/69/0 | 26/74/0 | 42/0/58 | 23/0/77 |
| 6 | 0.17 | 533 | 15/85/0 | 17/83/0 | 19/81/0 | 23/77/0 | 23/77/0 | 20/80/0 | 19/81/0 | 32/68/0 | 31/69/0 | 36/64/0 | 29/0/71 | 20/0/80 |
| 7 | 0.20 | 498 | 16/84/0 | 19/81/0 | 17/83/0 | 20/80/0 | 16/84/0 | 15/85/0 | 21/79/0 | 27/73/0 | 19/81/0 | 17/83/0 | 31/0/69 | 20/0/80 |
| 8 | 0.15 | 450 | 20/80/0 | 19/81/0 | 19/81/0 | 19/81/0 | 19/81/0 | 15/85/0 | 15/85/0 | 27/73/0 | 31/69/0 | 26/74/0 | 35/0/65 | 17/0/83 |
| 9 | 0.12 | 431 | 14/86/0 | 13/87/0 | 17/83/0 | 20/80/0 | 19/81/0 | 15/85/0 | 16/84/0 | 19/81/0 | 21/79/0 | 17/83/0 | 38/0/62 | 16/0/84 |
| 10 | 0.18 | 388 | 6/94/0 | 10/90/0 | 11/89/0 | 15/85/0 | 14/86/0 | 13/87/0 | 17/83/0 | 16/84/0 | 17/83/0 | 24/76/0 | 31/0/69 | 15/0/85 |
| 11 | 0.12 | 332 | 9/91/0 | 8/92/0 | 9/91/0 | 9/91/0 | 9/91/0 | 9/91/0 | 13/87/0 | 16/84/0 | 10/90/0 | 21/79/0 | 19/0/81 | 12/0/88 |
| 12 | 0.08 | 294 | 5/95/0 | 10/90/0 | 9/91/0 | 9/91/0 | 8/92/0 | 9/91/0 | 8/92/0 | 17/83/0 | 19/81/0 | 10/90/0 | 29/0/71 | 9/0/91 |
| 13 | 0.07 | 277 | 5/95/0 | 8/92/0 | 7/93/0 | 7/93/0 | 8/92/0 | 8/92/0 | 6/94/0 | 8/92/0 | 19/81/0 | 14/86/0 | 8/0/92 | 8/0/91 |
| 14 | 0.07 | 265 | 5/95/0 | 5/95/0 | 6/94/0 | 6/94/0 | 6/94/0 | 6/94/0 | 8/92/0 | 19/81/0 | 19/81/0 | 17/83/0 | 0/0/100 | 6/0/93 |
| 15 | 0.07 | 292 | 17/83/0 | 20/80/0 | 12/88/0 | 5/95/0 | 8/92/0 | 5/95/0 | 8/92/0 | 21/79/0 | 14/86/0 | 10/90/0 | 12/0/88 | 5/0/95 |
| 16 | 0.03 | 352 | 18/82/0 | 16/84/0 | 21/79/0 | 20/80/0 | 20/80/0 | 13/87/0 | 9/91/0 | 12/88/0 | 26/74/0 | 17/83/0 | 40/0/60 | 6/0/94 |
| 17 | 0.12 | 436 | 19/81/0 | 23/77/0 | 17/83/0 | 18/82/0 | 17/83/0 | 17/83/0 | 14/86/0 | 29/71/0 | 33/67/0 | 14/86/0 | 38/0/62 | 16/0/84 |
| 18 | 0.15 | 461 | 24/76/0 | 26/74/0 | 25/75/0 | 22/78/0 | 23/77/0 | 17/83/0 | 16/84/0 | 23/77/0 | 21/79/0 | 19/81/0 | 31/0/69 | 15/0/85 |
| 19 | 0.17 | 563 | 28/72/0 | 30/70/0 | 27/73/0 | 28/72/0 | 27/73/0 | 37/63/0 | 24/76/0 | 33/67/0 | 26/74/0 | 33/67/0 | 38/0/62 | 18/0/82 |
| 20 | 0.28 | 643 | 30/70/0 | 34/66/0 | 32/68/0 | 33/67/0 | 31/69/0 | 31/69/0 | 32/68/0 | 37/63/0 | 38/62/0 | 31/69/0 | 44/0/56 | 23/0/77 |
| 21 | 0.28 | 701 | 38/62/0 | 43/57/0 | 36/64/0 | 32/68/0 | 33/67/0 | 31/69/0 | 33/67/0 | 46/54/0 | 33/67/0 | 29/71/0 | 31/0/69 | 26/0/74 |
| 22 | 0.28 | 763 | 39/61/0 | 42/58/0 | 46/54/0 | 47/53/0 | 42/58/0 | 46/54/0 | 33/67/0 | 40/60/0 | 45/55/0 | 45/55/0 | 54/0/46 | 27/0/73 |
| 23 | 0.30 | 849 | 33/67/0 | 38/62/0 | 42/58/0 | 46/54/0 | 45/55/0 | 50/50/0 | 47/53/0 | 37/63/0 | 40/60/0 | 40/60/0 | 94/0/6 | 35/0/65 |
| 24 | 0.40 | 881 | 44/56/0 | 50/50/0 | 39/61/0 | 41/59/0 | 37/63/0 | 37/63/0 | 44/56/0 | 57/43/0 | 57/43/0 | 43/57/0 | 58/0/42 | 38/0/62 |
| 25 | 0.42 | 866 | 52/48/0 | 58/42/0 | 55/45/0 | 46/54/0 | 51/49/0 | 42/58/0 | 35/65/0 | 51/49/0 | 50/50/0 | 48/52/0 | 60/0/40 | 35/0/65 |
| 26 | 0.37 | 990 | 48/52/0 | 48/52/0 | 53/47/0 | 60/40/0 | 59/41/0 | 66/34/0 | 52/48/0 | 55/45/0 | 52/48/0 | 52/48/0 | 71/0/29 | 41/0/59 |
| 27 | 0.53 | 1047 | 50/50/0 | 55/45/0 | 53/47/0 | 55/45/0 | 51/49/0 | 48/52/0 | 63/37/0 | 60/40/0 | 52/48/0 | 40/60/0 | 71/0/29 | 51/0/49 |
| 28 | 0.52 | 1006 | 54/46/0 | 57/43/0 | 57/43/0 | 54/46/0 | 57/43/0 | 52/48/0 | 44/56/0 | 63/37/0 | 50/50/0 | 71/29/0 | 60/0/40 | 46/0/54 |
| 29 | 0.50 | 1081 | 56/44/0 | 63/37/0 | 61/39/0 | 58/42/0 | 59/41/0 | 65/35/0 | 59/41/0 | 64/36/0 | 62/38/0 | 64/36/0 | 27/0/73 | 50/0/50 |
| 30 | 0.57 | 1114 | 54/46/0 | 59/41/0 | 61/39/0 | 67/33/0 | 63/37/0 | 66/34/0 | 65/35/0 | 59/41/0 | 52/48/0 | 55/45/0 | 54/0/46 | 52/0/47 |

Same 12 recipes, run 7 (first 11 windows are its warm-up):

| min | brains/s | MW | titanium-plate | silicon-plate | silicon-wafer | silicon-nitride | electronic-components | cp-adv-circ-board | processing-unit | hydrogen-chloride | sulfuric-acid | sulfur-3 | CO2-oil | gold-plate |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.87 | 1690 | 100/0/0 | 97/3/0 | 92/2/6 | 97/3/0 | 89/0/11 | 93/7/0 | 78/22/0 | 100/0/0 | 81/19/0 | 88/12/0 | 100/0/0 | 91/0/9 |
| 2 | 0.88 | 1688 | 100/0/0 | 99/1/0 | 91/2/6 | 97/3/0 | 88/1/12 | 94/3/3 | 82/18/0 | 100/0/0 | 83/17/0 | 83/17/0 | 100/0/0 | 91/0/9 |
| 3 | 0.82 | 1680 | 100/0/0 | 98/2/0 | 90/2/8 | 95/5/0 | 87/1/13 | 85/0/15 | 80/20/0 | 100/0/0 | 86/14/0 | 83/17/0 | 100/0/0 | 92/0/8 |
| 4 | 0.85 | 1673 | 100/0/0 | 98/2/0 | 89/2/9 | 97/3/0 | 84/0/15 | 81/0/19 | 78/22/0 | 100/0/0 | 88/12/0 | 79/21/0 | 100/0/0 | 91/0/9 |
| 5 | 0.85 | 1660 | 100/0/0 | 98/2/0 | 88/2/10 | 98/2/0 | 80/1/19 | 81/0/19 | 83/17/0 | 100/0/0 | 83/17/0 | 79/21/0 | 100/0/0 | 91/0/9 |
| 6 | 0.85 | 1641 | 100/0/0 | 98/1/1 | 83/3/14 | 98/2/0 | 83/0/17 | 80/0/20 | 80/20/0 | 100/0/0 | 81/19/0 | 86/14/0 | 100/0/0 | 91/0/9 |
| 7 | 0.83 | 1622 | 100/0/0 | 94/0/6 | 84/0/16 | 97/3/0 | 81/1/18 | 81/0/19 | 79/21/0 | 100/0/0 | 88/12/0 | 90/10/0 | 100/0/0 | 91/0/9 |
| 8 | 0.83 | 1600 | 79/1/20 | 93/0/7 | 84/0/16 | 98/2/0 | 80/1/20 | 81/0/19 | 80/20/0 | 100/0/0 | 86/14/0 | 100/0/0 | 100/0/0 | 91/0/9 |
| 9 | 0.87 | 1605 | 80/0/20 | 92/0/8 | 87/0/13 | 97/3/0 | 86/0/14 | 80/0/20 | 84/16/0 | 100/0/0 | 88/12/0 | 83/17/0 | 100/0/0 | 92/0/8 |
| 10 | 0.88 | 1640 | 92/0/8 | 93/0/7 | 90/0/10 | 95/5/0 | 89/0/11 | 84/0/16 | 96/4/0 | 94/0/6 | 83/17/0 | 93/7/0 | 100/0/0 | 92/0/8 |
| 11 | 1.07 | 1673 | 92/1/7 | 92/0/7 | 92/0/8 | 96/4/0 | 92/0/8 | 88/0/11 | 98/2/0 | 94/0/6 | 83/17/0 | 90/10/0 | 100/0/0 | 96/0/4 |
| 12 | 1.00 | 1703 | 91/2/7 | 94/1/5 | 93/0/6 | 97/3/0 | 94/0/6 | 91/0/9 | 98/2/0 | 96/0/4 | 88/12/0 | 93/7/0 | 100/0/0 | 97/0/3 |

## Crafts per second of the 12 recipes as a share of their steady value (median of minutes 91-150), every 3rd minute of the first 45

| min | titanium-plate | silicon-plate | silicon-wafer | silicon-nitride | electronic-components | cp-adv-circ-board | processing-unit | hydrogen-chloride | sulfuric-acid | sulfur-3 | CO2-oil | gold-plate |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.51 | 0.53 | 0.58 | 0.57 | 0.57 | 0.52 | 0.49 | 0.49 | 0.63 | 0.61 | 0.85 | 0.79 |
| 4 | 0.23 | 0.25 | 0.23 | 0.24 | 0.23 | 0.21 | 0.28 | 0.34 | 0.46 | 0.41 | 0.57 | 0.46 |
| 7 | 0.18 | 0.19 | 0.18 | 0.19 | 0.18 | 0.17 | 0.20 | 0.29 | 0.30 | 0.25 | 0.40 | 0.20 |
| 10 | 0.09 | 0.09 | 0.12 | 0.16 | 0.15 | 0.14 | 0.17 | 0.15 | 0.26 | 0.20 | 0.36 | 0.16 |
| 13 | 0.06 | 0.06 | 0.08 | 0.10 | 0.09 | 0.08 | 0.08 | 0.11 | 0.19 | 0.14 | 0.13 | 0.08 |
| 16 | 0.18 | 0.19 | 0.22 | 0.19 | 0.20 | 0.13 | 0.08 | 0.16 | 0.23 | 0.22 | 0.36 | 0.06 |
| 19 | 0.30 | 0.32 | 0.30 | 0.28 | 0.28 | 0.38 | 0.23 | 0.30 | 0.34 | 0.29 | 0.42 | 0.18 |
| 22 | 0.45 | 0.47 | 0.48 | 0.45 | 0.44 | 0.47 | 0.35 | 0.42 | 0.43 | 0.41 | 0.56 | 0.29 |
| 25 | 0.58 | 0.61 | 0.57 | 0.48 | 0.51 | 0.41 | 0.37 | 0.54 | 0.50 | 0.50 | 0.69 | 0.38 |
| 28 | 0.56 | 0.60 | 0.59 | 0.59 | 0.59 | 0.54 | 0.48 | 0.61 | 0.60 | 0.59 | 0.74 | 0.49 |
| 31 | 0.58 | 0.62 | 0.61 | 0.64 | 0.63 | 0.61 | 0.68 | 0.64 | 0.66 | 0.63 | 0.60 | 0.60 |
| 34 | 0.61 | 0.65 | 0.63 | 0.67 | 0.66 | 0.65 | 0.68 | 0.67 | 0.69 | 0.67 | 0.57 | 0.60 |
| 37 | 0.64 | 0.68 | 0.68 | 0.70 | 0.69 | 0.68 | 0.73 | 0.68 | 0.72 | 0.71 | 0.70 | 0.64 |
| 40 | 0.71 | 0.75 | 0.74 | 0.75 | 0.74 | 0.81 | 0.68 | 0.77 | 0.74 | 0.73 | 0.82 | 0.66 |
| 43 | 0.77 | 0.81 | 0.82 | 0.85 | 0.83 | 0.89 | 0.79 | 0.80 | 0.81 | 0.82 | 0.85 | 0.73 |

Steady crafts/s (median min 91-150): titanium-plate 16.1, silicon-plate 45.7, silicon-wafer 75.7, silicon-nitride 14.8, electronic-components 123.8, cp-adv-circ-board 63.3, processing-unit 8.0, hydrogen-chloride 139.4, sulfuric-acid 22.9, sulfur-3 21.5, CO2-oil 4.8, gold-plate 80.3

## Fluids, feeds and ore belts

The sampler of this run has no per-feed-port data (the 98 ports) and no distributor output belts: the factory-style belt-end probes were never part of the stage 2 sampler. What exists: fill per fluid, ore belt fill per tile, drill status, and the petroleum gas probe at three fixed tiles.

| fluid | fill min 1-30 | mean 1-30 | min 91-150 | mean 91-150 |
|---|---|---|---|---|
| ammonia | 1.00 | 1.00 | 1.00 | 1.00 |
| bob-brine | 1.00 | 1.00 | 1.00 | 1.00 |
| bob-carbon-dioxide | 0.45 | 0.47 | 0.50 | 0.51 |
| bob-chlorine | 0.75 | 0.75 | 0.84 | 0.94 |
| bob-ferric-chloride-solution | 0.38 | 0.87 | 0.99 | 0.99 |
| bob-hydrogen | 0.35 | 0.35 | 0.37 | 0.37 |
| bob-hydrogen-chloride | 0.07 | 0.31 | 0.91 | 0.92 |
| bob-hydrogen-peroxide | 0.01 | 0.01 | 1.00 | 1.00 |
| bob-hydrogen-sulfide | 0.00 | 0.01 | 0.03 | 0.03 |
| bob-liquid-air | 0.99 | 1.00 | 0.99 | 1.00 |
| bob-nitric-acid | 0.24 | 0.51 | 1.00 | 1.00 |
| bob-nitric-oxide | 1.00 | 1.00 | 0.99 | 1.00 |
| bob-nitrogen | 1.00 | 1.00 | 1.00 | 1.00 |
| bob-nitrogen-dioxide | 1.00 | 1.00 | 1.00 | 1.00 |
| bob-oxygen | 0.91 | 0.91 | 0.91 | 0.91 |
| bob-pure-water | 0.97 | 0.98 | 0.96 | 0.96 |
| bob-sour-gas | 0.98 | 0.99 | 0.97 | 0.97 |
| crude-oil | 0.94 | 0.96 | 0.89 | 0.90 |
| heavy-oil | 0.08 | 0.42 | 0.99 | 0.99 |
| light-oil | 0.00 | 0.02 | 0.04 | 0.04 |
| petroleum-gas | 0.98 | 0.99 | 0.97 | 0.97 |
| steam | 0.94 | 0.96 | 0.94 | 0.94 |
| sulfuric-acid | 0.68 | 0.92 | 0.97 | 0.97 |
| water | 0.97 | 0.98 | 0.94 | 0.95 |

**Petroleum gas feed probe (547/549/551) read 0.0 in every window, in the whole run.** The sampler looks for a pipe at (272.5, 459.5), (288.5, 459.5) and (304.5, 459.5), the positions of run 7's layout. In `final_s2.json` (md5 e54c190f) there is no pipe at the first and third tile and a belt at the second, so the probe reads an empty tile: **an artefact, not a petroleum gas shortage** (plastic bar and the other petroleum gas recipes are not among the late recipes). The probe needs the new positions.

Ore drills: mean items per second per drill, first 30 windows against windows 91-150 (a drill is limited by the space on its belt, not by the ore), and the share of drills waiting for space:

| ore | min 1-30 | mean 1-30 | mean 91-150 |
|---|---|---|---|
| bob-bauxite-ore | 1.0 | 5.4 | 16.0 |
| bob-gold-ore | 1.1 | 6.2 | 20.1 |
| bob-quartz | 1.3 | 6.5 | 19.4 |
| bob-rutile-ore | 0.9 | 4.9 | 16.5 |
| bob-silver-ore | 2.2 | 11.5 | 27.3 |
| bob-tin-ore | 1.7 | 8.4 | 27.0 |
| coal | 3.5 | 9.6 | 26.3 |
| copper-ore | 1.6 | 8.8 | 27.4 |
| iron-ore | 2.3 | 8.4 | 23.7 |
| stone | 1.2 | 6.5 | 20.7 |

Drills waiting for space: windows 1-30 mean 84%, 91-150 mean 53%.

## (3) First minute each stage 2 recipe stays at 97% of its steady rate (4 windows in a row)

Steady = median over the last 60 windows of the run. Run 7 in the last column (its minute counting starts at its own warm-up).

| group | recipe | balancers run 1 | run 7 |
|---|---|---|---|
| chemistry | ammonia | 1 | 1 |
| chemistry | bob-ferric-chloride-solution | 1 | 1 |
| chemistry | bob-hydrogen-peroxide | 1 | 1 |
| chemistry | bob-module-case | 1 | 1 |
| chemistry | bob-nitric-acid | 1 | 1 |
| chemistry | bob-nitric-oxide | 1 | 1 |
| chemistry | bob-nitrogen-dioxide | 1 | 1 |
| chemistry | bob-water-electrolysis | 1 | 1 |
| chemistry | void-bob-oxygen | 1 | 31 |
| chemistry | bob-liquid-air | 50 | 1 |
| chemistry | bob-nitrogen | 50 | 1 |
| chemistry | cp-advanced-circuit-board | 50 | 13 |
| chemistry | bob-circuit-board | 51 | 1 |
| chemistry | bob-phenolic-board | 51 | 1 |
| chemistry | bob-silicon-nitride | 53 | 1 |
| chemistry | bob-silicon-powder | 53 | 1 |
| chemistry | bob-calcium-chloride | 54 | 1 |
| chemistry | bob-hydrogen-chloride | 54 | 1 |
| chemistry | bob-limestone | 54 | 1 |
| chemistry | void-bob-carbon-dioxide | 54 | 1 |
| chemistry | advanced-circuit | 58 | 11 |
| chemistry | bob-alumina | 59 | 1 |
| chemistry | bob-superior-circuit-board | 59 | 9 |
| chemistry | cp-processing-board | 61 | 10 |
| chemistry | void-bob-hydrogen | 61 | 11 |
| chemistry | processing-unit | 62 | 10 |
| chemistry | bob-brine-electrolysis | 63 | 1 |
| chemistry | bob-electronic-components | 63 | 12 |
| chemistry | bob-glass | 63 | 9 |
| chemistry | bob-resin-wood | 63 | 1 |
| chemistry | bob-sodium-hydroxide-sink | 63 | 10 |
| chemistry | bob-tinned-copper-cable | 63 | 12 |
| chemistry | carbon | 63 | 12 |
| chemistry | electronic-circuit | 63 | 10 |
| chemistry | void-steam | 63 | 7 |
| chemistry | bob-salt | 64 | 1 |
| chemistry | bob-silicon-wafer | 65 | 12 |
| chemistry | plastic-bar | 65 | 12 |
| chemistry | bob-basic-electronic-components | 66 | 13 |
| chemistry | sulfuric-acid | 66 | 7 |
| chemistry | bob-solder | 67 | 13 |
| chemistry | bob-solder-alloy | 67 | 13 |
| chemistry | bob-synthetic-wood | 67 | 1 |
| chemistry | copper-cable | 67 | 12 |
| chemistry | cp-electronic-circuit-board | 67 | 12 |
| chemistry | bob-basic-circuit-board | 69 | 12 |
| chemistry | bob-wooden-board | 69 | 17 |
| chemistry | bob-gilded-copper-cable | 79 | 1 |
| chemistry | bob-integrated-electronics | 79 | 11 |
| chemistry | bob-processing-electronics | 79 | 1 |
| chemistry | bob-advanced-processing-unit | 80 | 10 |
| chemistry | bob-multi-layer-circuit-board | 80 | 1 |
| chemistry | bob-robot-brain-4 | 80 | 11 |
| chemistry | cp-advanced-processing-board | 80 | 1 |
| chemistry | bob-fibreglass-board | 81 | 9 |
| chemistry | void-bob-chlorine | 115 | None |
| chemistry | void-bob-hydrogen-sulfide | None | 37 |
| oilfield / oil processing | sulfur | 1 | 1 |
| oilfield / oil processing | advanced-oil-processing | 66 | 14 |
| oilfield / oil processing | bob-petroleum-gas-sweetening | 66 | 12 |
| oilfield / oil processing | bob-sulfur-3 | 66 | 7 |
| oilfield / oil processing | bob-carbon-dioxide-oil-processing | 67 | 1 |
| oilfield / oil processing | light-oil-cracking | 67 | 11 |
| smelting | bob-silver-plate | 1 | 1 |
| smelting | steel-plate | 1 | 1 |
| smelting | bob-silicon-plate | 54 | 1 |
| smelting | bob-aluminium-plate | 59 | 1 |
| smelting | bob-titanium-plate | 61 | 1 |
| smelting | bob-tin-plate | 64 | 14 |
| smelting | iron-plate | 64 | 11 |
| smelting | copper-plate | 69 | 13 |
| smelting | bob-gold-plate | 80 | 11 |
| waterworks | bob-pure-water | 61 | 1 |
| waterworks | bob-brine | 63 | 1 |

Group view (minute by which 90% of the group's recipes are steady, balancers run 1 / run 7):

- chemistry: 57 recipes, 90% steady by minute 80 / 13
- oilfield / oil processing: 6 recipes, 90% steady by minute 67 / 12
- smelting: 9 recipes, 90% steady by minute 69 / 13
- waterworks: 2 recipes, 90% steady by minute 61 / 1
- ore fields (total items/s from all drills): steady by minute 63 / 12
- waterworks (water used /s): steady by minute 64 / 10
- oilfield (crude /s): steady by minute 67 / 11

## (4) Producer output-blocked while its consumer is starved (proxy for a distribution or lane limit)

The stage 2 sampler has no distributor data, so this uses recipes: a consumer with more than 30% shortage samples in a window whose item producer had more than 30% full-output samples in the same window. Windows 1-60.

| producer | consumer | item | first window | windows flagged (of 60) |
|---|---|---|---|---|
| electronic-circuit | bob-advanced-processing-unit | electronic-circuit | 1 | 40 |
| bob-solder | bob-robot-brain-4 | bob-solder | 1 | 40 |
| carbon | bob-titanium-plate | carbon | 1 | 40 |
| bob-solder | cp-advanced-processing-board | bob-solder | 1 | 40 |
| plastic-bar | bob-electronic-components | plastic-bar | 1 | 39 |
| bob-tinned-copper-cable | bob-electronic-components | bob-tinned-copper-cable | 1 | 39 |
| carbon | bob-silicon-plate | carbon | 1 | 39 |
| electronic-circuit | advanced-circuit | electronic-circuit | 1 | 38 |
| copper-cable | advanced-circuit | copper-cable | 1 | 38 |
| bob-aluminium-plate | advanced-circuit | bob-aluminium-plate | 1 | 38 |
| bob-basic-electronic-components | cp-advanced-processing-board | bob-basic-electronic-components | 1 | 38 |
| bob-limestone | bob-calcium-chloride | bob-limestone | 1 | 37 |
| plastic-bar | bob-integrated-electronics | plastic-bar | 1 | 37 |
| bob-tinned-copper-cable | bob-integrated-electronics | bob-tinned-copper-cable | 1 | 37 |
| bob-circuit-board | cp-advanced-circuit-board | bob-circuit-board | 1 | 37 |
| bob-basic-electronic-components | cp-advanced-circuit-board | bob-basic-electronic-components | 1 | 37 |
| bob-solder | cp-advanced-circuit-board | bob-solder | 1 | 37 |
| iron-plate | sulfuric-acid | iron-plate | 1 | 37 |
| bob-gilded-copper-cable | bob-processing-electronics | bob-gilded-copper-cable | 1 | 32 |
| bob-brine-electrolysis | bob-sodium-hydroxide-sink | bob-sodium-hydroxide | 1 | 26 |
| bob-basic-electronic-components | cp-processing-board | bob-basic-electronic-components | 1 | 25 |
| bob-solder | cp-processing-board | bob-solder | 1 | 25 |
| bob-gold-plate | bob-advanced-processing-unit | bob-gold-plate | 3 | 40 |
| bob-multi-layer-circuit-board | cp-advanced-processing-board | bob-multi-layer-circuit-board | 4 | 38 |
| bob-synthetic-wood | bob-resin-wood | wood | 4 | 4 |

Which of these pass through a balancer is not in the data; that needs the server (belt-end probes on the stage 2 distributors).
