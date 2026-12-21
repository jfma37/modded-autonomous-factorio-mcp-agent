# Could I build the whole factory by myself? Completion at 0.2/s and at 1.0/s robot brain 4

Information only: nothing was built for this assessment. Figures come from a census of every entity in factorio-testworld on 2026-12-11, the status of every machine sampled 8 times, the measurement of the component area over 1327 game seconds, Joseph's three blueprint books and resource blueprints, the Factory Planner plan in `data/factory planner tesi 1persec.txt` and the copies table in `analysis/upstream-analysis.md`. The scripts are in `agent/phase1/assessment/` (`census.lua`, `statall.lua`, `assess.py`, `report.py`).

## Summary

| | 0.2/s (one module, built) | 1.0/s (five modules) |
|---|---|---|
| Blocks (blueprint copies and extraction arrays) | 79 of 79 = **100%** | 79 of 289 = **27%** |
| Production machines (furnaces, plants, assemblers, refineries, electrolysers) | 964 built for 960 in the design = **100%** (4 more than the book: 3 tinned cable, 1 robot brain 4) | 964 of 4004 = **24%** |
| Extraction machines (drills, offshore pumps, pumpjacks) | 1048 of 1048 = **100%** | 1048 of 1328 = **79%** |
| Input connections (one per input of each blueprint copy) | 151 of 151 = **100%**, no infinity source left | 151 of 648 = **23%** |
| Robot brain 4 measured | 0.21/s = **105%** of 0.2 (window of 1327 game s) | 0.21/s = 21% of 1.0 |
| Entities | 63,857 in the world | about 280,000 (blueprints alone: 31,139 upstream + 29,650 components, plus extraction and connections) |
| Could I build it by myself? | **Yes, from Joseph's blueprints: about 95% of the work needs nobody** (see part c) | **About 90% of the remaining work** (see part c) |

Machine counts are for the blueprint copies as designed. At 0.2/s each upstream blueprint is needed 0.02 to 1.00 times (column "copies"), so one copy of each is enough; the exact need is 438 machines of the 678 upstream machines built. At 1.0/s each upstream blueprint is needed ceil(5 x copies) times: 142 copies instead of 40, a real multiplier of 3.55 for the upstream and 5 for the components.

## (a) The factory at 0.2/s

Every block of the plan is built and connected: 40 upstream blueprints (12 smelting, 28 chemicals), the 26 component blueprints, 11 ore arrays, the water array and the crude oil array. Ores come from Editor Extensions infinite patches with 72 drills per array; every intermediate travels on real belts and pipes; the 8 infinity pipes, 3 infinity chests and 2 void chests still in the world are all drains for surplus by-products (oxygen, carbon dioxide, petroleum gas, hydrogen sulfide, nitrogen, sodium hydroxide, ammonium chloride, sodium cobaltate); none of them is a source. Power comes from Editor Extensions substations and one infinity accumulator, as Joseph set it.

All 68 recipes of the Factory Planner plan run in the world, plus two that are only in Joseph's books: basic oil processing (12 refineries) and liquid air (2 air pumps in the nitrogen blueprint).

### Recipe by recipe

"Busy" = working or stopped because the output is full (the block makes more than is used); "waiting" = waiting for an input. Upstream blocks are one copy each, sized for 0.02 to 1.00 modules, so most of them are busy part of the time with the output full. For the components, "made" and "need" are the measured rate and the need at 0.2/s.

| Area | Blueprint | Recipe | Machine | Design | Exact need | Built | Busy / waiting | Made /s | Need /s |
|---|---|---|---|---|---|---|---|---|---|
| upstream | copper plates-ores | copper-plate | electric-chemical-mixing-furnace-2 | 138 | 100.7 | 138 | 100% / 0% | | |
| upstream | iron plates | iron-plate | electric-chemical-mixing-furnace-2 | 28 | 17.1 | 28 | 99% / 1% | | |
| upstream | tin plates | bob-tin-plate | electric-chemical-mixing-furnace-2 | 100 | 68.0 | 100 | 100% / 0% | | |
| upstream | lead plates | bob-lead-plate | electric-chemical-mixing-furnace-2 | 40 | 25.2 | 40 | 99% / 1% | | |
| upstream | aluminum plates | bob-aluminium-plate | electrolyser-5 | 8 | 5.8 | 8 | 100% / 0% | | |
| upstream | titanium plates | bob-titanium-plate | electrolyser-5 | 4 | 2.9 | 4 | 100% / 0% | | |
| upstream | silicon plates | bob-silicon-plate | electrolyser-5 | 12 | 8.3 | 12 | 100% / 0% | | |
| upstream | copper plates-oxide | bob-cobalt-oxide-from-copper | electric-chemical-mixing-furnace-2 | 23 | 23.0 | 23 | 100% / 0% | | |
| upstream | alumina | bob-alumina | electric-chemical-mixing-furnace-2 | 10 | 6.4 | 10 | 100% / 0% | | |
| upstream | powedered silicon | bob-silicon-powder | assembling-machine-6 | 8 | 4.2 | 8 | 100% / 0% | | |
| upstream | solder plates | bob-solder-alloy-lead | electric-chemical-mixing-furnace-2 | 12 | 7.8 | 12 | 100% / 0% | | |
| upstream | silver and glass smelting | bob-silver-plate | electric-chemical-mixing-furnace-2 | 8 | 5.1 | 8 | 100% / 0% | | |
| upstream | silver and glass smelting | bob-glass | electric-chemical-mixing-furnace-2 | 8 | 5.1 | 8 | 100% / 0% | | |
| upstream | basic oil processing | basic-oil-processing | oil-refinery-4 | 12 | 6.6 | 12 | 100% / 0% | | |
| upstream | carbon dioxide mediated oil processing | bob-carbon-dioxide-oil-processing | oil-refinery-4 | 10 | 6.5 | 10 | 100% / 0% | | |
| upstream | petroluem gas sweetening | bob-petroleum-gas-sweetening | chemical-plant-4 | 10 | 6.2 | 10 | 100% / 0% | | |
| upstream | sulfuric acid | bob-sulfuric-acid-3 | chemical-plant-4 | 1 | 0.6 | 1 | 100% / 0% | | |
| upstream | plastic bars | plastic-bar | chemical-plant-4 | 10 | 6.2 | 10 | 100% / 0% | | |
| upstream | resin | bob-resin-oil | chemical-plant-4 | 8 | 5.4 | 8 | 100% / 0% | | |
| upstream | synthetic wood | bob-synthetic-wood | chemical-plant-4 | 4 | 2.4 | 4 | 100% / 0% | | |
| upstream | pure water | bob-pure-water | chemical-plant-4 | 8 | 2.9 | 8 | 100% / 0% | | |
| upstream | salt water electrolysis | bob-salt-water-electrolysis | electrolyser-5 | 22 | 13.9 | 22 | 91% / 9% | | |
| upstream | water eletrolysis | bob-water-electrolysis | electrolyser-5 | 32 | 9.9 | 32 | 100% / 0% | | |
| upstream | hydrogen chloride | bob-hydrogen-chloride | chemical-plant-4 | 12 | 7.9 | 12 | 100% / 0% | | |
| upstream | calcium chloride and hydrogen | bob-calcium-chloride | chemical-plant-4 | 10 | 7.0 | 10 | 100% / 0% | | |
| upstream | ferric chloride solution | bob-ferric-chloride-solution | chemical-plant-4 | 4 | 1.9 | 4 | 97% / 3% | | |
| upstream | gold plates | bob-gold-plate | electric-chemical-mixing-furnace-2 | 22 | 12.8 | 22 | 100% / 0% | | |
| upstream | nitrogen | bob-nitrogen | chemical-plant-4 | 6 | 3.7 | 6 | 100% / 0% | | |
| upstream | nitrogen | bob-liquid-air | air-pump-4 | 2 | 1.2 | 2 | 100% / 0% | | |
| upstream | ammonia | ammonia | chemical-plant-4 | 10 | 6.3 | 10 | 100% / 0% | | |
| upstream | nitric oxide and nitrodegn dioxide and nitric acid | bob-nitric-oxide | chemical-plant-4 | 1 | 0.0 | 1 | 100% / 0% | | |
| upstream | nitric oxide and nitrodegn dioxide and nitric acid | bob-nitrogen-dioxide | chemical-plant-4 | 1 | 0.0 | 1 | 100% / 0% | | |
| upstream | nitric oxide and nitrodegn dioxide and nitric acid | bob-nitric-acid | chemical-plant-4 | 1 | 0.0 | 1 | 100% / 0% | | |
| upstream | hydrogen peroxide | bob-hydrogen-peroxide | chemical-plant-4 | 4 | 0.1 | 4 | 100% / 0% | | |
| upstream | silicon nitride | bob-silicon-nitride | electric-chemical-mixing-furnace-2 | 8 | 5.4 | 8 | 100% / 0% | | |
| upstream | carbon dioxide and limestone | bob-limestone | chemical-plant-4 | 24 | 16.1 | 24 | 99% / 1% | | |
| upstream | salt | bob-salt | electric-chemical-mixing-furnace-2 | 12 | 5.3 | 12 | 100% / 0% | | |
| upstream | brine | bob-brine | chemical-plant-4 | 4 | 2.5 | 4 | 91% / 9% | | |
| upstream | ammoniated brine | bob-ammoniated-brine | chemical-plant-4 | 8 | 5.0 | 8 | 100% / 0% | | |
| upstream | sodium bicarbonate and ammonium chloride | bob-sodium-bicarbonate | chemical-plant-4 | 8 | 5.0 | 8 | 59% / 41% | | |
| upstream | sodium carbonate and carbon dioxide and pure water | bob-sodium-carbonate | chemical-plant-4 | 4 | 2.5 | 4 | 56% / 44% | | |
| upstream | sodium cobaltate and carbon dioxide and oxygen | bob-sodium-cobaltate | chemical-plant-4 | 6 | 5.0 | 6 | 75% / 25% | | |
| upstream | carbon | carbon | electric-chemical-mixing-furnace-2 | 14 | 10.1 | 14 | 100% / 0% | | |
| upstream | steel plates | steel-plate | electric-chemical-mixing-furnace-2 | 1 | 0.2 | 1 | 100% / 0% | | |
| components | copper wires | copper-cable | electronics-machine-3 | 25 | 16.7 | 25 | 91% / 9% | 281.07 | 266.88 |
| components | tinned copper wires | bob-tinned-copper-cable | electronics-machine-3 | 10 | 6.9 | 13 | 69% / 31% | 174.24 | 164.48 |
| components | gilded copper wires | bob-gilded-copper-cable | electronics-machine-3 | 1 | 0.6 | 1 | 100% / 0% | 15.27 | 14.40 |
| components | solder | bob-solder | electronics-machine-3 | 9 | 6.2 | 9 | 99% / 1% | 65.36 | 61.80 |
| components | basic electronic components | bob-basic-electronic-components | electronics-machine-3 | 26 | 18.2 | 26 | 99% / 1% | 191.93 | 181.60 |
| components | transistors | bob-electronic-components | electronics-machine-3 | 28 | 21.7 | 28 | 81% / 19% | 131.40 | 124.00 |
| components | integrated electronics | bob-integrated-electronics | electronics-machine-3 | 22 | 16.8 | 22 | 100% / 0% | 71.23 | 67.20 |
| components | cpus | bob-processing-electronics | electronics-machine-3 | 7 | 5.0 | 7 | 100% / 0% | 15.28 | 14.40 |
| components | wooden board | bob-wooden-board | electronics-machine-3 | 2 | 1.3 | 2 | 81% / 19% | 21.49 | 20.80 |
| components | phenolic board | bob-phenolic-board | electronics-machine-3 | 1 | 0.8 | 1 | 88% / 12% | 13.55 | 12.80 |
| components | fibreglass | bob-fibreglass-board | electronics-machine-3 | 1 | 0.6 | 1 | 100% / 0% | 10.58 | 10.00 |
| components | advanced circuit substrate | bob-circuit-board | electronics-machine-3 | 24 | 16.0 | 24 | 99% / 1% | 13.56 | 12.80 |
| components | processing substrate | bob-superior-circuit-board | electronics-machine-3 | 12 | 8.0 | 12 | 100% / 0% | 6.78 | 6.40 |
| components | advanced processing substrate | bob-multi-layer-circuit-board | electronics-machine-3 | 6 | 4.5 | 6 | 100% / 0% | 3.82 | 3.60 |
| components | electronic circuit board | cp-electronic-circuit-board | electronics-machine-3 | 8 | 5.2 | 8 | 97% / 3% | 21.90 | 20.80 |
| components | advanced circuit board | cp-advanced-circuit-board | electronics-machine-3 | 20 | 16.0 | 20 | 100% / 0% | 13.56 | 12.80 |
| components | processing board | cp-processing-board | electronics-machine-3 | 10 | 8.0 | 10 | 85% / 15% | 6.78 | 6.40 |
| components | advanced processing board | cp-advanced-processing-board | electronics-machine-3 | 6 | 4.5 | 6 | 97% / 3% | 3.82 | 3.60 |
| components | basic circuit | bob-basic-circuit-board | electronics-machine-3 | 8 | 5.2 | 8 | 91% / 9% | 21.49 | 20.80 |
| components | electronic circuit | electronic-circuit | electronics-machine-3 | 4 | 2.6 | 4 | 100% / 0% | 22.05 | 20.80 |
| components | advanced circuit | advanced-circuit | electronics-machine-3 | 12 | 9.6 | 12 | 100% / 0% | 6.78 | 6.40 |
| components | processing unit | processing-unit | electronics-machine-3 | 5 | 4.0 | 5 | 88% / 12% | 1.69 | 1.60 |
| components | advanced processing unit | bob-advanced-processing-unit | electronics-machine-3 | 4 | 1.5 | 4 | 41% / 59% | 0.42 | 0.40 |
| components | module case | bob-module-case | electronics-machine-3 | 1 | 0.5 | 1 | 100% / 0% | 0.20 | 0.20 |
| components | silicon wafer | bob-silicon-wafer | assembling-machine-6 | 29 | 21.5 | 29 | 100% / 0% | 127.91 | 120.64 |
| components | robot brain 4 0-2s | bob-robot-brain-4 | electronics-machine-3 | 1 | 1.0 | 2 | 50% / 50% | 0.21 | 0.20 |

### What still limits it

These are the limits in the last measurement window (d8, 1,327 game seconds), after the milestone 91 fixes. The factory makes 0.21 robot brain 4/s, and every step of the chain is made at 103-106% of its need.

- **Robot brain 4** is made at the target rate. Its two machines wait for advanced processing units 47% of the time.
- **Advanced processing units** wait for processing units (59% of the time), not for green circuits. The electronic circuit line now has headroom:
  - the 4 electronic circuit machines can make 32/s against a need of 20.8/s, and their outputs are full 29% of the time;
  - the electronic circuit boards and basic circuit boards before them are also often full at the output.
- **The chain to the processing unit is only just above need.** Each step waits for the one before it:
  - the processing unit waits for processing boards;
  - processing boards wait for electronic components;
  - electronic components wait for tinned cable;
  - tinned cable waits for copper cable.
- **The cause is belts, not machines.**
  - Tinned rows A and B each get their copper cable on one belt. That belt carries about 68/s, and five machines could use 120/s, so the last two machines of each row wait.
  - The x347 trunk carries tinned cable to the basic electronic components and to the electronic components rows 24/32. It is at its belt limit at need.
  - The third tinned row (row C) has spare capacity, but its belt reaches only the integrated electronics.
- **Next fix (not built).** Add a second tinned cable trunk, fed by row C's spare cable, for the electronic components rows 24/32. Or give rows A and B a second copper cable belt. Either would give the processing unit chain the 10% margin it lacks.


## (b) The factory at 1.0/s

Joseph's plan is to copy the 0.2/s module five times. The components are sized for one module, so they need 5 copies each (130 blueprint copies). The upstream blocks are shared: each is needed ceil(5 x copies) times, and the ore arrays are needed for 5 times the ore, at up to 300 ore/s per array (four output belts of 75/s).

### Upstream copies

| Blueprint | Copies per module | Copies at 1.0/s | Built | Machines at 1.0/s | Built |
|---|---|---|---|---|---|
| copper plates-ores | 0.73 | 4 | 1 | 552 | 138 |
| iron plates | 0.61 | 4 | 1 | 112 | 28 |
| tin plates | 0.68 | 4 | 1 | 400 | 100 |
| lead plates | 0.63 | 4 | 1 | 160 | 40 |
| aluminum plates | 0.73 | 4 | 1 | 32 | 8 |
| titanium plates | 0.73 | 4 | 1 | 16 | 4 |
| silicon plates | 0.69 | 4 | 1 | 48 | 12 |
| copper plates-oxide | 1.00 | 5 | 1 | 115 | 23 |
| alumina | 0.64 | 4 | 1 | 40 | 10 |
| powedered silicon | 0.52 | 3 | 1 | 24 | 8 |
| solder plates | 0.65 | 4 | 1 | 48 | 12 |
| silver and glass smelting | 0.64 | 4 | 1 | 64 | 16 |
| basic oil processing | 0.55 | 3 | 1 | 36 | 12 |
| carbon dioxide mediated oil processing | 0.65 | 4 | 1 | 40 | 10 |
| petroluem gas sweetening | 0.62 | 4 | 1 | 40 | 10 |
| sulfuric acid | 0.59 | 3 | 1 | 3 | 1 |
| plastic bars | 0.62 | 4 | 1 | 40 | 10 |
| resin | 0.67 | 4 | 1 | 32 | 8 |
| synthetic wood | 0.60 | 3 | 1 | 12 | 4 |
| pure water | 0.36 | 2 | 1 | 16 | 8 |
| salt water electrolysis | 0.63 | 4 | 1 | 88 | 22 |
| water eletrolysis | 0.31 | 2 | 1 | 64 | 32 |
| hydrogen chloride | 0.66 | 4 | 1 | 48 | 12 |
| calcium chloride and hydrogen | 0.70 | 4 | 1 | 40 | 10 |
| ferric chloride solution | 0.47 | 3 | 1 | 12 | 4 |
| gold plates | 0.58 | 3 | 1 | 66 | 22 |
| nitrogen | 0.61 | 4 | 1 | 32 | 8 |
| ammonia | 0.63 | 4 | 1 | 40 | 10 |
| nitric oxide and nitrodegn dioxide and nitric acid | 0.03 | 1 | 1 | 3 | 3 |
| hydrogen peroxide | 0.02 | 1 | 1 | 4 | 4 |
| silicon nitride | 0.68 | 4 | 1 | 32 | 8 |
| carbon dioxide and limestone | 0.67 | 4 | 1 | 96 | 24 |
| salt | 0.44 | 3 | 1 | 36 | 12 |
| brine | 0.63 | 4 | 1 | 16 | 4 |
| ammoniated brine | 0.63 | 4 | 1 | 32 | 8 |
| sodium bicarbonate and ammonium chloride | 0.63 | 4 | 1 | 32 | 8 |
| sodium carbonate and carbon dioxide and pure water | 0.63 | 4 | 1 | 16 | 4 |
| sodium cobaltate and carbon dioxide and oxygen | 0.84 | 5 | 1 | 30 | 6 |
| carbon | 0.72 | 4 | 1 | 56 | 14 |
| steel plates | 0.16 | 1 | 1 | 1 | 1 |
| **Total** | | **142** | **40** | **2574** | **678** |

### Components

286 machines in one module (282 in the book + 4 I added), 1430 at 1.0/s; 26 blueprint copies built of 130.

### Extraction

| Ore | Need at 0.2/s | Need at 1.0/s | Arrays at 1.0/s | Built |
|---|---|---|---|---|
| copper-ore | 151.7 | 758.6 | 3 | 1 |
| iron-ore | 24.0 | 119.9 | 1 | 1 |
| tin-ore | 85.0 | 425.0 | 2 | 1 |
| lead-ore | 31.5 | 157.5 | 1 | 1 |
| gold-ore | 15.9 | 79.8 | 1 | 1 |
| quartz | 24.5 | 122.4 | 1 | 1 |
| silver-ore | 6.4 | 32.0 | 1 | 1 |
| bauxite-ore | 12.8 | 64.0 | 1 | 1 |
| rutile-ore | 6.4 | 32.1 | 1 | 1 |
| coal | 20.2 | 100.8 | 1 | 1 |
| stone | 28.1 | 140.7 | 1 | 1 |
| water | 1661 | 8304 | 1 array; the pipe line must be checked at 5x | 1 |
| crude oil | 917 | 4585 | 2 (64 pumpjacks give about 3,200/s) | 1 |

**What is missing for 1.0/s.** 102 more upstream blueprint copies (1896 machines), 104 more component blueprint copies (1144 machines), 3 more ore arrays (copper 2, tin 1) and 1 more crude oil array, and the connections for all of them: about 497 more input connections. Two upstream blocks need a full five copies: the copper plates from oxide block runs at its full rate (1.00 copy per module, no headroom), and sodium cobaltate needs 0.84 copy per module, so 4.2 copies at 1.0/s, rounded up to 5. Every other block needs four copies or fewer. The water line would have to carry about 8304/s instead of 1661/s; one pipe line with Pump 4 every 200 tiles carries today's flow, its limit at 5x has to be measured before the copies are placed.

## (c) Could I build it by myself?

### Who did what for the 0.2/s factory

| Work | Done by | Could I do it alone? |
|---|---|---|
| Recipe plan (Factory Planner, 1/s) | Joseph | Yes. I worked out every ratio again from the game's recipe data (`analysis/upstream-analysis.md`, the ratio audit of milestone 89). |
| Design of the 69 blocks: 12 smelting, 28 chemicals, 26 component blueprints, ore drilling, water and crude oil arrays | Joseph | Partly. I checked and fixed his designs (57 defects in the component book today: one missing belt, two wrong drops, 52 output belts filled on one lane only, two side-loads). I have not designed a production block from scratch in this project, so I cannot prove I would match his compact layouts. |
| How the world is set up: infinite ore patches, creative speed modules in the drills, Editor Extensions power, sinks for by-products | Joseph | No. These are his choices of method. I would ask, not pick. |
| Layout rules: spacing between blocks, rows, tidy streets and lanes, splitter taps, no path-search routing | Joseph, after he rejected two of my routing approaches (a path-search layout and a north bus) | Yes, now that the rules are written down. |
| Placing every block (79: 40 upstream, 26 component, 13 extraction arrays) and its power | Me, by script over the server console | Yes. |
| Connections: about 16,500 entities from the arrays to the blocks, 9,662 between the 40 upstream blocks, about 21,000 placed in the component area (some later replaced) | Me | Yes. |
| Measuring every block and the whole chain, finding and fixing what limits it (milestones 85 to 91) | Me | Yes, with one limit: I see the game only through data, not pictures. |
| Approvals: pushing to main, re-aiming his inserters (milestone 87), changing research, today's permission to fix his blueprints | Joseph | No. These are his decisions. |

Of the 63857 entities in the world, 17499 (27%) come from his blueprints. The other 73% are connections, power and fixes that I designed and placed. All of them were placed by my scripts.

### Where I needed him, and why

- **Taste and layout.** I have no picture of the factory. His corrections, sometimes from screenshots, gave the rules that make it tidy: rows, gaps, streets, no chained undergrounds, splitters instead of lane merges. The lane merges were my mistake (milestones 85 and 86). He asked for them to go, and I replaced them in milestone 90.
- **Method choices.** Which shortcuts are allowed (infinite ore, infinity power, creative modules, sinks for by-products) is up to him.
- **Approvals.** Pushing to GitHub, touching folders outside the project, changing his designs. In auto mode a few commands also have to be checked again before they run.
- **Mod limits I worked around alone:**
  - A `void-pipe` placed by script does not void, so I use infinity-pipe drains.
  - Importing a blueprint by script does not fill its module requests, so I put the modules in by script. The 792 leftover request markers are harmless.
- **Mistakes only measurement catches.** Today robot brain 4 fell to 0.17/s. One oxygen drain had its level set to 50, which the game reads as 5000%, so it never drained, and over hours of play the four 100,000-unit oxygen tanks filled up. Then the nitrogen plants stopped, ammonia stopped, hydrogen backed up, calcium chloride stopped, and the silicon plates and wafers starved. I found and fixed it from the data, without him. But it shows that a factory of this size needs long measurements, not just a check after building.

### My estimate

- **0.2/s.**
  - **Completion:** 100% of the blocks, machines and connections are built. Robot brain 4 is measured above.
  - **If I rebuilt it from his books and plan:** about **95%** of the work needs nobody, because his rules are now written down. The other 5% is his approvals and choices of method.
  - **If I had to design the 66 production blocks myself:** about **70%**. I expect it would work, but it would be my layout, not his, and the block designs hold most of the machine-ratio work.
- **1.0/s.**
  - **Completion:** about **27%** of the blocks are built.
  - **The remaining work:** I estimate I can do about **90%** of it alone. It is the same kind of work I have already done: place copies, connect them, measure, fix.
  - **The other 10% needs Joseph:**
    - where the four new modules and the extra upstream copies go on the map (about four times today's area);
    - whether to copy whole modules or share wider trunks;
    - the placement of the new ore and oil arrays in his row order;
    - how to handle by-products at five times the rate;
    - whether to lay a second water pipe line if one line cannot carry five times the flow.
  - **Risks I can measure but not remove:**
    - the server's speed with about four times the entities;
    - the time: the 0.2/s factory took about three days of sessions, and 1.0/s is about four times as much building.

