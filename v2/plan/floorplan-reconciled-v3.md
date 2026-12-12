# Floorplan v3: the two floorplans reconciled, wall with measured pipe lines (2026-12-12)

Offline design, nothing is placed in the game. Rebuild from the repo root: `python3 v2/tools/build_merged.py data/all-items.json v2/merged.json` (merged.json is not committed), then `cd v2/floorplan && python3 areas.py && python3 floorplan.py --areas areas-v3.json --pipecap 2172 --lam 0.3 --seed 11 --iters 400000 --agg --out floorplan-v3 && python3 make_doc_v3.py`, then `cd ../gen && python3 gen_wall.py --floorplan ../floorplan/floorplan-v3.json --all-items ../../data/all-items.json --merged ../merged.json --tesi-path ../../agent --out wall_v3 --pipecap 2172`. All 18 blocks are built (slices 1a to 8, final assembly not yet placed): every block size below is a real generated bounding box, no estimate.

## 1. Result

- Bounding box **270 x 233 = 62,910 tiles** (-35% against my first estimate of 97,528 and -47% against the PC session's strip floorplan of 118,104). The power plant (67 x 54) comes on top of all three.
- Machines cover 10% of the box, block outlines 43%; the rest is corridors for 87 item belts between blocks (9,232 belt tiles) plus 4,893 belt tiles from the wall to the blocks (straight-line estimates).
- Wall: 35 item belts + 12 fluid lines (was 35 + 15), 458 entities, 22 x 42 tiles, 0 validator errors. It sits in gap 2 of 4 (gap 0 = west edge, x = 178), an inner gap as in every search so far.

## 2. How the two floorplans were reconciled

| | PC session v0 | My first estimate | v3 (this) |
|---|---|---|---|
| Block size from | 76 strips, each 2 machine rows around a centre of at most 3 belts | machine tiles x 7.2 | the real bounding boxes of the generated slices 1a to 8 |
| Global arrangement | 9 dependency bands side by side, strips stacked in one column per band | 18 blocks in 3 columns, annealed, wall as an inner gap | the same annealing on the v3 sizes |
| Bounding box | 266 x 444 = 118,104 | 334 x 292 = 97,528 | 270 x 233 = 62,910 |
| Pipes | one pipe per fluid (from a tank test that cannot measure flow) | 15 lines at a placeholder 1000 /s | 12 lines at the tested 2,172 /s, long runs as pipe-to-ground chains |

Findings:

- The PC strip construction is reproduced exactly by `strips.py` (76 strips, 20,526 strip tiles, 6,568 machine tiles).
- **Built outline over strip area** is 1.69 (slice 1a, 2,400 vs 1,420), 2.38 (slice 1b, 1,248 vs 524), 1.44 (slice 2, 1,984 vs 1,380), 0.90 (slice 3, 2,574 vs 2,859), 1.04 (slice 4, 800 vs 768), 0.86 (slice 4, 1,008 vs 1,173), 0.93 (slice 4, 546 vs 588), 0.93 (slice 4, 468 vs 504), 1.01 (slices 4 + 6, 438 vs 434), 0.66 (slice 5, 1,152 vs 1,748), 1.10 (slice 5, 1,848 vs 1,680), 2.08 (slice 5, 2,376 vs 1,144), 2.08 (slice 5, 756 vs 364), 1.17 (slices 6 + 7, 1,130 vs 970), 1.52 (slices 6 + 7, 4,168 vs 2,748), 1.65 (slices 6 + 7, 2,236 vs 1,352), 1.67 (slices 6 + 7, 1,256 vs 754), 1.26 (slice 8, 146 vs 116); together 1.29. The strips leave out poles, crossing belts and cell gaps, but they also assume a wide centre and two output belts per side, so the factor depends on the cell design: columns with one input belt or one pipe per machine come in below the strip estimate (wafers, slice 4, basic components 0.66), cells with 3 input belts and a fluid trunk need 1.5 to 2.4 times.
- The blocks add up to 26,534 tiles (4.03 per machine tile) instead of 47,376 (7.2 per machine tile) in my first estimate.
- Not in the box yet: the hand-over modules between slices (32 splitter distributors, about 2,401 tiles, and the lane packers, see `v2/handover/handover-plan.md`). They sit in the corridors, which are straight-line estimates here; placing them is final assembly.
- The big difference between the two floorplans is the arrangement, not the blocks: the PC bands leave 83% of the box empty because each band is one tall column (up to 444 tiles), while the annealed arrangement packs the same blocks into 3 columns.
- Inserter counts differ by method, not by design: the PC counts 3,131 (two items sharing a belt share one inserter), my budget 4,220 (one set per port). Power at the design duty 500.4 MW exact / 561.8 MW worst case is the PC figure and is used for the plant.

## 3. Blocks

| Block | Machines | Footprint (tiles) | w x h | x, y | Basis |
|---|---|---|---|---|---|
| NIT (col 1) | 27 | 546 | 29 x 20 | 4, 6 | built slice 4 |
| PE (col 1) | 26 | 756 | 34 x 23 | 1, 34 | built slice 5 |
| WAF (col 1) | 129 | 2,574 | 36 x 72 | 0, 66 | built slice 3 |
| GLS (col 1) | 24 | 438 | 30 x 15 | 3, 146 | built slices 4 + 6 |
| PLA (col 1) | 32 | 800 | 24 x 35 | 6, 168 | built slice 4 |
| FIN (col 1) | 8 | 146 | 10 x 15 | 13, 212 | built slice 8 |
| CAB-T (col 2) | 90 | 2,400 | 70 x 35 | 68, 0 | built slice 1a |
| IE (col 2) | 84 | 2,376 | 69 x 35 | 68, 43 | built slice 5 |
| EC (col 2) | 109 | 1,848 | 61 x 31 | 72, 86 | built slice 5 |
| BRD-X (col 2) | 54 | 1,256 | 51 x 26 | 78, 125 | built slices 6 + 7 |
| BRD-P (col 2) | 100 | 2,236 | 67 x 34 | 70, 159 | built slices 6 + 7 |
| SOL (col 2) | 71 | 1,984 | 63 x 32 | 72, 201 | built slice 2 |
| CRB (col 3) | 23 | 468 | 27 x 18 | 230, 0 | built slice 4 |
| CAB-P (col 3) | 36 | 1,248 | 50 x 25 | 218, 26 | built slice 1b |
| BRD-E (col 3) | 72 | 1,130 | 48 x 24 | 220, 59 | built slices 6 + 7 |
| BEC (col 3) | 91 | 1,152 | 48 x 24 | 220, 91 | built slice 5 |
| BRD-A (col 3) | 212 | 4,168 | 53 x 79 | 217, 123 | built slices 6 + 7 |
| WOOD (col 3) | 53 | 1,008 | 45 x 23 | 221, 210 | built slice 4 |

## 4. Boundary wall (measured pipe lines)

Fluid line capacity 2,172 /s is a **tested value, not a measured maximum**: 32 bob-chemical-plant-4 on plastic-bar ran at full rate with 2,172 petroleum gas + 1,086 chlorine /s through one supply line of up to 185 pipes. Segments with about 400 or more fluid boxes stopped every plant: most likely the game segment limit (`max_pipeline_extent`, 320 tiles in Factorio 2, shown as overextended), which a pump resets (see the table below). Rule used here: every wall fluid line is one infinity pipe; runs longer than the tested 185 boxes are built as copper-tungsten pipe-to-ground chains (27 tiles per pair, 2 fluid boxes).

| Item | Wall lines | Kind |
|---|---|---|
| bob-ferric-chloride-solution | 3 | fluid |
| sulfuric-acid | 3 | fluid |
| bob-chlorine | 1 | fluid |
| bob-nitric-acid | 1 | fluid |
| bob-nitrogen | 1 | fluid |
| heavy-oil | 1 | fluid |
| petroleum-gas | 1 | fluid |
| water | 1 | fluid |
| copper-plate | 14 | item |
| bob-tin-plate | 8 | item |
| bob-gold-plate | 2 | item |
| bob-silicon-plate | 2 | item |
| bob-silver-plate | 2 | item |
| iron-plate | 2 | item |
| bob-aluminium-plate | 1 | item |
| bob-quartz | 1 | item |
| bob-titanium-plate | 1 | item |
| coal | 1 | item |
| steel-plate | 1 | item |

Item belts are 35 where the minimum from the totals is 31: each consumer block gets its own belt per item, so copper plate takes 14 instead of 11 and silver plate 2 instead of 1. A splitter chain at the wall could save about 4 belts; not done yet.

### Fluid runs from the wall (straight-line estimate)

Segment extent = wall height + run + block height, an upper bound for one fluid segment from the wall's infinity pipe to the last machine. The game marks a segment longer than 320 tiles (`max_pipeline_extent`) as overextended; Joseph's rule (2026-12-12): there, put a 4,800 /s pump (`bob-pump-4`, 80 per tick, 75 kW) in the line, which starts a new segment. The validator (`connect.py`) warns on any segment over the limit.

| Fluid | Block | Rate /s | Tiles | Plain pipe (tested up to 185 boxes) | Pipe-to-ground boxes | Segment extent | Pumps |
|---|---|---|---|---|---|---|---|
| bob-ferric-chloride-solution | BRD-A | 320 | 124 | ok | 10 | 245 | 0 |
| sulfuric-acid | BRD-P | 40 | 133 | ok | 10 | 209 | 0 |
| bob-ferric-chloride-solution | BRD-P | 160 | 133 | ok | 10 | 209 | 0 |
| bob-ferric-chloride-solution | BRD-X | 180 | 133 | ok | 10 | 201 | 0 |
| bob-nitric-acid | BRD-X | 10 | 133 | ok | 10 | 201 | 0 |
| water | CRB | 227 | 124 | ok | 10 | 184 | 0 |
| sulfuric-acid | IE | 336 | 133 | ok | 10 | 210 | 0 |
| bob-nitrogen | NIT | 180 | 218 | too long | 18 | 280 | 0 |
| sulfuric-acid | PE | 144 | 218 | too long | 18 | 283 | 0 |
| petroleum-gas | PLA | 2172 | 218 | too long | 18 | 295 | 0 |
| bob-chlorine | PLA | 1086 | 218 | too long | 18 | 295 | 0 |
| heavy-oil | WOOD | 889 | 124 | ok | 10 | 189 | 0 |

Petroleum gas is at exactly the tested rate (2,172 /s), so it has no margin; the first real plastic block should be watched.

## 5. Power plant

- Fixed 810 MW blueprint, fed by three `ee-infinity-loader` coal belts and two infinity water pipes (see `gen_plant.py`).
- Measured with belt-fed coal: it holds 100 to 805 MW with every boiler fuelled, and **drops to 0 MW at exactly 810 MW** (cause unknown). The factory needs 500.4 MW (561.8 worst case), 62% to 70% of 805, so one plant is enough and the 810 MW edge is never reached.
- Cold start needs a one-time 20 coal per boiler. Plant coal 124.6 /s plus 45.4 /s process coal = 3 coal belts.

## 6. Still estimate or open

- Block sizes: all 18 of 18 blocks are real generated outlines; none is tested in the game yet except slice 3 (wafers, passed).
- Belt tiles are straight-line distances between block centres, not routed.
- Wall to plant connection and the plant position next to the wall are not placed in this plan.
- Pipe throughput has no real maximum yet; part C of `slices-game-test.md` measures the overextended limit and the flow through a pump-split line.
