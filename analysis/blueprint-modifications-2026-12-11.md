# Blueprint ratios, lane use and the 810 MW power plant (2026-12-11)

This is a new assessment of every blueprint (smelting, chemicals, components, resource arrays and Joseph's new power blueprint). It compares each block with the need at 0.2 robot brain 4/s and with the live game. The table at the end lists every change: what, how, why, and its status.

## Data

- **Power draw.** I measured the electric network over 5 s: 492 MW at 0.2 robot brain 4/s.
- **Production statistics.** The last game hour, per item.
- **Machine states.** Every machine in the world, sampled 40 times. Each sample records working, output full, or waiting for a named ingredient.
- **Lane census.** All 47,453 belts, grouped into 509 belt lines (a line runs from splitter to splitter). I sampled both lanes of every line 30 times.
- **Static audit of the books.** `agent/phase1/bp_audit/bpaudit.py` and `lanecheck.py`. Both now read every book: components, smelting, chemicals, power and resources.

## 1. The 810 MW power blueprint

| | |
|---|---|
| Entities | 90 `bob-boiler-5`, 90 `bob-steam-turbine-3`, 249 pipes, 80 underground pipes, 12 `bob-substation-4` |
| Size | 62 x 53 tiles |
| Boiler | burns chemical fuel at 9 MW (efficiency 100%) and heats water to 765 °C: 9,000 kW / (0.2 kJ x 750 °C) = 60 steam/s |
| Turbine | 60 steam/s at 765 °C gives 9 MW |
| Ratio | 1 boiler : 1 turbine, so 90 x 9 MW = 810 MW |
| Water | 90 x 60 = 5,400/s at full load. An offshore pump gives 1,200/s, a Pump 4 moves 4,800/s. |
| Fuel at full load | coal (4 MJ): 202.5/s |
| Defect | the boilers burn solid fuel, but the blueprint has no inserters and no belts, so none of the 90 boilers can get fuel |

**Load today.** The factory draws 492 MW, which is 61% of 810 MW. That needs 123 coal/s and 3,280 water/s.

| Machine type | MW |
|---|---|
| electrolyser 5 | 157.3 |
| electric chemical mixing furnace 2 | 96.2 |
| electronics machine 3 | 71.3 |
| mining drill 4 (with speed modules) | 66.7 |
| chemical plant 4 | 46.6 |
| oil refinery 4 | 20.7 |
| inserters | 16.0 |
| assembling machine 6 | 14.4 |
| pumpjacks, pumps, air pumps, loaders, lamps | 2.6 |
| **Total** | **492** |

**At 1.0 robot brain 4/s.** The draw grows with production, so about 5 x 492 = about 2,460 MW.
- That is 3.04 plants of 810 MW. Four plants would give a 32% margin.
- Coal: 615/s, which is more than two coal arrays.
- Water for power: 16,400/s.

**Coal supply.** The coal array has 72 drills. Each mines 8 x (1 + 20 speed bonus) = 168 coal/s, so the array is limited by its belts, not its drills.
- Only one of its four collector belts goes to the factory (the carbon block uses 20.9 coal/s).
- The other three collector belts end in front of the array and stand full.
- Those three belts carry 3 x 75 = 225 coal/s. That is enough for the plant at full load (202.5/s), so no new array is needed.

## 2. Ratios of every block at 0.2/s

**Smelting and chemicals.** Capacity is the block's machines against the need, from the copy column of `analysis/upstream-analysis.md`. The live state comes from 40 samples.

| Block | Capacity / need | Live state | Verdict |
|---|---|---|---|
| copper plates from oxide | **100%** | working 90%, output full 9% | The only block with no headroom. Its cobalt oxide goes to the soda chain (sodium cobaltate), which waits for CO2. |
| sodium cobaltate | 119% | waits for sodium carbonate 26% | starved by the soda chain |
| sodium bicarbonate | 159% | **waits for CO2 37%** | CO2 is made in surplus (66,900/min made, 37,800/min used, the rest drained), but not enough reaches these plants |
| sodium carbonate | 159% | waits for sodium bicarbonate 45% | follows bicarbonate |
| brine | 159% | **waits for salt 11%** | the salt block has 227% capacity and is output-full 58%: the salt belt does not deliver enough |
| salt water electrolysis | 159% | waits for salt 5% | same salt belt |
| all other 36 recipes | 137% to over 600% | working or output full, none waits more than 2% | OK |

**Components.** From the last measurement (1,327 game seconds) and the 40 samples:

| Item | Capacity / need | Waits for |
|---|---|---|
| basic circuit board | 154% | **copper cable 32%** (last two machines of each row) |
| electronic circuit board | 154% | basic circuit board 33% |
| electronic circuit | 154% | electronic circuit board 31% |
| advanced processing unit | 268% | **electronic circuit 60%** now (processing units in the previous window) |
| tinned copper cable | 190% | **copper cable 31%** (rows A and B) |
| electronic components | 129% | tinned cable 15% |
| processing board | 125% | electronic components 14% |
| processing unit | 125% | processing boards 15% |
| copper cable | 150% | copper plate 7% (rows -14 and -8) |
| wooden board | 154% | wood 10% |
| phenolic board | 125% | wood and resin 10% |
| all others | 125% to 200% | under 5% |

**What this means.** Every item is made at 103-106% of its need: robot brain 4 made 0.209/s in the last game hour. But the green circuit chain now runs at its belt limit.
- The basic circuit board rows get all their copper cable on one belt: 64.5/s against a need of 62.4/s, on a belt that carries 75/s.
- When that belt runs short, the basic circuit boards wait, then the electronic circuit boards, then the electronic circuits, and the advanced processing unit waits for electronic circuits.
- The cable machines themselves have headroom: they are output-full 22% of the time.

## 3. Lane use

The census sorts all 509 belt lines by lane use:

| Lane use | Lines | Tiles |
|---|---|---|
| both lanes, balanced within 2:1 | 318 | 35,776 |
| both lanes, one under half of the other | 154 | 9,946 |
| **one lane only** | **34** | **1,726** |
| empty | 3 | 5 |

- **The 154 unbalanced lines** are input trunks that stand full on one lane, for example titanium plate and aluminium plate. That lane is supply waiting in front of the consumers, not lost capacity. The other lane moves.
- **The 34 one-lane lines** are all low-rate products, where one lane (37.5/s) carries the whole flow:
  - one machine with one output inserter: module case 0.2/s, steel 0.2/s, gilded cable 14.4/s, phenolic board 12.8/s, fibreglass 10/s, robot brain 4;
  - furnace columns that all drop on one lane: glass and silver, copper and cobalt oxide from the oxide block, and sodium bicarbonate and ammonium chloride.
- **The 3 empty lines** are stub belts: (35..37,55), (19,121) and (119,436).

The book audit finds the same one-lane outputs in the blueprints:
- copper plates from oxide: 4 output belts;
- sodium bicarbonate and ammonium chloride: 4 output belts;
- steel plates;
- gilded wires, phenolic board, fibreglass, wooden board, module case and robot brain 4: one output inserter each (wooden board: 2 machines on the same lane).

## 4. Changes

Status: **done in world**, **done in fixed book**, **not started**, **no change needed**, or **proposed** (needs Joseph). The work was put on standby at 16:19 (Joseph's request); the statuses below are as of milestone 92.

| # | Blueprint | Problem | Fix (entities, vectors, counts) | Why (numbers) | Status |
|---|---|---|---|---|---|
| P1 | steam turbines power 810MW | 90 boilers, no fuel inserters, no fuel belt | Fixed copy: widen the gap between the two boiler columns of each pair to 3 tiles (inserter, belt, inserter). Add 90 fast inserters (one per boiler), 3 coal belts of 46 tiles (one per pair), and a coal input with a splitter for each pair. Extend the water pipes across the wider gaps and keep the 12 substations covering the inserters. | 30 boilers per belt x 2.25 coal/s = 67.5/s, 90% of a belt (37.5/s per lane, 15 boilers per lane) | done in fixed book: `blueprints/power/810MW steam turbines (fixed).txt`, script `agent/phase1/power/fixpower.py`, audit 0 issues |
| P2 | power plant in the world | no plant | Place the fixed plant north of the resource arrays. Coal comes from the 3 unused coal collector belts (225/s). Water comes from one painted 10x10 block with 12 offshore pumps (Joseph's water pump block, 14,400/s). Wire it to the factory network and keep the infinity accumulator connected. | 492 MW today = 61% load, 123 coal/s, 3,280 water/s | done in world (milestone 92): 543 MW from the turbines, all 90 boilers and turbines working; the infinity accumulator was switched from primary to tertiary output (same settings) so it is only the backup |
| C1 | component routing (basic circuit board cable) | one cable trunk feeds both board rows: 64.5/s for 62.4/s, the last machines wait 32% | A splitter on the advanced circuit cable trunk (y 11), which has spare cable, branches 1 belt down x 452. A merge splitter at (452..453, ~16) feeds it into the board trunk x 453, and the second output is left blocked. | The board trunk can then run full at 75/s = 120% of need. The advanced circuit trunk carries 25.6/s of need and stands full. | done in world; measured over 2 game hours (d10): basic circuit boards wait for cable 8% (before 23-60%), 108% of need |
| C2 | component routing (tinned cable rows A, B) | cable feed belts about 66% full, tinned machines wait for cable 31% | More cable to the rows A and B feed columns (splitter priority in the cable balancer, or a second feed). | 5 tinned machines per row could use 120 cable/s on a belt that carries 75/s | no separate change: the tinned rows A/B are output-full 35-100% after the cable fixes, so their cable is no longer the limit; their output takeaway is (see C3) |
| C3 | component routing (electronic components rows 24/32) | the tinned trunk x 347 is at its belt limit (need 73.5/s on 75/s) | A second tinned feed from row C's spare tinned cable | row C is output-full 36% | done in world (milestone 93, `pC3.py`): a splitter on row C's tinned line at (318,25..26) branches it north on x 319, east on y 14 (undergrounds under x 325 and x 347) and back into x 348, which runs into the free second input (348,19) of the splitter (347..348,20) that feeds rows 24 and 32. 47 entities. All 28 electronic components machines then ran 100% (before: x 363-369 of rows 24/32 waited 30-100%) |
| C4 | chemicals: CO2 to sodium bicarbonate | waits for CO2 37% while CO2 is drained as surplus | Find where the CO2 pipe runs short and feed it from the CO2 surplus (a pipe link or a pump) | frees the soda chain, so cobalt oxide is used up and the oxide furnaces run 100% | done in world (milestone 93, `pCO2.py`): the real cause is that the soda loop returns exactly the 25 CO2 a bicarbonate craft uses (12.5 from carbonate, 12.5 from cobaltate), so it has no margin, and it was a separate fluid network from the limestone CO2 surplus. A 194-entity pipe joins the limestone CO2 tank farm (5,443) to the soda CO2 pipe (161,432), so they are one network. All 8 bicarbonate plants then ran 100% (before 50-70%); bicarbonate and carbonate are now partly output-full, all 6 cobaltate plants run 100%. A circuit-controlled overflow (fast inserter + infinity chest at the end of the x 165 oxide line, enabled only when that line is backed up past y 413) takes cobalt oxide the 6 cobaltate plants cannot use (23 furnaces make 11.0/s, the plants use 8.75/s), so the oxide furnaces never stop on a full oxide belt |
| C5 | chemicals: salt to brine and salt water electrolysis | wait for salt 11% and 5% | Re-aim or add salt output drops, or a second salt feed | the salt block is output-full 58% | no change needed: the salt belts are full on both lanes; the short waits are inserter gaps, and both blocks are output-full about 30% of the time |
| C6 | components: wood to wooden and phenolic boards | wait for wood 10% | Check the wood belt and its lane use (wood trunk L1 1.4, L2 3.9 items per tile) | no change needed: synthetic wood is output-full at the source, and the wooden board and phenolic belts are full at their ends (wood in surplus). The 5-10% waits are the input inserter filling its 8-item hand from a half-full lane. Wood belt from the source: both lanes are used (left plants on one lane, right plants on the other) |
| C7 | components: copper plate to cable rows -14/-8 | machines x298/x301 wait 38-54% | Check the plate feed of these two rows | done in world; measured (d10): copper cable 108% of need, waits for plate 2% |
| LC | copper cable rows (world) | each row drops 3 machines on the left lane and 2 on the right: left offered 48/s for 37.5, the x 304 machine stands output-full, the right lane carries 32/s | a second output inserter (bob-express-inserter) at (303.5, row) for the x 304 machine of each of the 5 rows, dropping on the right lane; the 10 fast output inserters of rows -14/-8 become express (fast: 13.8/s, below a machine's 16/s) | 37.5 + 37.5 = 75/s per row instead of 69.5/s | done in world; measured (d10): copper cable 288.5/s for 266.9/s need, output-full 24% |
| L1 | copper plates-oxide | 4 output belts, each filled on one lane | Every second output inserter drops on the other lane (drop vector mirrored across the belt centre). Fixed book and world. | uses both lanes | done in book (fixed smelting book, 22 drops) and world (22 drops, `pLanes.py`) |
| L2 | sodium bicarbonate and ammonium chloride | 4 output belts, one lane each | same as L1 | uses both lanes | done in book (fixed chemicals book, 8 drops) and world (8 drops, `pLanes.py`) |
| L3 | silver and glass (world) | glass and silver lines one lane each since milestone 81 | every second furnace drops on the other lane | uses both lanes | reverted in world. I tried every second furnace on the other half of belt x 105, but silver and glass share that belt and are sorted by a filter splitter at (105..106,95). Once glass backed up (glass is in surplus), glass items at the head of both lanes blocked the silver behind them. All 16 furnaces went output-full, superior circuit boards waited for silver 29-100%, and robot brain 4 fell to 0.18/s in the first 2 game hour window. With one item per lane (the milestone 81 design) a backed-up glass lane cannot block silver, so the one-lane use here is the right design and stays. I restored the 8 drops and removed the 7 + 6 + 8 misplaced items from the belt and the splitter. The silver line ran again |
| L4 | gilded wires, phenolic, fibreglass, module case, steel, robot brain 4 | one machine and one output inserter, so one lane | a second output inserter on the other lane where a tile is free; wooden board: mirror one of its 2 drops | uses both lanes | done: world, a second output inserter for gilded wires, module case, phenolic and fibreglass (4 inserters + 4 belt tiles, `pL4.py`) and steel (1 inserter); wooden boards and robot brain 4 already use both lanes in the world (two machines). Books: steel in the fixed chemicals book; gilded, wooden board, phenolic, fibreglass, module case and robot brain 4 in the fixed component book |
| L5 | world | 3 empty stub belts | remove (5 belts) | tidy | done in world: the disconnected sodium hydroxide stub at (33..37,55) removed (infinity chest, loader, 3 belts). The other two "stubs" are the ends of live lines (copper plate at (20,121), ammonium chloride at (120,436)), so they stay |
| R1 | copper plates from oxide | 100% of need, no headroom | proposed: 3 more furnaces (23 to 26) for 113%, after C4 frees the cobalt oxide | the only block under 110% | not done: the oxide block has no free row (its sorting splitters sit right below both columns, in the book and in the world), so 3 more furnaces mean rebuilding the block. After the CO2 fix 22 of 23 furnaces run 100% and the 23rd is held because copper plate backs up, so copper is in surplus at today's draw; see the 2 game hour measurement |

## Status after milestone 93 (2026-12-11, measured over 2 game hours)

Window: 7,505 game seconds (2.08 game hours) at speed 8, from tick 8.60 M. The run is `livewin.py 950 8 d10`, the analysis is `anal.py d10`, and the output is `agent/phase1/ratio_audit/meas_d10.txt`.

An earlier window (d9) does not count. My silver/glass lane change (L3) deadlocked the silver line, which cut robot brain 4 to 0.18/s and let the whole chain back up. I reverted L3 and measured again.

**Robot brain 4: 0.22/s, which is 110% of the 0.2/s the world is built for** (2 machines, max 0.4/s). Before these changes it was 0.21/s (d8).

| Chain link | Machines | Made /s | Need /s | Margin | Main wait |
|---|---|---|---|---|---|
| copper cable | 25 | 288.50 | 266.88 | 108% | copper plate 2% |
| basic electronic components | 26 | 196.41 | 181.60 | 108% | - |
| tinned copper cable | 13 | 178.50 | 164.48 | 109% | copper cable 4% |
| electronic components | 28 | 135.31 | 124.00 | 109% | silicon wafer 3% |
| silicon wafer | 29 | 129.23 | 120.64 | 107% | - |
| integrated electronics | 22 | 72.68 | 67.20 | 108% | silicon wafer 4% |
| solder | 9 | 66.56 | 61.80 | 108% | solder alloy 1% |
| wooden board | 2 | 22.43 | 20.80 | 108% | wood 6% |
| basic circuit board | 8 | 22.48 | 20.80 | 108% | copper cable 8% (was 23-60% before C1) |
| electronic circuit board | 8 | 22.55 | 20.80 | 108% | basic electronic components 7% |
| electronic circuit | 4 | 22.61 | 20.80 | 109% | - |
| gilded copper cable | 1 | 14.50 | 14.40 | 101% | copper cable 7% |
| processing electronics | 7 | 14.49 | 14.40 | 101% | - |
| phenolic board | 1 | 13.62 | 12.80 | 106% | wood and resin 2% |
| circuit board | 24 | 13.61 | 12.80 | 106% | - |
| advanced circuit board | 20 | 13.83 | 12.80 | 108% | electronic components 4% |
| fibreglass board | 1 | 10.98 | 10.00 | 110% | glass and plastic 5% |
| advanced circuit | 12 | 7.03 | 6.40 | 110% | - |
| superior circuit board | 12 | 7.42 | 6.40 | 116% | - |
| processing board | 10 | 7.27 | 6.40 | 114% | electronic components 1% (was 14%) |
| multi-layer circuit board | 6 | 3.56 | 3.60 | 99% | - (output-full 24%, so demand-limited) |
| advanced processing board | 6 | 3.66 | 3.60 | 102% | **integrated electronics 20%** |
| processing unit | 5 | 1.78 | 1.60 | 111% | processing board 2% (was 15%) |
| advanced processing unit | 4 | 0.43 | 0.40 | 108% | **advanced processing board 46%**, processing unit 12% |
| module case | 1 | 0.21 | 0.20 | 105% | - |
| robot brain 4 | 2 | 0.22 | 0.20 | 110% | advanced processing unit 45% |

### Next limit

The advanced processing boards at (459..471, 388/399) wait for integrated electronics 20% of the time, while the integrated electronics rows are output-full 11% and make 108% of need. The IE reaches the 6 boards through the x 455 column and the splitter (455..456,384), and their feed belts y 385/396 run nearly empty. So this is the distribution of the IE belt, not production. That makes it the next routing fix (a second IE feed into the board rows, the same idea as C3).

### Power, 2 game hours

- **Draw:** 523 MW on average (min 503, max 534). That is 65% of the 810 MW plant, all of it from the turbines. The infinity accumulator gave 0 MW.
- **Brownouts:** none. In every sample, 0 of 6,152 consumers had low or no power. All 90 boilers were working (except during the first minute, while the stall recovered).
- **Coal and steam:** coal 9,170/min (153/s), steam about 3,500/s.
- **Largest users:** electrolysers 159 MW, furnaces 101 MW, mining drills 90 MW, electronics machines 75 MW, chemical plants 47 MW, refineries 21 MW.

### By-product tanks (273 tanks)

The tanks were flat over the 2 hours:

| Fluid | Level |
|---|---|
| oxygen | 245-247 k |
| pure water | 1.895 M |
| hydrogen | 3.299 M |
| chlorine | 0.999 M |
| CO2 | 160-164 k |

The CO2 level fell to 19 k during the silver stall, when limestone stopped. It came back within about 6 game minutes once the factory ran again, and it stays level now that the limestone CO2 network and the soda loop are one.

### Rows

- **C1:** basic circuit boards wait for cable 8% (was 23-60%). Their output is 108% of need.
- **C7 and LC:** copper cable is 108% of need and waits for plate 2% (rows -14/-8 waited 38-54% before).
- **C3:** electronic components 109%.
- **C4:** the soda chain runs. The cobalt oxide overflow has not been needed so far: its sensor belt has stayed empty.
