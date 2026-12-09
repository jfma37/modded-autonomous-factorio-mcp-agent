# Connecting the intermediate blocks: plan and build log

Goal: every intermediate product travels from the block that makes it to the blocks that use it, and the temporary input chests, infinity pipes and void chests are removed. Rates are per second for one module at 0.2/s (the "copies" of the [upstream analysis](upstream-analysis.md) times each block's full-rate input and output). Positions are the ports found in the live `factorio-testworld` (second smelting row already includes +25 y).

## Routing rules (same as the resource gathering work)

- Ultimate belts (75/s per belt), real `bob-ultimate-splitter` taps in front of every consumer input except the last, lines 8 tiles apart.
- Continuous pipe, `pipe-to-ground` only to cross a real belt or pipe, a Pump 4 (4800/s) at most every 200 tiles, powered by the substation chain.
- Routes stay in the free bands and gaps: the west gap (x below 2, lines at x -6, -14, ...; the water branch at x -2 stays), the east side (x above 240), and the horizontal bands y -62..-37, 36..69, 127..158, 216..248, 310..344 and below y 453. No line cuts through a block.
- Undergrounds only as 2-tile hops at real crossings.

## 1. Items (belts)

| # | Product | From (port) | To (ports) | Rate /s | Route |
|---|---|---|---|---|---|
| I1 | salt | salt (50.5, 434.5) | brine (68.5, 78.5 @ 415.5) 17.6; salt water electrolysis (29.5, 43.5 @ 250.5) 24.3 | 41.9 | short east leg to brine; tap west into the west gap, north to band y 216..248, east, enter from above |
| I2 | sodium bicarbonate | bicarbonate (119.5, 441.5) | carbonate (138.5, 154.5 @ 414.5) | 17.6 | band under row 4, one tap |
| I3 | sodium carbonate | carbonate (136.5, 424.5) | cobaltate (166.5, 182.5 @ 414.5) | 8.8 | short, same row |
| I4 | cobalt oxide | copper oxide (19.5, 127.5) | cobaltate (165.5, 183.5 @ 414.5) | 7.4 | west gap down, band under row 4, east (about 450 tiles) |
| I5 | limestone | CO2 and limestone (6.5, 440.5 and 441.5) | calcium chloride (110.5, 122.5 @ 250.5) 24.4; copper oxide (12.5, 27.5 @ 70.5) 3.7 | 28.1 | west gap north, two taps |
| I6 | calcium chloride | calcium chloride (108.5, 272.5) | titanium (150.5, 162.5 @ -34.5) 6.4; silicon plates (173.5, 185.5 @ -34.5) 18.0 | 24.4 | east side north, band y -62..-37, taps from above |
| I7 | carbon | carbon (207.5, 439.5) | aluminum (127.5, 141.5) 6.4; titanium (149.5, 163.5) 3.2; silicon plates (172.5, 186.5) 9.0 (all @ -34.5); copper oxide (11.5, 28.5 @ 70.5) 3.7 | 22.3 | east side north then band above row 1 (about 600 tiles); second branch west under row 4 and up the west gap to the copper oxide inputs |
| I8 | alumina | alumina (45.5, 88.5) | aluminum plates (128.5, 140.5 @ -34.5) | 12.8 | band y 36..69 east, then the band above row 1 |
| I9 | sodium hydroxide | salt water electrolysis (36.5, 310.5) | alumina (38.5, 52.5 @ 71.5) | 12.8 (block makes 24.3) | west gap north (about 250 tiles) |
| I10 | silicon plate | silicon plates (179.5, -13.5) | powdered silicon (59.5, 71.5 @ 70.5) | 2.9 | east side, band y 36..69 west |
| I11 | silicon powder | powdered silicon (65.5, 85.5) | silicon nitride (96.5, 108.5 @ 346.5) | 2.9 | west gap or east side down (about 270 tiles) |
| I12 | tin plate | tin (80.5, 95.5 @ 42.5) | solder (79.5, 91.5 @ 70.5) | 17.9 | short, band y 36..69 |
| I13 | lead plate | lead (114.5, 27.5) | solder (78.5, 92.5 @ 70.5) | 31.4 | short, band y 36..69 |
| I14 | iron plate | iron (61.5, 9.5) | steel (232.5 @ 414.5) | 0.4 | long, east side |

Ores, coal, stone and water are already real (resource gathering). Kept as decided: ammonium chloride (bicarbonate block, 119.5 or 120.5, 441.5) and sodium cobaltate (163.5, 429.5) sinks.

## 2. Fluids (pipes)

| # | Product | From | To | Rate /s | Route |
|---|---|---|---|---|---|
| F1 | pure water | pure water (7.5, 265.5) 504; carbonate (139.5, 440.5) 88; nitric chain (55.5, 344.5) 1.3 | salt water electrolysis (27.5, 248.5) 243; water electrolysis (56.5, 248.5) 174; brine (66.5, 413.5) 176 | 593 | pure water to both electrolysis blocks along band y 216..248; carbonate and nitric pure water to brine (same row) |
| F2 | chlorine | salt water electrolysis (26.5, 295.5) | HCl (89.5, 251.5) 347; plastic (116.5, 159.5) 217; gold (157.5, 250.5) 48 | 612 | HCl on the same row; plastic and gold via band y 216..248 |
| F3 | hydrogen | salt water electrolysis (26.5, 303.5) 243; water electrolysis (56.5, 285.5) 347; calcium chloride (112.5, 284.5) 245 | HCl (89.5, 248.5) 277; ammonia (30.5, 344.5) 529; copper oxide (31.5, 74.5) 18.4; H2O2 (83.5, 347.5) 4.5 | 829 | band y 310..344 collects the three producers; ammonia and H2O2 just below, copper oxide up the west gap |
| F4 | oxygen | water electrolysis (57.5, 299.5) 217; nitrogen (7.5, 369.5) 64; cobaltate (167.5, 440.5) 294 | sulfuric (90.5, 159.5) 207; nitric chain (51.5, 344.5 and 50.5, 356.5) 3.7; H2O2 (71.5, 344.5) 5.6; steel (233.5, 417.5) 2.0 | 218 used, 575 made | water electrolysis to sulfuric; nitrogen to nitric and H2O2; cobaltate to steel |
| F5 | hydrogen chloride | HCl (90.5, 289.5) 693 | calcium chloride (111.5, 248.5) 612; ferric chloride (133.5, 248.5) 79 | 691 | band y 216..248, short |
| F6 | nitrogen | nitrogen (7.5, 361.5) 256 | ammonia (30.5, 347.5) 220; silicon nitride (94.5, 344.5) 36 | 256 | row 3, band y 310..344 |
| F7 | ammonia | ammonia (31.5, 379.5) 441 | nitric chain (50.5, 347.5) 2.1; ammoniated brine (91.5, 413.5) 441 | 443 | band between row 3 and row 4 |
| F8 | hydrogen peroxide | H2O2 (74.5, 367.5) | nitric chain (50.5, 367.5) | 2.1 | short, same row |
| F9 | nitric oxide, nitrogen dioxide | nitric chain (50.5, 351.5), (50.5, 362.5) | same blueprint (50.5, 358.5), (50.5, 369.5) | 2.1 each | internal loops of the owner's design, closed with short pipes |
| F10 | brine | brine (69.5, 434.5) 176 | ammoniated brine (101.5, 418.5) | 176 | short, same row |
| F11 | ammoniated brine | ammoniated brine (92.5, 444.5) 176 | bicarbonate (112.5, 416.5) | 176 | short, same row |
| F12 | carbon dioxide | CO2 and limestone (7.5, 443.5) 702; carbonate (138.5, 426.5) 220; cobaltate (166.5, 432.5) 221 | CO2 oil (37.5, 163.5 and 56.5, 165.5) 227 from the first; bicarbonate (112.5, 413.5) 441 from the second and third | 668 used, 1143 made | CO2 oil: west gap north (about 280 tiles); bicarbonate: short, same row |
| F13 | sour gas | basic oil (14.5, 205.5) 323; CO2 oil (58.5, 195.5) 114 | sweetening (68.5, 79.5 @ 159.5) | 437 | band y 216..248, short |
| F14 | petroleum gas | sweetening (75.5, 159.5) 434 | plastic (117.5, 184.5) | 434 | short |
| F15 | hydrogen sulfide | sweetening (72.5, 159.5), (74.5, 161.5) 325 | sulfuric (89.5, 162.5) 103 | 103 used | short |
| F16 | heavy oil | CO2 oil (58.5, 209.5) 273 | resin (139.5, 159.5) 188; wood (160.5, 159.5) 84 | 272 | band y 127..158 or 216..248 |
| F17 | sulfuric acid, ferric chloride, nitric acid | outputs for the component blueprints (not built) | | 104, 79, 2.0 | stay as temporary outputs |

Light oil (182/s) keeps burning in the flare stacks as decided.

## 3. Surplus co-products with no consumer yet (need your choice)

Each of these is made together with something the chain needs, so it is produced even when nothing takes it. Without an outlet the producing block stops, and its useful outputs stop with it.

| Co-product | Made /s | Used /s | Left over /s | Where it comes out |
|---|---|---|---|---|
| carbon dioxide | 1143 | 668 | about 475 | CO2 and limestone drain (7.5, 443.5) |
| oxygen | 575 | 218 | about 357 | cobaltate drain (167.5, 440.5), nitrogen (7.5, 369.5) |
| hydrogen sulfide | 325 | 103 | about 222 | sweetening drains (72.5, 159.5), (74.5, 161.5) |
| sodium hydroxide | 24.3 | 12.8 | about 11.5 | salt water electrolysis sink (36.5, 310.5) |

## 4. Temporary sinks, by group

- Intended, stay: ammonium chloride, sodium cobaltate, light oil flares.
- Product is fully routed, remove: sodium carbonate (136.5, 424.5), cobalt oxide (19.5, 127.5), alumina (45.5, 88.5), powdered silicon (65.5, 85.5), calcium chloride (108.5, 272.5), limestone x2 (6.5, 440.5 and 441.5), salt (50.5, 434.5), bicarbonate (one of 119.5 or 120.5, 441.5), lead (114.5, 27.5), plus all infinity input chests and pipes of sections 1 and 2. A single-product output with consumers only backs up when full, so it needs no sink.
- Product goes to component blueprints that are not built, keep until then: copper plate (14.5, 28.5, 42.5 @ 35.5 and 20.5, 127.5), iron plate, tin plate, solder (85.5, 91.5), silicon plate, aluminum (134.5, -19.5), titanium (156.5, -25.5), silver and glass (105.5, 96.5), gold (166.5, 285.5), plastic (122.5, 185.5), resin (144.5, 177.5), wood (165.5, 169.5), silicon nitride (102.5, 361.5), steel (232.5, 420.5), carbon (207.5, 439.5), and the sulfuric, ferric chloride and nitric acid drains.
- Surplus co-products: see section 3.

## 5. Build order (one Save as and one commit per step)

1. Pure water and salt: pure water, salt, brine (F1, I1).
2. Electrolysis products: chlorine, hydrogen, oxygen (F2, F3, F4), removing their drains.
3. Nitrogen group: nitrogen, ammonia, hydrogen peroxide, the nitric chain loops (F6 to F9).
4. Soda chain: CO2, brine, ammoniated brine, bicarbonate, carbonate, cobalt oxide, cobaltate (F10 to F12, I2 to I4).
5. Hydrogen chloride, calcium chloride, limestone, ferric chloride (F5, I5).
6. Oil chain: sour gas, petroleum gas, hydrogen sulfide, heavy oil (F13 to F16).
7. Smelting inputs: carbon, calcium chloride, alumina, sodium hydroxide (I6 to I9).
8. Silicon plate and powder, tin and lead to solder, iron plate to steel (I10 to I14).
9. Final check: every block works, per-block rates, remaining temporary entities listed, README and TIMELINE updated.

After each step: all machines of the factory still working, every changed input carries only its product, measured rate at the consumer equals nominal, plain Save every 10 minutes, Save as and commit to `main`.

## Progress

### Step 1: pure water and salt (done 2026-12-09, Save as `connections 1 pure water and salt`)

- **Pure water pipes (F1 partly).** Four routes, 428 entities, one Pump 4 at (29.5, 391): pure water output (7, 265) to salt water electrolysis (27, 248) and water electrolysis (56, 248) along y 240/241 in the free band, and to brine (66, 413) down the west gap (x -9) and along the band between rows 3 and 4. The carbonate pure water output (139, 440) joins brine from the south band through the gap x 132 (hop under the water pipe). The 5 infinity pipes were replaced.
- **Salt belt (I1).** From the salt block output (50.5, 433.5) west to the gap x 40.5, north to a splitter at (41, 408.5): one side east along y 407.5 to a splitter at (74, 414.5) that feeds the two brine inputs; the other side north, west along y 385.5 to the gap x 22.5, north to y 244.5, east and down x 36.5 to a splitter at (37, 249.5) feeding the two salt water electrolysis inputs. 302 entities, undergrounds only under pipes and belts. The salt sink and the 6 salt input chests with their loaders were removed.
- **Check.** Pure water made 1581/s and used 1219/s, salt made 67.6/s and used 66.2/s (electrolysis 38.5 + brine 28 at full rate), brine 280/s, all machines of the three blocks working. At 0.2/s the consumers draw only part of this (pure water 504 from the block, salt 41.9).

### Step 2: chlorine, hydrogen, oxygen (done 2026-12-09, Save as `connections 2 chlorine hydrogen oxygen`)

- **Chlorine (F2).** Main lane from the salt electrolysis output (26, 295) west to x 23, south to y 319, east to the gap x 86, north to y 176, east to the plastic input (116, 159); branches to the HCl input (89, 251) and along y 244 to the gold input (157, 250). 3 routes, 362 entities, one Pump 4.
- **Hydrogen (F3).** Collector lane y 313 joins the three producers (salt electrolysis, water electrolysis, calcium chloride); taps to ammonia (30, 344), H2O2 (83, 347), HCl (89, 248); a trunk up the gap x 84, west along y 150 and down x 34 to the copper oxide input (31, 74), 2 Pump 4. 523 entities.
- **Oxygen A, B, C (F4).** A: water electrolysis to sulfuric via the gap x 82 (193 entities, 1 pump). B: nitrogen block to the two nitric inputs and H2O2 (140 entities). C: cobaltate block to the steel input along y 453 and x 236 (192 entities, 1 pump). Each line ends in a surplus stub drain (infinity pipe, at-most) after the last consumer. 19 temporary infinity pipes replaced.
- **Check.** HCl block 12/12 working, sulfuric, steel, plastic, gold, copper oxide working. H2O2 and the nitric chain still wait for the nitrogen block (nitrogen has no consumer yet, so the nitrogen block, which also makes the oxygen, is throttled): step 3.
- **Lesson.** A 0% "exactly" drain at the end of a consumer line starves the consumers (pipe level near zero never fills a machine box). Stub drains use "at-most" to keep a line level.

### Step 3: nitrogen group (done 2026-12-09, Save as `connections 3 nitrogen group`)

- **Nitrogen (F6)**: from (7, 361) up the west edge, east along y 341 above the row to the ammonia input (30, 347), and on to silicon nitride (94, 344). 107 entities, several short hops under the oxygen and hydrogen lines.
- **Ammonia (F7)**: from (31, 379) east along y 382, up the gap x 42 to the nitric chain input (50, 347), and a branch along y 382 and down x 91 to the ammoniated brine input (91, 413). 128 entities.
- **Hydrogen peroxide (F8)**: from (74, 367) below the nitric chain and up the gap x 44 to (50, 367). 63 entities.
- **Nitric loops (F9)**: nitric oxide (50, 351) to (50, 358) and nitrogen dioxide (50, 362) to (50, 369), 13 entities each, closed with pipes inside the gap and a hop under the oxygen line.
- **Pure water (F1 rest)**: the nitric chain pure water output (55, 344) goes east on y 343, down x 63 with a hop under the H2O2 and ammonia lines, and joins the pure water line to brine at (62, 395). 56 entities.
- **Check**: nitrogen, ammonia, silicon nitride, brine and ammoniated brine blocks working; the nitric chain starts once its oxygen and H2O2 arrive (nitric acid made).
- **Lesson**: the router must never re-enter a tile of its own route (a hop landing was reused and created a pipe on a pipe-to-ground, which broke the nitric oxide loop). Fixed by hand; one similar overlap in the oxygen A line at (82, 159) works and is left as it is.

### Step 4: soda chain (done 2026-12-09, Save as `connections 4 soda chain`)

- **Pipes (F10, F11, F12).** Brine (69, 434) to ammoniated brine (101, 418) via y 453 (95 entities); ammoniated brine (92, 444) to bicarbonate (112, 416) with one hop under the brine line (50). CO2 from carbonate (138, 426) and cobaltate (166, 432) to bicarbonate (112, 413), with a surplus stub drain after the tap (99 entities). CO2 from the limestone block (7, 443) up the west gap x -13 (hops under the resource rows), along the band y 216..218 to the CO2 oil block: tap to (37, 163) from the west at x 27, end at (56, 165) from the east at x 60, stub drain at (70, 216); 444 entities, 2 Pump 4. 688 entities total.
- **Belts (I2, I3, I4).** A new belt router (A* on the tile grid, undergrounds up to 23 tiles) with splitters placed by hand. Bicarbonate (119, 440) to a splitter at (136.5, 412) feeding the two carbonate inputs (138, 414) and (154, 414). Sodium carbonate (136, 424) to a splitter at (158, 436.5) in the gap between the two blocks; cobalt oxide (19, 127) to a splitter at (163, 436.5), 479 tiles through the west gap and the south band; four short lanes feed the four cobaltate inputs (165, 166, 182, 183 @ 414). 766 entities.
- **Check.** Brine, ammoniated brine, CO2 and limestone, cobaltate working; bicarbonate and carbonate settle after the belts fill; the nitric chain runs flat out because its nitric acid drain is an unlimited sink (expected, not a fault).
- **Lesson.** An output loader (mdrn-ultimate-loader, type input) does not push into a belt in place of its chest: remove the loader as well and let the block's own belt run on.

### Steps 5 and 6: HCl, limestone and the oil chain (done 2026-12-09, Save as `connections 6 hcl limestone oil`)

- **HCl (F5).** From (90, 289) via (104, 292) and (104, 245) to calcium chloride (111, 248), with a tap to ferric chloride (133, 248). 99 entities.
- **Limestone (I5).** Two block belts at (7, 440) and (7, 441) (loaders removed) merge and run north to a splitter at (3, 420.5): one branch to calcium chloride (110, 251) along the west gap and row y 229, the other up the west gap to a splitter at (20, 63.5) that feeds the two copper oxide inputs (12, 71) and (27, 71). 359 entities, 25 underground pairs.
- **Oil (F13 to F16).** Sour gas from (14, 205) down to y 221, east, and up to the sweetening input (79, 159) with the extra input (68, 159) tapped by a plain pipe, plus the tap into the CO2 oil block (58, 195) (208 entities, Pump 4 as planned). Petroleum gas (75, 159) to plastic (117, 184). Hydrogen sulfide (72, 159) to sulfuric acid (89, 162). Heavy oil (58, 209) along y 142 to resin (139, 159) and wood (160, 159). 529 entities total.
- **Left as is.** The second hydrogen sulfide port inside the sweetening block (74, 161) stays a drain (option A).
- **Lesson.** Two consecutive hops with a shared tile let the builder overwrite the landing; a pairing check on the planned pipe-to-ground list (each in-end must meet an out-end of opposite direction) catches it. One stray end at (62, 209) was removed by hand.

### Steps 7 and 8: smelting inputs and the last item belts (done 2026-12-09, Save as `connections 8 smelting inputs and last belts`)

- **Calcium chloride (I6).** From (108, 272) east along the band y 229 to a line at x 262 up the east side to a trunk on y -40 flowing west, with real splitter taps to the four inputs (185, 173, 162, 150 @ -34), 415 tiles of trunk plus short branches.
- **Carbon (I7).** A splitter at the carbon output (207, 443.5) sends one branch east and north to a trunk on y -48 (x 270 up the east side) feeding the six inputs at 186, 172, 163, 149, 141 and 127, and the other branch west under row 4 and up the west gap (x -14, -16) to a trunk on y 56 that feeds the two copper oxide inputs (11, 71) and (28, 71).
- **Alumina (I8).** From (45, 88) north-west to the band y -41 and east to a trunk on y -56 feeding the two aluminum inputs at (128, -34) and (140, -34).
- **Sodium hydroxide (I9).** From (36, 310) up the west gap (x -22) to a trunk on y 46 feeding the two alumina inputs (38, 72) and (52, 72). A priority splitter at (46.5, 46) gives the consumers first call and sends the rest to an infinity chest set to keep 0 sodium hydroxide (option A: the surplus has to leave, otherwise the electrolysis block stops and takes chlorine and hydrogen with it). A void chest at the end of the loader passed only about 5 items per second and held the block at 18 crafts per second; with the infinity chest it reaches 38 crafts per second.
- **Silicon plate, powder, tin, lead, iron (I10 to I14).** Silicon plate (179, -14) to the two powdered silicon inputs via a trunk on y 56; powdered silicon (65, 85) down the west gap to a trunk on y 334 feeding the two silicon nitride inputs (96, 347) and (108, 347); tin and lead to the four solder inputs (tin straight down, lead by a trunk on y 48 with one tap); iron (61, 9) along y 40, the east side (x 278) and y 405 to the steel input (232, 415). 1,124 entities.
- **Second limestone input of calcium chloride.** Step 5 fed only the first input (110, 251); the second input (122, 251) still had its temporary chest. Added a splitter at (107.5, 229) on the limestone line with a branch on y 228 and one hop down to (122, 251). 21 entities. After this no temporary input chest or input pipe is left in the world; the remaining voids and drains are the intended ones (component products, ammonium chloride, sodium cobaltate, surplus CO2, oxygen, hydrogen sulfide, sodium hydroxide, light oil flares).
- **Re-routed limestone (I5b).** The step 5 limestone line to copper oxide never delivered: its first hop landed turning at (-5, 62) (an underground exit cannot turn) and a second hop at x 2 spanned the salt line's underground belts. Re-planned with a router that checks underground belts (no turning at a landing, no hop endpoint inside another hop on the same axis, no hop over another underground belt on that line). 164 entities.
- **Check.** A world-wide scan pairs every underground belt: 370 entities, 184 pairs, 0 hop conflicts. Two unpaired inputs, (19, 121) and (119, 436), are part of the owner's blueprints and were left alone.
- **Lessons.** (1) A router waypoint that lands on a hop exit must not turn there. (2) Underground belts of opposite direction on the same line break pairing when one sits inside the other's span; the planner now reads every underground belt of the world before routing. (3) A shared output with two consumers needs the surplus drain behind the last consumer, as the sink stays part of the design.

### Step 9: everything re-laid as tidy lanes (done 2026-12-09, Save as `connections 9 tidy lanes`)

The owner found the step 1 to 8 routing messy (each line routed on its own, bends everywhere) and asked for the same style as the resource gathering: fixed lanes, straight streets, splitter taps, easy to extend when the factory scales. All 8,472 connection entities were removed (the blueprints, the ore, water and crude lines, the intended sinks and the port drains stayed) and every network was rebuilt from one plan: 9,662 entities (6,070 belts, 244 underground belts, 25 splitters, 3,208 pipes, 108 pipe-to-ground, 7 Pump 4), 5 surplus drains and the sodium hydroxide sink.

![Lane layout](connection-lanes.png)

Picture: orange belts, green pipes, red underground belts, yellow splitters, pale green pipe-to-ground, blue pumps, grey blocks, dark blue ore and water lines.

**Layout rules.**

- Each network has its own street (a straight vertical run) and its own lane (a straight horizontal run in the band above the consumers). Consumers are fed by real splitter taps on the lane; the last consumer is the lane end.
- Streets are bundled side by side at pitch 2 (pipes need one free tile from any other fluid). The order inside a bundle is chosen so that lanes leaving a bundle do not cross the others; where a crossing cannot be avoided, the whole bundle is crossed by one underground pass instead of one per line.
- Where an ore input sits right next to a carbon input (titanium, silicon plates, copper oxide), a tap from one side cannot reach it, so the lane ends in a tee: an S-facing splitter with one leg going west and one going east.
- Fluid ports approached by a pipe-to-ground pair may use the port tile itself as the pair end, which keeps the short port branches straight.

**Streets and lanes.**

| Network | Street | Lane (consumers) |
|---|---|---|
| Limestone | west street x -10 | y 55 (copper oxide 12, 27) |
| Limestone to calcium chloride | west street x -6 | y 235 (110, 122) |
| Carbon to copper oxide | west street x -12 | tee at x 19, y 47 (11, 28) |
| Salt | west street x -14 | y 243, splitter at (37, 249) (29, 43); brine branch x 60, y 392 (68, 78) |
| CO2 to CO2 oil processing | west street x -8 (pipe) | y 152 (37, 56), drain at (61, 152) |
| Carbon to the smelting row | east bus x 238 | y -56, tees for silicon (179), titanium (156) and aluminum (134) |
| Alumina | east bus x 237 | y -48 (140, 128) |
| Calcium chloride | gap x 104, east bus x 236 | y -44, tees for silicon (179) and titanium (155) |
| Iron | y 45, east bus x 240 | y 405 (steel 232) |
| Sodium hydroxide | gaps x 47, 62, 56 | y 55 (52, 38), sink at the lane end (34, 55) |
| Silicon plate, lead, tin | x 179, x 114, x 80 and 95 | y 47 (71, 59), y 55 (92, 78), straight drops |
| Silicon powder | y 134, street x 130 | y 334 (108, 96) |
| Cobalt oxide | y 130, street x 190 | y 394 (183, 165) |
| Bicarbonate, sodium carbonate | x 132, x 158 | y 396 (138, 154), y 398 (166, 182) |
| Chlorine | x 24 | y 146 (plastic 116); y 240 (HCl 89, gold 157) |
| Hydrogen | x 22 north and south, x 85 | collector y 316; y 136 to copper oxide; x 30 ammonia; x 85 HCl and H2O2 |
| Pure water | x 4 | y 245 (27, 56); y 330, x 64, y 396 (brine 66); carbonate and nitric outputs join |
| Oxygen A, B, C | x 82; x 3 and 44; y 446 and x 234 | y 151 (sulfuric 90); y 342 (nitric 51, 50, H2O2 71); steel 233; drains at each lane end |
| Nitrogen, ammonia, H2O2 | x 6; y 382 and x 42; y 376 and x 46 | y 340 (30, 94); ammoniated brine 91, nitric 50; nitric 50 |
| Oil chain | sour gas y 218 and x 66; heavy oil x 64 | heavy oil y 149 (139, 160); petroleum gas y 153 (plastic 117); hydrogen sulfide y 157 (sulfuric 89) |
| Soda chain fluids | short | brine y 449, ammoniated brine y 446, CO2 y 406 (bicarbonate 112, drain at 109) |

**Check.** Planned layout validated before building (no overlap, no belt feeding another network, every underground and pipe-to-ground paired, no pipe touching another fluid). In the world: every pipe network holds exactly one fluid and every port is filled, all underground belts pair except the two owner's blueprint ones, every source belt is fed by its block, and all 40 blocks have working machines. Machines that wait are the ones fed below their full rate at 0.2/s (plastic waits on petroleum gas, the sweetening on sour gas).

**Lessons.** (1) Planning every network as a lane and street first, then all the drops last, lets each drop pass under the lanes it crosses with one underground pair. (2) Sixteen belts of the old cobalt oxide line at x 5 (y 217 to 231 and 386 to 387) were empty and had been counted as ore line; they were found by the underground pairing scan and removed. (3) The carbonate output starts one tile further east than recorded (137, 424): the block belt turns there.
