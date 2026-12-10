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
