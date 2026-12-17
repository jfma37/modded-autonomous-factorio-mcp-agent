# Stage 2 run 5 save: which of the 98 feed points is short (read-only diagnostic, 2026-12-17)

Copy of `factorio-testworld-v2-stage2-run5` (originals byte-identical, backup in `factorio-test/saves/backup-2026-12-17-diag-run5/`). Crude top-up and void-chest clearing as in the run (every 10 game s, in Lua). 5 game min warm-up, then 60 consecutive 1-minute windows (3,600 ticks each) with per-tick meters on all 98 feeds and a status sample every 6 ticks on all 3,288 machines. Server killed, nothing saved.

## Answer in four lines

1. **The first short input of the robot brain chain is `iron-plate` at the 14 `electronic-circuit` machines** (idle 9.7 % of the time for iron, never output-blocked). It comes from the **stage 2 iron-plate block (340,41), through its distributor at (357-362, 105-111)**, into factory feeds 542 and 543.
2. **Why:** the iron block can make 135 plates/s, it makes **125.0/s**. Two of its six output belts carry **17.4/s instead of 22.5/s** (lane 1 only 6.2/s instead of 11.2/s); the **10 furnaces at the end of columns x=370 and x=376 are output-blocked 17 % of the time, all other 98 furnaces 0 %**. That is the missing ~10 plates/s. At the distributor the right-hand half is full and the left-hand half thin: **feed 542 (electronic circuits, design 62.4/s) gets 53.3/s, 85 %, and its machines starve; feed 543 is backed up and gets 101 %**.
3. **What-if on the copy (not saved):** +8.75 iron plates/s injected into one distributor input belt lifts the robot brain from **58 to 63 /min (1.05 /s)**, minutes 4-10 of the test. So iron is the limiter, and everything else in the factory has at least 5 % margin.
4. **Drift:** nothing slides in the copy. The first 10 minutes ran at 1.200 /s (6 robot brain assemblers at full speed on buffered intermediates), then it fell to **0.970 /s and stayed flat for 49 minutes** (rows 12-30: 58.5 /min, rows 31-60: 58.1 /min, slope -0.013 /min per row). The slide in run 5 (0.993 -> 0.973) is that buffer being used up while iron-limited supply stays constant. Iron into the factory is 100.0 /s in rows 1-11 and 100.7 /s after: constant.

## 1. Feed points (98), steady rows 12-60

Full tables: [feeds_table.md](feeds_table.md) (all 67 belt and 31 fluid feeds, sorted), [groups_table.md](groups_table.md).

Need = design rate / 1.05 (the factory was built for 1.05 /s). Per item, **total delivered / total need is 0.969-0.977 for every item** (iron 0.969, copper 0.972, tin 0.973, gold 0.970, silver 0.972, aluminium 0.971, silicon 0.977, coal 0.971, titanium 0.971, quartz 0.971). That is the robot brain rate (0.970): the factory takes what it consumes, no item is short in total by more than the 3 % that the throttle itself causes. Per feed the numbers differ because the distributors split an item unevenly:

| net | item | need /s | delivered /s | ratio | state |
|---|---|---|---|---|---|
| 498, 499 | tin | 30.5 | 21.7, 23.4 | 0.71, 0.77 | flowing, not backed up |
| 519, 520 | copper | 45.5 | 32.5, 35.1 | 0.71, 0.77 | flowing |
| 478 | aluminium | 16.3 | 13.1 | 0.80 | flowing |
| 531 | copper | 60.7 | 50.2 | 0.83 | backed up |
| 486, 487 | silicon | 13.2 | 11.1, 11.4 | 0.84, 0.86 | backed up |
| 517 | coal | 11.4 | 9.5 | 0.84 | backed up (one lane) |
| **542** | **iron** | 59.4 | 53.3 | **0.90** | **flowing, thin side of the distributor, consumers starve** |
| 528, 494, 535, 508 | copper, silver, copper, tin | | | 0.92-0.93 | |

(Others 0.95-1.06.) Only the iron feed has starving consumers behind it (see 2). The tin, copper and aluminium feeds that are low are balanced by sibling feeds of the same item at 1.05 (e.g. tin 501-506 deliver exactly 32.0 /s each, copper 522-527 exactly 48.0 /s), so their consumers are not short: tin shortage in `bob-solder-alloy` 0.8 %, copper shortage in `copper-cable` 1.1 %.

**Fluids:** 30 of 31 feeds are full at port and source end (0.96-1.00; heavy oil 0.98, chlorine 0.98, sulfuric acid, ferric chloride, nitric acid, water, nitrogen 0.99-1.00; no trend). **One is nearly empty: net 547 petroleum-gas, fill 0.017 for 48 minutes (mean 0.063, min 0.015), to slice4 `inF57` (plastic bars), while its siblings 549 and 551 are at 0.97.** It starts to fill in minute 49 (0.04 -> 0.41 at minute 60, segment 127 of 6,400 capacity), producers flat. `plastic-bar` machines miss petroleum gas 1.4 % of the time. Not the limiter now (plastic-bar 89.8 % working, 9 % output-blocked), but the next candidate once iron is fixed.

## 2. APU chain, walked upstream (steady rows, share of machine-samples)

| group (n) | working | missing input | upstream producer blocked? |
|---|---|---|---|
| robot brain (6) | 80.9 % | `bob-advanced-processing-unit` 19.1 % | APU 0 % output-blocked |
| advanced processing unit (8) | 91.1 % | `processing-unit` 8.9 % | processing unit 0 % blocked |
| processing unit (21) | 92.5 % | `advanced-circuit` 7.5 % | advanced circuit 0 % blocked |
| advanced circuit (51) | 91.4 % | `electronic-circuit` 5.2 %, `cp-advanced-circuit-board` 3.4 % | electronic circuit **0 % blocked**; board maker 3 % blocked |
| **electronic circuit (14)** | **89.9 %** | **`iron-plate` 9.7 %** (cp board 0.1 %) | **iron is a boundary feed from stage 2** |
| cp advanced circuit board (84) | 93.0 % | `bob-electronic-components` 4.4 % | its producer is output-blocked 6 %: not a root cause |
| solder (34), solder alloy | | `bob-solder-alloy` 2.7 % | solder alloy output-blocked 8 %: not a root |
| module case (3) | 82.9 % | plastic-bar 0.3 %, steel 0.2 % | 17 % output-blocked: surplus |

The robot brain assemblers' 19 % missing input is the APU, which is passed down the chain to the electronic circuit machines' iron plates. The other branches stop at a producer that is itself output-blocked. Iron-plate crafts into the factory: 100.7 /s, while those 14 machines could do 112 /s (8 per machine, design need 104 at 1.0 /s).

## 3. Where the iron plates go missing (stage 2)

- Iron block: 108 furnaces, capacity 135.0 plates/s (speed 4.0, 3.2 s), makes 124.9 /s. 98 furnaces work 100 %. 10 furnaces (x=370 column y 76-94, x=376 column y 72-90) are blocked 17 % of the time.
- Distributor inputs (items/s measured per tick, y=103.5): x=356.5 to 359.5 carry 22.5 each (11.2 per lane), x=360.5 and 361.5 carry 17.4 each (lane 1 only 6.2). Sum 125.0.
- Distributor outputs (y=111.5): feed 542 52.5, feed 543 48.1, five stage 2 consumers 24.4 (2.5, 6.9, 7.0, 6.2, 1.8). Sum 125.0. The splitters of the right half (x=359-362, y 107-111) hold 20 of 20 items; the left column x=357 holds 4-13: every output belt except 542 is backed up (density 8), the 542 side is starved.
- Design: the block report plans 134.4 plates/s at 1.05 /s (factory 109.2, stage 2 sulfuric acid and steel the rest) against 135.0 capacity: 0.4 % margin at 1.05 /s, about 5 % at 1.0 /s. The 10.2 plates/s that the two columns lose is 7.5 % of the capacity, so the margin is gone.

## 4. Drift (60 rows, one per game minute)

- Robot brain per minute: rows 1-10 = 72 (1.2 /s, buffer), row 11 = 71, rows 12-60 mean 58.2 (0.970 /s), no trend.
- Feed totals per item constant (iron 100.0 -> 100.7, copper 795 -> 798, tin 524 -> 526). Individual parallel feeds trade flow between each other (e.g. 479 aluminium -17 %, 478 +12 % of need; 538/511 +11 %; 539/512 -13 %) with the item total flat.
- Fluid segments (200): fill flat (change < 0.003) except petroleum-gas segment 127 (0.017 -> 0.35 in the last 12 rows) and the steel feed 544 (belt density 0.3 -> 1.7, rate 1.2 -> 0.96 /s, noise).
- Stage 2 producers flat (sweetening 68.9 -> 68.95 crafts/s, cracking 40.9 -> 40.8, oil 23.0 -> 22.9, plastic 105.6 -> 105.5).

## Most likely single fix

Get the stranded ~10 plates/s of the iron block to feed 542: change the iron distributor (357-362, 105-111) or its input/output pairing so that the two producer belts that now run lane-1 congested (two of the inputs at x=360.5-362.5, carrying the output of furnace columns x=370 and x=376; I did not trace which belt is which) reach output 542 (62.4/s consumer) instead of the five small right-hand consumers (which stay backed up). Equivalent: swap 542 and 543 on the distributor outputs, or add a direct line from those two output belts to 542. Then re-check lane 1 of those two producers reaches 11.2/s. If that is not enough margin, a seventh furnace column is the second option (capacity 135 against need 134.4 at 1.05).

## Limits of this diagnostic

- Need per feed is the design rate / 1.05; fluid need is the LP wall total split evenly over feeds of that fluid, so fluid ratios are fill-based, not flow-based.
- Belt flow is items passing the port tile (new unique ids per tick). Where a feed is backed up it equals consumption, so ratio < 1 with a backed-up belt is not shortage; I used the consumers' status as the arbiter.
- The what-if was injected plates on a throwaway copy, not a design change; it says iron is the limiter, not that the proposed rewiring delivers the +10 /s.
- Windows 1-3 after the warm-up (rows 1-3) still ran on buffers (1.2 /s); steady state is rows 12-60. The first three steady windows (rows 12-14) give 55, 60, 59 brains/min.

Files: `analysis.json` (all numbers), `rows/row_01..60.json` (raw per-minute), `feeds_table.md`, `groups_table.md`, `iron_probe.json`, `iron_distributor_snapshot.json`, `iron_collectors_snapshot.json`, `furnace_probe.json`, `deep_chains.json`, `whatif_iron.json`, `scripts/`.
