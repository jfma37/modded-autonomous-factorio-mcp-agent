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

## Ratio audit and capacity fixes (milestone 89)

Goal: every component block must deliver what 0.2 robot brain 4 per second needs. A component counts as keeping up when the smallest of these covers the need:
- machine speed;
- input inserters;
- output inserters;
- the belt lanes between producer and consumer.

### How it was checked

1. **Inserter bench in the world.** Each inserter type was timed on a test bench for 60 game seconds, then the bench was removed. Hand size was 7 before the research and 8 after it.
2. **Script model** (`audit` + lane-level max-flow over the dumped entities):
   - per machine: the minimum of machine speed, input inserter flow (a max-flow over the inserters and the items they carry) and output inserter flow;
   - per item: a max-flow from the producer output inserters, over the belt graph (37.5/s per lane, side-loads onto one lane, splitters shared, undergrounds paired), to the consumer input inserters.
3. **Live statistics:** machine status sampled every game second, plus products finished, over 1000+ game seconds.

Research: `inserter-capacity-bonus-8` raised one level (stack bonus 6 → 7, bulk 17 → 20).

| Inserter (bench, items/s) | Hand 7 | Hand 8 |
|---|---|---|
| fast, belt → machine | 13.1 | 13.8 |
| long fast, belt → machine (2 tiles) | 11.9 | 12.9 |
| express, belt → machine | 30.0 | 32.0 |
| long express, belt → machine (2 tiles) | 30.0 | 32.0 |
| fast, machine → belt | 13.1 | 14.5 |
| long fast, machine → belt (3.2 tiles) | 8.1 | 9.1 |
| express, machine → belt | 26.2 | 28.2 |
| long express, machine → belt (3.2 tiles) | 17.5 | 19.2 |
| bulk express, belt → machine / machine → belt | | 45 / 33 |

### What the audit found (live, before the fixes)

Robot brain 4 ran at 0.15/s. Every item sat at about 73% of its need, and most machines were "output full". So the whole chain was being held back from the end, along this path:
- robot brain 4 waited for advanced processing units (32% of the time);
- advanced processing units waited for advanced processing boards (73%);
- the boards waited for integrated electronics (45%).

The script model showed six transport or inserter limits behind it:

| # | Limit | Cause | Fix (coordinates are tiles) |
|---|---|---|---|
| A | advanced processing board | 2 of 6 output inserters dropped boards onto the solder belts (owner blueprint) | re-aimed to the output rows 382/393; 6 of 6 machines run |
| B | tinned cable 137.5/s, gilded 13.8/s (need 164.5 / 14.4) | fast inserters cap a tinned machine at 13.8/s | 48 inserters → express at the same positions and vectors: tinned 30, gilded 3, copper cable outputs 15 |
| C | tinned cable belts 150/s, copper cable lanes 139/s | two output belts, one cable feed | third tinned row: 3 machines at (292..298,29), express inserters; tin from the row B tin belt (x 304), cable from a splitter on the gilded cable belt (305,37); output by row 26 → x 323 → splitter merge into the x 334 trunk at (334,48); the old lane doubler at x 304..306 removed |
| D1 | integrated electronics 49.5/s (need 67.2) | three of four producer columns side-loaded onto the same lane of x 375 | the x 373 and x 372 merges now cross under x 375 and side-load from the east (rows 115/116 and 119/120) |
| D2 | solder 51/s to boards (need 61.8) | the second solder row fed robot brain 4 only | splitter linking the two solder lines at (305..306,80) |
| D3 | silicon wafer 108.6/s (need 120.6) | two wafer rows side-loaded onto one lane twice | wafer row 4 now joins row 1 through a splitter at (324,124..125); wafer row 3 crosses under x 318 and side-loads from the east (rows 128/129) |
| D4 | basic electronic components 152.4/s (need 181.6) | five producer columns each reached a fixed subset of boards | 8 splitters at rows -5..-2, x 365..369, balance the five columns |
| E | robot brain 4 itself: one machine at exactly 0.2/s | no headroom | second robot brain 4 machine at (641,239), the four input belts extended (two undergrounds under the output column) |

No machine count was short for any component (every recipe had 60-80% use at 0.2/s). The shortfalls were all in inserters and belt lanes.

After A-E, robot brain 4 measured 0.19/s. Two more transport fixes followed:

| # | Limit | Cause | Fix |
|---|---|---|---|
| F | electronic components top rows (y 24/32) waited for tinned cable 75-84% | tinned row A output was short while row B was full | splitter at (306..307,21) balances the row A and row B outputs |
| G | processing boards waited for electronic components 54-98% | the splitter at (374,59.5) sent most electronic components to the advanced circuit board column | output priority of that splitter set to x 373, the processing board line |

### Measured after the fixes

| Window | Game seconds | Robot brain 4 /s (machine status) | Robot brain 4 /s (production statistics) |
|---|---|---|---|
| before (milestone 88 build) | 1208 | 0.15 | |
| after A-E | 1343 | 0.19 | |
| after A-G, 1 | 1325 | 0.21 | 0.213 |
| after A-G, 2 | 1318 | 0.20 | 0.207 |

The target of 0.2 robot brain 4 per second is met. The two robot brain 4 machines now work about 50% of the time, so there is headroom up to 0.4/s at that stage.

### Line balancing (need at 0.2 robot brain 4/s; before → after; measured in window "after A-G, 1")

| Item | Need /s | Machines | Machine cap /s | Inserter cap /s | Belt delivers /s (model) | Measured /s |
|---|---|---|---|---|---|---|
| copper cable | 266.9 | 25 | 400.0 | 359.3 → 383.7 | 234.9 → 266.9 | 276.0 |
| tinned copper cable | 164.5 | 10 → 13 | 240.0 → 312.0 | 137.5 → 312.0 | 130.0 → 164.5 | 171.8 |
| gilded copper cable | 14.4 | 1 | 24.0 | 13.8 → 24.0 | 13.8 → 14.4 | 12.7 |
| silicon wafer | 120.6 | 29 | 162.4 | 162.4 | 108.6 → 120.6 | 123.4 |
| solder | 61.8 | 9 | 90.0 | 90.0 | 51.0 → 61.8 | 63.2 |
| basic electronic components | 181.6 | 26 | 260.0 | 260.0 | 152.4 → 181.6 | 187.4 |
| electronic components | 124.0 | 28 | 160.0 | 160.0 | 124.0 | 130.5 |
| integrated electronics | 67.2 | 22 | 88.0 | 88.0 | 49.5 → 67.2 | 70.0 |
| processing electronics | 14.4 | 7 | 20.0 | 20.0 | 14.4 | 12.7 |
| wooden board | 20.8 | 2 | 32.0 | 28.7 | 20.8 | 21.7 |
| phenolic board | 12.8 | 1 | 16.0 | 14.4 | 12.8 | 13.0 |
| fibreglass board | 10.0 | 1 | 16.0 | 14.4 | 10.0 | 10.6 |
| basic circuit board | 20.8 | 8 | 32.0 | 32.0 | 20.8 | 21.6 |
| circuit board | 12.8 | 24 | 19.2 | 19.2 | 12.8 | 13.0 |
| superior circuit board | 6.4 | 12 | 9.6 | 9.6 | 6.4 | 7.5 |
| multi-layer circuit board | 3.6 | 6 | 4.8 | 4.8 | 3.6 | 3.1 |
| electronic circuit board | 20.8 | 8 | 32.0 | 27.5 | 20.8 | 21.7 |
| advanced circuit board | 12.8 | 20 | 16.0 | 16.0 | 12.8 | 13.0 |
| processing board | 6.4 | 10 | 8.0 | 8.0 | 6.4 | 7.4 |
| advanced processing board | 3.6 | 6 | 4.8 | 4.8 | 1.8 | 3.2 |
| electronic circuit | 20.8 | 4 | 32.0 | 32.0 | 20.8 | 21.7 |
| advanced circuit | 6.4 | 12 | 8.0 | 8.0 | 6.4 | 6.5 |
| processing unit | 1.6 | 5 | 2.0 | 2.0 | 1.6 | 1.7 |
| advanced processing unit | 0.4 | 4 | 1.1 | 0.5 | 0.4 | 0.4 |
| module case | 0.2 | 1 | 0.4 | 0.4 | 0.2 | 0.2 |

Notes:
- The model column for the advanced processing board (1.8) and the advanced processing unit inserter capacity (0.5) are model artifacts. The two advanced processing unit machines at (560,334) and (564,334) had no sampled board on their belts. The real machine maximum is 1.07/s.
- Gilded cable, processing electronics and multi-layer board measured 12.7, 12.7 and 3.1 in that window, then 14.8, 14.8 and 3.7 in the second. These machines were "output full" 25-40% of the time, so they follow demand, not supply.

### KPI (milestone 89, component area x 280..700, y -80..480)

| KPI | Value |
|---|---|
| Robot brain 4 /s | 0.21 and 0.20 (two windows of about 1320 game s), target 0.2 |
| Machines, electronics machine 3 / assembling machine 6 | 257 / 29 (was 253 / 29: +3 tinned cable, +1 robot brain 4) |
| Inserters, fast / long fast / express / long express | 452 / 532 / 43 / 14 (was 486 / 541 / 0 / 0) |
| Belts / underground belts (pieces) / splitters | 17134 / 650 / 121 (was 17049 / 634 / 109 in the same area) |
| Pipes / pipe-to-ground | 1289 / 193 |
| Super substations | 22; 0 unpowered of 1615 consumers; one network with the infinity accumulator |
| Occupied tiles / bounding box | 21939 / x 280..642, y -42..421 |
| Power, rated maximum in the area | 180.8 MW |
| Power, average | electronics machines 71.3 MW, assembling machines 13.5 MW, inserters 16.0 MW (network average, all machines of those types) |

### Bottlenecks left

1. Advanced processing board: 3.39 and 3.69/s against 3.6. The third machine of each row (x 471, rows 388 and 399) waits for integrated electronics 59-85% of the time. Fix: give the integrated electronics belt to those rows priority, or feed them from the other end.
2. Tinned cable machines wait for copper cable 24% of the time, and electronic components wait for tinned cable 18%. Both still deliver above need (172 and 130/s). These are the first limits above 0.2/s.
3. Copper cable row y -20: one machine waits for copper plate.

Scripts are in `agent/phase1/ratio_audit/` (see its README).

## Belt balancing and green circuit chain (milestones 90 and 91, 2026-12-11)

### What changed

- **Milestone 90, splitter balancing.** All 34 lane merges in the component area were listed:
  - 30 were rebuilt with splitters:
    - the 4 lane doublers of milestone 86 were removed;
    - 26 side-loads were replaced by 21 merge splitters.
  - The mixed belt at (546,340) stays on purpose.
  - The 2 stubs in the advanced processing board were removed in milestone 91.
- **Milestone 91, green circuit chain:**
  1. **Electronic circuit board.** Its 8 basic electronic component inserters are now express inserters. A fast inserter moves 13.8/s, and the machine needs 16/s. The two basic electronic component lines x453 and x454 are linked by a splitter at (453..454,232).
  2. **Copper cable.** 8 splitters at rows -9..-6 balance the five cable columns x306..310. Before, each consumer got only one producer row, so the basic circuit boards and tinned rows A and B ran short while the advanced circuit column backed up.
  3. **Copper plate.** 16 stray tin plates blocked the end of the copper plate belt at (300..303,-18). Because of them, the cable machine at (304,-20) had no plate 100% of the time. I removed them, and they have not come back.
  4. **Advanced processing board.** The drop stubs at (473,383) and (473,394) are removed, and the third machine of each row drops straight on its output row. The fixed blueprint book has the same fix.
  5. **Oxygen drain.** The infinity pipe at (75.5,342.5) had the level 50, which the game reads as 5000%, so it never drained. After hours of play the four 100,000-unit oxygen tanks were full, and the failure spread down the chain:
     - nitrogen plants stopped;
     - ammonia stopped and hydrogen backed up;
     - calcium chloride stopped;
     - silicon plates and wafers starved;
     - robot brain 4 fell to 0.17/s (measurement d6).

     The drain is now set to 0.2 (20%), like the other drains.
  6. **Tinned cable.** The splitter at (306..307,21) that balances tinned rows A and B now gives priority to its east output, x307. That trunk feeds the basic electronic components and the electronic components rows 24/32, which waited 58-99% of the time. The other output, x334, also gets row C's cable.

### Line balancing (need at 0.2 robot brain 4/s; four windows of about 1,350 game seconds each)

d5: after milestone 90 and fix 1. d6: after the cable balancer, with the oxygen tanks full. d7: after the oxygen drain fix. d8: after the tinned splitter priority.

| Item | Need /s | Machines | Machine cap /s | d5 /s (1367 game s) | d6 /s (1363 game s) | d7 /s (1346 game s) | d8 /s (1327 game s) | % of need (last) | Main wait (last window) |
|---|---|---|---|---|---|---|---|---|---|
| copper-cable | 266.9 | 25 | 400.0 | 278.55 | 237.50 | 279.84 | 281.07 | 105% | short of copper-plate 9% |
| basic-electronic-components | 181.6 | 26 | 260.0 | 191.92 | 164.52 | 187.71 | 191.93 | 106% | short of tinned-copper-cable 0% |
| tinned-copper-cable | 164.5 | 13 | 312.0 | 171.38 | 141.35 | 172.98 | 174.24 | 106% | short of copper-cable 31% |
| electronic-components | 124.0 | 28 | 160.0 | 129.55 | 108.91 | 129.03 | 131.40 | 106% | short of tinned-copper-cable 17% |
| silicon-wafer | 120.6 | 29 | 162.4 | 126.78 | 96.75 | 129.26 | 127.91 | 106% | short of silicon-plate 0% |
| integrated-electronics | 67.2 | 22 | 88.0 | 69.05 | 52.43 | 72.37 | 71.23 | 106% | short of tinned-copper-cable+silicon-wafer 0% |
| solder | 61.8 | 9 | 90.0 | 65.28 | 54.89 | 64.70 | 65.36 | 106% | short of solder-alloy 1% |
| wooden-board | 20.8 | 2 | 32.0 | 21.81 | 20.22 | 21.28 | 21.49 | 103% | short of wood 6% |
| basic-circuit-board | 20.8 | 8 | 32.0 | 21.82 | 20.18 | 21.28 | 21.49 | 103% | short of copper-cable 33% |
| cp-electronic-circuit-board | 20.8 | 8 | 32.0 | 21.93 | 19.41 | 21.24 | 21.90 | 105% | short of basic-circuit-board 5% |
| electronic-circuit | 20.8 | 4 | 32.0 | 21.94 | 18.75 | 21.24 | 22.05 | 106% | short of cp-electronic-circuit-board 0% |
| gilded-copper-cable | 14.4 | 1 | 24.0 | 16.39 | 11.94 | 16.36 | 15.27 | 106% | short of copper-cable 10% |
| processing-electronics | 14.4 | 7 | 20.0 | 16.41 | 11.98 | 16.36 | 15.28 | 106% | short of gilded-copper-cable+silicon-wafer 0% |
| phenolic-board | 12.8 | 1 | 16.0 | 13.91 | 12.06 | 12.95 | 13.55 | 106% | short of wood+resin 4% |
| circuit-board | 12.8 | 24 | 19.2 | 13.89 | 12.07 | 12.95 | 13.56 | 106% | short of phenolic-board 0% |
| cp-advanced-circuit-board | 12.8 | 20 | 16.0 | 13.83 | 11.93 | 13.01 | 13.56 | 106% | short of basic-electronic-components 0% |
| fibreglass-board | 10.0 | 1 | 16.0 | 10.08 | 9.30 | 10.55 | 10.58 | 106% | short of glass+plastic-bar 5% |
| advanced-circuit | 6.4 | 12 | 8.0 | 6.34 | 5.71 | 6.57 | 6.78 | 106% | short of copper-cable 0% |
| superior-circuit-board | 6.4 | 12 | 9.6 | 5.96 | 5.98 | 6.49 | 6.78 | 106% | short of fibreglass-board 0% |
| cp-processing-board | 6.4 | 10 | 8.0 | 6.09 | 5.48 | 6.56 | 6.78 | 106% | short of electronic-components 14% |
| multi-layer-circuit-board | 3.6 | 6 | 4.8 | 4.10 | 3.34 | 4.04 | 3.82 | 106% | short of copper-plate+gold-plate 0% |
| cp-advanced-processing-board | 3.6 | 6 | 4.8 | 4.08 | 2.74 | 4.07 | 3.82 | 106% | short of solder+basic-electronic-components+electronic-components+integrated-electronics+processing-electronics 0% |
| processing-unit | 1.6 | 5 | 2.0 | 1.52 | 1.38 | 1.64 | 1.69 | 106% | short of cp-processing-board 15% |
| advanced-processing-unit | 0.4 | 4 | 1.1 | 0.44 | 0.34 | 0.41 | 0.42 | 105% | short of processing-unit 59% |
| module-case | 0.2 | 1 | 0.4 | 0.22 | 0.17 | 0.21 | 0.20 | 100% | - |
| robot-brain-4 | 0.2 | 2 | 0.4 | 0.22 | 0.17 | 0.20 | 0.21 | 105% | short of advanced-processing-unit 47% |

The factory now runs at 0.21/s, and every item follows that demand, which is 106% of the 0.2/s need. Capacity is higher than that wherever outputs are often full: electronic circuit 32/s (154%), electronic circuit board 32/s, basic circuit board 32/s.

### Headroom by item: machine capacity against the need at 0.2/s

| Item | Machine cap / need | Limited in the world by |
|---|---|---|
| electronic circuit | 154% | demand (outputs full 29%) |
| electronic circuit board | 154% | demand (outputs full 25%) |
| basic circuit board | 154% | the copper cable belt into rows 201/208 (waits 33%) |
| advanced circuit | 125% | demand |
| processing unit | 125% | processing boards (waits 15%) |
| processing board | 125% | electronic components (waits 14%) |
| electronic components | 129% | tinned cable (waits 17%) |
| tinned cable | 190% | copper cable: one belt per tinned row A/B (waits 31%) |
| copper cable | 150% | copper plate (waits 9%) and demand |
| advanced processing unit | 268% | processing units (waits 59%) |

### KPI (milestone 91, component area x 280..700, y -80..480)

| KPI | Value |
|---|---|
| Robot brain 4 /s | 0.21 (window of 1,327 game s; production statistics 0.212), target 0.2 |
| Machines, electronics machine 3 / assembling machine 6 | 257 / 29 |
| Inserters, fast / long fast / express / long express | 444 / 532 / 51 / 14 |
| Belts / underground belts (pieces) / splitters | 17,074 / 632 / 147 |
| Lane merges (side-loads) | 2, both on purpose: the mixed advanced processing board and processing unit belt at (546,340) (was 34) |
| Occupied tiles / bounding box | 21,926 / x 280..642, y -42..421 |

### Bottlenecks left

1. **Tinned cable to the electronic components.**
   - Tinned rows A and B get their copper cable on one belt each. That is about 68/s for five machines, so the last two machines of each row wait.
   - The x347 trunk carries tinned cable to the basic electronic components and to the electronic components rows 24/32. It is at its belt limit.
   - Row C has spare tinned cable, but its belt reaches only the integrated electronics.
   - Fix: a second tinned trunk from row C to the electronic components rows, or a second copper cable belt into rows A and B.
2. **Basic circuit boards.** The last two machines of rows 201/208 wait for copper cable 33% of the time. The boards are still made at 103% of need.
3. **Copper cable machines** in rows -14 and -8 wait for copper plate 6-42% of the time.
