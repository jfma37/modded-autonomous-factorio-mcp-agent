# Stage 2 run 6 save: which input starves the robot brain (read-only diagnostic, 2026-12-17)

Copy of `factorio-testworld-v2-stage2-run6` (loaded from a scratch copy; `v2`, `stage2-run6` and `before-run-6` are byte-identical by md5 before and after, backup in `factorio-test/saves/backup-2026-12-17-diag-run6/`, so there was nothing to restore). Same method as diag-run5: crude top-up and void-chest clearing every 10 game s, 5 min warm-up, then 20 one-minute windows with per-tick meters on all 98 feeds and a status sample every 6 ticks on all 3,295 machines. Added: per-second probe of the 6 brain assemblers, per-machine status of the 490 machines of the brain chain (5 min), per-recipe fluid contents. Server killed, nothing saved, nothing committed.

## Answer in five lines

1. **First short input: `bob-advanced-processing-unit` (APU) at brain assemblers 2 and 5, not solder.** Per-second probe (900 s, 6 brains): brain (225,860) has APU below the recipe amount (2) in **890/900 s** and works 7 % of the time; brain (231,860) 555/900 s (working 81 %); brain (225,858) 40/900 s. The other three work 100 %. **Solder was never below 5 in any brain in 900 s** (mean 12-13 in stock); processing unit mean 6.6-7.8, module case about 5. The "solder 349/720" of the end probe was a snapshot artefact.
2. **Walking the APU back (per machine; the last machine of every line starves first):** APU (8): last two (206,865), (212,866) miss processing-unit 35 %. Processing unit (21): last of each column (185,886) 84 %, (191,884) 52 % miss advanced-circuit. Advanced circuit (51): last 6 of column x=152 miss cp-advanced-circuit-board 3-100 %. cp-advanced-circuit-board (84): 12 tail machines miss bob-electronic-components 6-98 %. bob-electronic-components (114): 5 machines at (252-258, 642-647) miss **plastic-bar** 5-90 %. plastic-bar (34): **12 machines at the tail of two columns (x=270.5, y 478-494 and x=279.5, y 479-495) miss `petroleum-gas`**, 3.4 % rising to 12.9 % down each column, never output-blocked. Nothing before this point is short: it is the first short input, and it is a fluid.
3. **Petroleum gas feed 547 is empty** (fill 0.017 for the whole run, segment 16989, 104 of 6,400); siblings 549 and 551 sit at 0.96. At the boundary, four `bob-pump-4` at (120.5/122.5/124.5/126.5, 407) take PG from **one stage 2 trunk (segment 18168, 906 of 22,900 = 4 % full)**. The trunk is drained: PG made 2,220 /s = PG used 2,220 /s, **need 2,267 /s (-2.1 %, about -47 /s; at feed 547 about -65 /s)**. The shortage lands on the pump that gets the least, feed 547.
4. **What-if (copy only):** baseline 58.6 brains/min = **0.977 /s** (23 windows). PG injected **into the feed 547 segment** (+80 /s at (120.5,408.5)): plastic-bar PG shortage 2.9 % -> 0.0 %, brains **60.25 (8 min) and 59.9 (12 min) = 1.000 /s**. +50 /s into the trunk instead: PG shortage 2.9 % -> 1.0 %, 59.3 /min (0.988 /s), most of it goes to pumps 549/551. Voiding the H2S segment (copy only) frees the sweetening machines: 60.2 /min (1.003 /s) over 9 min.
5. **Most likely single fix: more petroleum gas at stage 2 (about +60 PG/s, +5 %), by relieving the by-product limits of the oil chain** (section 3), and not leaving feed 547 as the last tap on the pump row. Iron, tin and solder are not the limiter this run.

## 1. Brain assemblers (per second, 900 s)

| brain | working | missing | APU mean in stock | solder mean | PU mean |
|---|---|---|---|---|---|
| (225,856) | 100 % | | 3.96 | 12.0 | 6.6 |
| (225,858) | 100 % (APU < 2 for 40 s) | | 3.39 | 13.0 | 7.0 |
| **(225,860)** | **7 %** | **APU 93 %** (890 s) | **0.39** | 13.2 | 7.8 |
| (231,856) | 100 % | | 4.34 | 13.0 | 7.0 |
| (231,858) | 100 % | | 4.17 | 13.0 | 7.0 |
| **(231,860)** | 81 % | **APU 19 %** (555 s) | 1.37 | 12.6 | 6.9 |

APU made 1.956 /s (need 2.0), 8 machines, capacity 2.13, 91.7 % working; the 2 tail machines miss processing-unit. With PG fixed the tail machines still miss 24 % and brain 2 is still 11 % working: the chain sits at exactly 1.0 /s with 5 % margins and no reserve.

## 2. Solder / tin (Q2)

- Lead is not in the recipe (`bob-solder-alloy` = 1 copper + 9 tin + 1 silver). **Tin total delivered 528.3 of need 540.4 /s = 0.978, silver 0.977, copper 0.978: the same as the brain throttle.** Per feed: tin 498/499 deliver 21.8/23.6 of 30.5 (0.72/0.78, flowing, not backed up), balanced by tin 501-506 at 32.0 each (1.05); 508 0.93; 511 0.93 (backed up). Lane fill at the boundary tile and the tile before is in `feeds_table.md` (all feeds); no feed is empty on both lanes while its consumers starve.
- Consumers: `bob-solder-alloy` (42) short tin 0.8 %, `bob-solder` (34) short solder alloy 2.6 % (tail machines (240,549) 18 %, (264,549) 21 %, (256,542) 14 %); solder reaching the brains is never short. **Solder chain: not short.**
- Iron feeds 542/543: 58.2 of 59.4 (0.979), 43.5 of 44.6 (0.976), both backed up or flowing.

## 3. Oil chain (Q3)

`bob-carbon-dioxide-oil-processing`: 8 machines, 4.82 crafts/s, working 86.3 %, **full_output 13.7 %, never input short** (CO2 200/200, crude 400/400 in every sample). Output side: heavy-oil mean 149 (max 179), light-oil 0.1, sour gas 9. **It is blocked by heavy oil, a by-product with no spare sink** (`bob-synthetic-wood` takes 40 heavy per craft, heavy-oil feeds 545/546 are full). The 0.960 of need is that blocking.

Does it limit anything downstream? Only through light oil and sour gas, that is PG:
- Light oil: CO2-oil 40 + advanced oil 45 per craft. `light-oil-cracking` (26) is **light-oil short 7.6 %** (97 % of samples below the recipe amount, mean 15.8 of 30). Each lost CO2-oil craft is -40 light = about -27 PG.
- Sour gas: `bob-petroleum-gas-sweetening` (22) is output-blocked 8.1 %: its **H2S output (500 mean, 1000 full) backs up because `bob-sulfur-3` (7) is 14.8 % output-blocked by sulfur surplus** (sulfur is only consumed by sulfuric acid). Sweetening is the largest PG source (1,395 PG/s of 2,220) and is capped by how much sulfur the factory burns. In the what-if, voiding H2S: sweetening 94-100 % working, brains 1.003 /s.
- Beyond PG: plastic-bar (34) short PG 2.9 %; resin (`bob-resin-wood`, synthetic wood on heavy oil) is not PG-fed: short wood 0.6 %; phenolic board 65 % working, 30 % output-blocked (surplus); circuit board 93.1 % working (0.979 = the throttle). **Only plastic-bar (via PG) is limited by the oil chain.**

## 4. Iron columns x=370 / x=376 and the distributor (Q4)

- 108 furnaces, capacity 135.0 /s, crafts 126.4 /s (0.936 working). The 4 other columns 0 % blocked. Column x=369.5: last furnaces (y 81.5, 87.5, 90.5, 93.5) output-blocked 80 / 100 / 56 / 100 %; column x=375.5 (y 78.5, 84.5, 90.5, 93.5) 80 / 100 / 100 / 60 % (1-min probe; 100/98/71/38 % in the run).
- **This is surplus, not a shortage:** iron made 126.4 /s = iron used (factory 101.7 + stage 2 consumers about 24.4 = 126.1); capacity is 6 % above use. Electronic circuit short iron only **1.5 %** (9.7 % in run 5). Feeds 542/543 get 0.979/0.976 of need.
- Layout: ore belts x=346.5, 359.5, 372.5 are full dead ends; plate output belts are x=340.5, 352.5/353.5, 365.5, **366.5 (column 369.5)** and **378.5 (column 375.5)**. Belt 366.5 runs full (4/4 per lane from y=90) to (366.5,101.5), west to (360.5,101.5), south to the splitter (361.0,105.5). Belt 378.5 (lane 1 fills at the tail, lane 2 0-1 to y=93) goes underground (378.5,96.5 to 102.5), west at y=103.5, underground to (361.5,103.5), south into the same splitter column. At y=103.5 the inputs carry **8.0 (lane 1) / 10.6 (lane 2) /s at x=360.5-361.5 against 11.2 / 11.2 at x=356.5-359.5**. The splitter column x=360-362, y 105-111 is full (3,3,3,3,2,2,2,2) and the five small consumers behind it are backed up, so these two belts cannot deliver more: the unused surplus is what blocks the 8 tail furnaces. Not the limiter this run.

## 5. What-if table (copy only, brains per game minute)

| test | per minute | mean | /s |
|---|---|---|---|
| baseline (23 windows) | 59,60,58,58,59,58,58,58,60,60,57,59,60,57,59,58,60,58,58,58, 61,57,60 | 58.6 | 0.977 |
| PG +50 /s into trunk (120.5-126.5, 405.5) | 58,58,59,61,59,60,59,60,59,60 | 59.3 | 0.988 |
| **PG +80 /s into feed 547 segment (120.5,408.5)** | 59,61,63,58,60,59,60,62 and 59,60,59,61,60,60,59,60,61,60,59,61 | 60.25 / 59.9 | **1.000** |
| void H2S segment (500-1,050 /s) | 62,59,59,60,60,61,61,59,61 (min 10-12: PG overshoot, plastic blocked) | 60.2 | 1.003 |

## Most likely single fix

Add about +60 PG/s (5 % of the 2,267 PG/s used) at stage 2 by relieving the by-product backing-up: give `bob-hydrogen-sulfide` a void (like the existing oxygen / hydrogen / carbon dioxide / steam voids) or more sulfur consumption, so the 22 sweetening machines (capacity 1,519 PG/s, running 1,395) stop being output-blocked 8 %; optionally a heavy-oil void for the 8 CO2-oil refineries. Then check the boundary pump row: 4 pumps on one trunk, feed 547 is the last tap.

## Limits

- Brain rate noise is +-1.5 /min per window; only means over 8 or more windows are compared (+-0.5). The three what-ifs agree (59.9-60.25) and exceed the baseline (58.6) by 1.3-1.6 /min.
- The H2S void also drained sulfur-3's input (50 % input short): a what-if artefact. The PG at feed 547 is the cleaner test.
- Per-machine statistics are 5-minute samples; the chain is a pull system, so every group sits at 0.977 of its design rate with 5-8 % idle: group totals alone do not show the origin, per-machine tails do.
- `need` per feed = design / 1.05; fluid feeds are judged by fill, not flow.

Files: `analysis.json`, `rows/row_01..20.json`, `feeds_table.md` (belt feeds with lane fill), `groups_table.md`, `machines_chain.json` (490 machines), `machines_pgchain.json` (same, PG fixed), `pg_segments.json`, `belts_iron.json`, `trace_out.json`, `iron_probe.json`, `whatif_*.json`, `scripts/`.
