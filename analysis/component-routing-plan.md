# Routing the inputs of the placed component blueprints

Scope (owner, 2026-12-10): route only the **inputs** of the first component blueprints from the producer blocks; do not connect any component product to another machine yet. Style: lines are straight runs, long stretches go under the factory as chained Ultimate undergrounds (23 tiles per hop) so they never cross a street, merges and taps use Ultimate splitters, one corridor east of the factory (x 241..290) carries everything to the component column at x 291.

## Ports of the placed blocks (from the placed entities, not guessed)

| Block (x 291, y range) | Recipe | Input belts (start tile, flows east) | Items |
|---|---|---|---|
| copper wires (-35..-5) | copper-cable | 5 belts, start (291, -30/-24/-18/-12/-6), short inserters | copper-plate |
| tinned copper wires (10..24) | bob-tinned-copper-cable | far belts (291, 16) and (291, 23) via long inserters, near belts (292, 15) and (292, 22) via short inserters | far: bob-tin-plate (assumed), near: copper-cable later |
| gilded copper wires (39..46) | bob-gilded-copper-cable | far (291, 45), near (292, 44) | far: bob-gold-plate (assumed), near: copper-cable later |
| solder (61..75) | bob-solder | far (291, 67) and (291, 74), near (292, 66) and (292, 73) | far: bob-resin (assumed), near: bob-solder-alloy (assumed) |
| silicon wafer (90..125) | bob-silicon-wafer | 5 belts, start (291, 96/103/110/117/124) | bob-silicon-plate |
| module case (140..147) | bob-module-case | far (291, 146), near (292, 145) | plastic-bar and steel-plate (either belt) |

Assumption to confirm: in the two-ingredient blocks the near belt (short inserter) carries the bulk item and the far belt (long inserter) the secondary item. The book does not say.

## Copper plates to the copper wires (group 1, done)

Sources: the three copper plate belts of "copper plates-ores" (about 57.5/s each, their temporary loader + void chest removed) and the copper plate belt of "copper plates-oxide" (33/s, its sink removed). Demand of the copper wires block for one 0.2/s module: 133.4 plates/s (cable 266.8/s).

- Trunk 1 = splitter merge of ore belt A and the oxide belt (75/s cap) feeds rows 1 and 2; trunk 2 = merge of ore belts B and C (75/s cap) feeds rows 3, 4, 5. Total 150/s against 133.4/s needed.
- Lanes: four vertical lanes at x 265..268 (north-most target on the smallest x, so none cross), merges at x 272, trunks along y -38 and y -21 to a comb at x 288 (one splitter tap per row, the last row takes the trunk end).
- Placed: 385 belts, 47 underground pairs (983 tiles under the factory), 5 splitters.
- Verified in game: both lanes of all five input belts are full of copper plates, 25 of 25 machines reach full output (output belts back up because the products are not routed yet).
- Power: 5 `ee-super-substation` at (210,2), (262,2), (279,-26), (279,36), (279,98), wired in one chain from (158,2); `check_power` over x 289..325, y -40..150: 321 consumers, 0 unpowered, one network, one accumulator.

## Silicon plates to the silicon wafer (group 2, done)

Source: the silicon plate belt (x 179, flowing south from the silicon plates block, 26.25/s, the rest feeds powdered silicon and silicon nitride). A splitter replaces the belt tile (179,-8); its second output starts a branch that runs under the factory in a straight chain of 23-tile undergrounds down x 180 to y 88, then east to the comb at x 288 (one splitter tap per row for the five input belts). The 50/50 splitter is demand driven: the other consumers use about 6/s, the wafer block takes the rest (up to 20.3/s for 29 machines).

Verified in game: both lanes of all five input belts full of silicon plates, 29 of 29 assembling machines at full output (outputs are not routed yet).

## Tin and gold plates to the tinned and gilded wires (group 3, done)

- Tin: two splitter taps on the two tin plate belts of the tin block, at (80,40) and (95,40) (just under the block, above the first street), each branch runs under the streets, the two branches merge in a splitter at x 272 into one trunk (75/s against 54.8/s needed), comb at x 288 with one tap for the two far belts (291,16) and (291,23).
- Gold: the gold plate belt's own loader + void chest at (166.5,284.5)/(166.5,285.5) removed, a single line to the far belt (291,45); 4.8/s needed.
- The copper-cable inputs (near belts) are not connected, as asked.

Verified in game: both lanes of the three far belts full (tin, tin, gold). The 10 tinned and the 1 gilded machine report `item_ingredient_shortage`, which is the missing copper cable.

## Solder alloy, resin, plastic and steel (group 4, done)

- Solder alloy (near belts (292,66), (292,73)): the solder plate block's own sink removed, one line, trunk x 289 with a tap for row 66 and the end row 73. Resin (far belts (291,67), (291,74)): the resin block's own sink removed, trunk x 286, tap row 67 goes under the alloy trunk in a 2-tile underground hop, end row 74.
- Module case: the plastic block's sink (122.5,184.5) and the steel block's sink (231.5,420.5) removed, one line each: plastic to (291,145) and steel to (291,146). Both items go to the machine through its two inserters, so which belt carries which does not matter here.
- Verified in game: all four solder input belts full on both lanes (alloy, resin), plastic full, steel on one lane; 9 of 9 solder machines and the module case machine reach full output.

## Final KPIs (milestones 70 to 73)

| Group | Belts | Underground pairs (tiles under the factory) | Splitters |
|---|---|---|---|
| Copper plates (ore A, B, C + oxide) | 385 | 47 (983) | 5 |
| Silicon plates | 45 | 9 (192) | 5 |
| Tin plates | 51 | 17 (387) | 4 |
| Gold plates | 11 | 16 (339) | 0 |
| Solder alloy and resin | 47 | 23 (453) | 2 |
| Plastic and steel | 8 | 24 (511) | 0 |
| Total | 547 | 136 (2,865) | 16 |

Substations: 5 new `ee-super-substation`, all in the single wired network with the one infinity accumulator.

| Input | Supplied by | Delivered (checked) | Needed per 0.2/s module |
|---|---|---|---|
| copper plate | ores 3 x 57.5/s + oxide 33/s, two 75/s trunks | both lanes full on 5 belts | 133.4/s |
| tin plate | two taps on 2 x 62.5/s, one 75/s trunk | both lanes full on 2 belts | 54.8/s |
| gold plate | the gold block's own belt | both lanes full | 4.8/s |
| silicon plate | splitter tap on the 26.25/s belt | both lanes full on 5 belts | up to 20.3/s |
| solder alloy | solder plate block (about 71/s) | both lanes full on 2 belts | 49.4/s |
| resin | resin block | both lanes full on 2 belts | 12.4/s |
| plastic bar, steel plate | their blocks | belts full | 0.4 + 0.4/s |

"Delivered (checked)" means the input belts are saturated (backed up) because no product leaves the blocks yet, so supply is at least what the machines draw. Steady-state rates will be measured once the outputs are routed. Not routed on purpose: every product (copper cable into the tinned and gilded near belts, all outputs).

Assumption flagged for the owner: in the tinned, gilded and solder blocks the far belts (long inserter) carry the secondary item (tin, gold, resin) and the near belts the bulk item (copper cable, solder alloy). Swapping would not break anything, since the machines take any ingredient from any inserter, only the rates per inserter change.

## Rework: surface belts, undergrounds only at obstacles (milestone 74)

All routes of milestones 70 to 73 were removed and re-planned with a router that prefers ordinary ultimate belts: a belt may hop under an obstacle (belt, pipe, machine area, earlier route) only as a short underground (up to 9 tiles under), at a fixed cost so it is used only when going around costs more. Machines and a 1-tile margin around them are closed to surface belts. Splitter taps, combs and merges are unchanged, so all ports and rates are as before.

Result: 3,039 belts (including combs and lanes), 57 underground pairs (was 136 chained pairs of up to 23 tiles), 16 splitters. Both lanes of every input belt are full again, 321 consumers powered, none unpowered.

## Raw inputs of the x 350 and x 551 blocks (milestones 75 to 79)

Which belt of a machine row carries which item is not in the book, so the rule is kept in one file, [component-input-map.json](component-input-map.json): the belt-fed ingredients of a row are sorted by amount per craft (largest first, ties in recipe order) and handed to the row's belts from the nearest to the farthest, so the smallest amount lands on the long-inserter belt. The blocks at x 457 and x 634 have no raw input and are untouched. In the advanced processing unit block four items share three belts, so the processing unit is assumed to share a belt with the board (one lane each); the gold goes alone on the top reach-2 belt.

Layout: one trunk per item in the free strip x 322..349 west of the blocks (a splitter in front of every tap, a branch east to each port, short underground hops only under belts or pipes), sources are taps on the producer lines or the producers' own temporary sinks. Trunk columns: x 338 plastic, carbon and copper (separate row ranges), x 341 silicon nitride, x 343 wood, tin, silver and gold, x 330 for the two long pipe trunks. At x 551 each item has a single line, aluminium a trunk at x 544.

| # | Items | Source | Ports | Belts / ug pairs / splitters |
|---|---|---|---|---|
| 75 | wood, resin | wood sink replaced, tap on the resin line at (145,177) | wooden board 1, phenolic 2 | 418 / 6 / 2 |
| 76 | silicon nitride, plastic | nitride sink replaced, tap on the plastic line at (135,184) | cpus 2; transistors 4, integrated 4, fibreglass 1 | 1069 / 9 / 10 |
| 77 | carbon, tin, silver, glass | tap on the carbon line (238,-41), tap on tin (120,53), silver and glass sink replaced by a filter splitter | basic electronic components 5; advanced substrate 4; processing substrate 2; fibreglass 1 | 1395 / 15 / 11 |
| 78 | copper, gold, iron, aluminium, titanium | taps on copper line C (42,36), gold (167,285) and (173,285), iron (240,227); aluminium and titanium sinks replaced | substrates 8 copper + 2 gold; electronic circuit, advanced circuit 2, processing unit, advanced processing unit | 3355 / 34 / 13 |
| 79 | sulfuric acid, ferric chloride, nitric acid | the three infinity drain pipes replaced by pipe | 7 + 8 + 1 pipe ports, 10 pumps (bob-pump-4, at most every 180 tiles), 20 substations | 1652 pipes, 100 pipe-to-ground, 10 pumps |

Totals of part B: 6,237 belts, 64 underground belt pairs, 36 splitters, 1,652 pipes, 50 pipe-to-ground pairs, 10 pumps, 20 substations (all wired into the single accumulator network; 742 consumers at x 350 and 159 at x 551 powered, 0 unpowered; the 27 unpowered consumers in the check range belong to the unrouted x 457 block and were not part of this task).

Pipe rule used by the planner: no new pipe is adjacent to a pipe of another fluid (flood fill over the planned and existing network shows 0 shared tiles between the three fluids), pipe-to-ground only to cross belts or pipes, a pipe-to-ground never lands next to a turn.

### Rates: needed at full draw vs supplied

Needed is machine count x crafting speed x amount per craft; supplied is the producer's design output from [upstream-analysis.md](upstream-analysis.md), and "arrives" is what the belts or pipes showed in game after the routing (belts back up because no product leaves the blocks yet).

| Item | Needed /s (blocks) | Producer makes /s | Other users | Arrives |
|---|---|---|---|---|
| carbon | 26.0 | 56.0 | smelters 22, one tap | both lanes full |
| plastic bar | 57.6 | 70.0 | module case 0.4 | both lanes full |
| silicon nitride | 4.0 | 4.3 | none | both lanes full |
| wood | 24.0 | 28.0 | none | nothing: wood block has no heavy oil (pipe F16 not built) |
| resin | 8.0 | 28.0 | solder 12.4 | both lanes full |
| glass | 8.0 | 10.0 | none | lane 2 full (filter splitter keeps one lane) |
| silver plate | 9.6 | 10.0 | none | lane 1 full |
| copper plate | 38.4 | 205 (3 x 57.5 + oxide 33) | wires 133.4 | both lanes full (tap on line C leaves the two 75/s wire trunks about 75 + 75) |
| tin plate | 19.2 | 125 | tinned wires 54.8 | both lanes full |
| gold plate | 20.3 | 27.5 | gilded wires 4.8 | both lanes full (tight: 25.1 of 27.5) |
| iron plate | 32.0 | 35.0 | steel 0.4 | both lanes full (tight) |
| aluminium plate | 16.0 | 17.5 | none | both lanes full |
| titanium plate | 8.0 | 8.8 | none | both lanes full |
| sulfuric acid | 138 | 175 | none | the sulfuric acid block has fluid_ingredient_shortage (hydrogen sulfide and oxygen pipes F4/F15 not built): ports connected but only a trickle arrives |
| ferric chloride | 192 | 280 | none | full (100) at every port |
| nitric acid | 5.3 | 70 | none | nothing: the nitric chain has fluid_ingredient_shortage (ammonia/peroxide/nitrogen not built) |

Not producible yet, upstream of this task: wood (heavy oil), sulfuric acid (hydrogen sulfide and oxygen), nitric acid (nitric chain inputs). Nothing is wrong with the routes: the lines are in place and will fill once those producers run.

## Update: product routing, stalls and throughput cap (milestones 80-86)

Upstream gaps closed (milestone 80): the wood, sulfuric acid and nitric acid shortages were co-product stalls, not missing pipes. Petroleum gas and nitrogen were full, so the sweetening and nitrogen blocks stopped making hydrogen sulfide and oxygen. Two infinity-pipe stub drains (at most 20%) at (76.5,155.5) and (5.5,361.5) fix it. Sulfuric and nitric acid are 100 at every port.

Silver and glass (milestone 81): lane doublers (splitter, two side-loads, a short underground hop) give each of the two lines both lanes, at (116,95) and (243,96).

Product routing (milestones 82-84): one trunk per (item, face) with splitter taps, planned and validated by script (0 overlaps, every port reached), then verified in game.

| Stage | Links | Ports |
|---|---|---|
| 82 | cables, wafers and boards into the x 291 and x 350 blocks | 35 |
| 83 | x 350 products, solder and copper cable into the five x 457 boards blocks | 48 |
| 84 | x 457 products into the x 551 blocks, x 551 products into robot brain 4 | 48 |

- The advanced processing unit port carries two items on one belt: advanced processing board on one lane and processing unit on the other (lane merge at (546,340)).
- A splitter at (571,309) feeds processing unit to both that port and robot brain 4.
- The robot brain 4 output goes into a steel chest at (638.5,244.5) via a fast inserter, so throughput can be counted.
- Two substations at (440,352) and (445,394) power the last 27 consumers of the x 457 block (0 unpowered of 1596).
- One belt tile at (463,236) was missing in the electronic circuit board block and was bridged.

Milestone 85-86 findings:
- Spare producer output belts are side-loaded into the second lane of the product trunks (22 merges).
- Sodium hydroxide, a by-product of the salt-water electrolysers, backed up and stopped them, then chlorine, then plastic (plastic needs chlorine). Two infinity chests with fast inserters at (38,87) and (52,87) void it.
- Lane doublers on the 2 tinned and 3 copper cable lines.
- Measured 0.072 robot brain 4/s over 1173 game seconds (739 made), against a 0.2/s target.

Throughput cap: every producer output belt carries only one lane, because the output inserters drop on one side. That is 37.5/s per belt. The tinned block has 2 output belts (75/s against 164.5/s needed), the copper cable blocks 3 (112/s against 267/s). Every item sits at about 36% of its demand, and robot brain 4 needs 2 advanced processing units each. A lane doubler spreads items over both lanes but adds no throughput. Without re-aiming output inserters or adding belts the module tops out near 0.09/s.

## Final KPI (milestone 88, world factorio-testworld)

Robot brain 4 output, measured by a steel chest at (638.5,244.5): 0.128/s steady over 1591 game seconds (1554 made in total). Target 0.2/s per module, so 64%.

| Step | Robot brain 4 /s |
|---|---|
| all routing placed (milestone 84) | 0.042 |
| spare producer belts merged, substations (85) | 0.063 |
| lane doublers on cable lines, sodium hydroxide voided (86) | 0.072 |
| output inserters re-aimed to both lanes (87, approved by Joseph) | 0.090 |
| electronic components trunks cross-linked (88) | 0.128 |

| KPI | Value (component area x 285..700, y -80..480) |
|---|---|
| Machines, electronics machine 3 / assembling machine 6 | 253 / 29 |
| Inserters, fast / long fast | 486 / 541 |
| Belts / underground belts (pieces) / splitters | 16377 / 616 / 109 |
| Pipes / pipe-to-ground | 1283 / 192 |
| Pumps | 6 |
| Super substations | 21, all on the one infinity accumulator network; 0 unpowered of 1596 consumers |
| Power, whole network, average over one minute | about 361 MW |

Items per second at the last measurement against the 0.2/s demand: tinned cable 115 (164.5), copper cable 177 (267), basic electronic components 121-135 (182), electronic components 92 (124), integrated electronics 44 (67), wafers 79 (121), solder 39 (62).

Tidy audit (step 4): no belt dead end lies away from an inserter (160 belt ends, all next to a pickup or a block row); the routes were validated with zero bounding-box collisions before each placement; no belt crosses a block. I did not re-route working trunks, because moving a loaded trunk risked stalling the module for no throughput gain.

Bottlenecks left, with fixes:
1. Tinned cable: the two cable input lines of the tinned block carry at most 150/s against 164.5/s needed, and some of its machines wait for cable. Fix: a third cable line into the tinned block, or a second tinned block.
2. Copper plate into copper cable: 3 cable machines wait for plate. Fix: a second copper plate tap on the wire blocks.
3. Electronic components and integrated electronics: starved by tinned cable, so processing board, processing unit and advanced processing unit follow. Fix with the tinned fix above.
4. Solder: one machine waits for solder alloy.
5. Heavy items on single trunks (basic electronic components 182/s needs three trunk belts at 75/s). Fix: parallel trunks for basic electronic components and electronic components.
6. By-products: sodium hydroxide (voided by two infinity chests), petroleum gas and nitrogen (infinity-pipe drains) must keep a sink, or the electrolysers, sweetening and nitrogen blocks stall.
