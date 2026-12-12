# Floorplan v3: the two floorplans reconciled, wall with measured pipe lines (2026-12-12)

Offline design, nothing is placed in the game. Rebuild from the repo root: `python3 v2/tools/build_merged.py data/all-items.json v2/merged.json` (merged.json is not committed), then `cd v2/floorplan && python3 areas.py && python3 floorplan.py --areas areas-v3.json --pipecap 2172 --lam 0.3 --seed 11 --iters 400000 --agg --out floorplan-v3 && python3 make_doc_v3.py`, then `cd ../gen && python3 gen_wall.py --floorplan ../floorplan/floorplan-v3.json --all-items ../../data/all-items.json --merged ../merged.json --tesi-path ../../agent --out wall_v3 --pipecap 2172`. Slices 1a, 1b, 2 (solder), 3 (wafers, powder) and 4 (resin, synthetic wood, plastic, glass, silicon nitride, carbon) are included as built blocks.

## 1. Result

- Bounding box **269 x 227 = 61,063 tiles** (-37% against my first estimate of 97,528 and -48% against the PC session's strip floorplan of 118,104). The power plant (67 x 54) comes on top of all three.
- Machines cover 11% of the box, block outlines 41%; the rest is corridors for 87 item belts between blocks (8,990 belt tiles) plus 4,689 belt tiles from the wall to the blocks (straight-line estimates).
- Wall: 35 item belts + 12 fluid lines (was 35 + 15), 458 entities, 22 x 42 tiles, 0 validator errors. It sits in gap 1 of 4 (gap 0 = west edge, x = 96), an inner gap as in every search so far.

## 2. How the two floorplans were reconciled

| | PC session v0 | My first estimate | v3 (this) |
|---|---|---|---|
| Block size from | 76 strips, each 2 machine rows around a centre of at most 3 belts | machine tiles x 7.2 | the same strips x a built/strip factor, measured on the generated slices (1a, 1b, 2, 3, 4) |
| Global arrangement | 9 dependency bands side by side, strips stacked in one column per band | 18 blocks in 3 columns, annealed, wall as an inner gap | the same annealing on the v3 sizes |
| Bounding box | 266 x 444 = 118,104 | 334 x 292 = 97,528 | 269 x 227 = 61,063 |
| Pipes | one pipe per fluid (from a tank test that cannot measure flow) | 15 lines at a placeholder 1000 /s | 12 lines at the tested 2,172 /s, long runs as pipe-to-ground chains |

Findings:

- The PC strip construction is reproduced exactly by `strips.py` (76 strips, 20,526 strip tiles, 6,568 machine tiles).
- **Built outline over strip area** is 1.68 (slice 1a, 2,385 vs 1,420), 2.34 (slice 1b, 1,224 vs 524), 1.44 (slice 2, 1,984 vs 1,380), 0.90 (slice 3, 2,574 vs 2,859), 1.04 (slice 4, 800 vs 768), 0.86 (slice 4, 1,008 vs 1,173), 0.93 (slice 4, 546 vs 588), 0.93 (slice 4, 468 vs 504), 1.00 (slice 4 (glass only, fibreglass board estimated), 390 vs 390); together 1.19. The strips leave out poles, crossing belts and cell gaps, but they also assume a wide centre and two output belts per side, so the factor depends on the cell design: the machine columns with one input belt or one pipe per machine (slices 3 and 4) come in at 0.86 to 1.04 of the strip estimate, the solder slice at 1.44, the cable cells need 1.7 to 2.3 times. The built slices hold 480 of 1,240 machines (39%).
- The blocks still to build (components and boards, 760 of the 1,240 machines) take several input items per machine, like the cable cells, so their true factor is probably above 1.18: treat 1.18 as the low end and the sensitivity below as the realistic range.
- With that factor the blocks add up to 24,266 tiles (3.69 per machine tile) instead of 47,376 (7.2): about 49% smaller than my first estimate, not 3x smaller.
- The big difference between the two floorplans is the arrangement, not the blocks: the PC bands leave 83% of the box empty because each band is one tall column (up to 444 tiles), while the annealed arrangement packs the same blocks into 3 columns.
- Sensitivity to the one calibrated number: factor 1.0 (strips exactly as drawn) gives 57,760 tiles, 1.18 gives 61,063, 2.34 (the worst slice) gives 82,063.
- Inserter counts differ by method, not by design: the PC counts 3,131 (two items sharing a belt share one inserter), my budget 4,220 (one set per port). Power at the design duty 500.4 MW exact / 561.8 MW worst case is the PC figure and is used for the plant.

## 3. Blocks

| Block | Machines | Footprint (tiles) | w x h | x, y | Basis |
|---|---|---|---|---|---|
| WOOD (col 1) | 53 | 1,008 | 45 x 23 | 6, 2 | built slice 4 |
| CAB-P (col 1) | 36 | 1,224 | 50 x 25 | 4, 33 | built slice 1b |
| BRD-E (col 1) | 72 | 1,145 | 48 x 24 | 4, 66 | strip x 1.18 |
| BRD-A (col 1) | 212 | 3,243 | 57 x 57 | 0, 98 | strip x 1.18 |
| BEC (col 1) | 91 | 2,063 | 56 x 38 | 0, 163 | strip x 1.18 |
| CRB (col 1) | 23 | 468 | 31 x 16 | 13, 209 | built slice 4 |
| SOL (col 2) | 71 | 1,984 | 63 x 32 | 136, 0 | built slice 2 |
| PE (col 2) | 26 | 430 | 30 x 15 | 152, 40 | strip x 1.18 |
| FIN (col 2) | 8 | 137 | 17 x 9 | 159, 63 | strip x 1.18 |
| BRD-X (col 2) | 54 | 890 | 43 x 22 | 146, 80 | strip x 1.18 |
| EC (col 2) | 109 | 1,982 | 63 x 32 | 136, 110 | strip x 1.18 |
| BRD-P (col 2) | 100 | 1,595 | 57 x 29 | 139, 150 | strip x 1.18 |
| CAB-T (col 2) | 90 | 2,385 | 60 x 40 | 138, 187 | built slice 1a |
| NIT (col 3) | 27 | 546 | 24 x 24 | 239, 2 | built slice 4 |
| WAF (col 3) | 129 | 2,574 | 36 x 72 | 233, 34 | built slice 3 |
| PLA (col 3) | 32 | 800 | 35 x 24 | 234, 114 | built slice 4 |
| IE (col 3) | 84 | 1,350 | 31 x 45 | 236, 146 | strip x 1.18 |
| GLS (col 3) | 24 | 442 | 18 x 26 | 242, 199 | built slice 4 (glass only, fibreglass board estimated) |

## 4. Boundary wall (measured pipe lines)

Fluid line capacity 2,172 /s is a **tested value, not a measured maximum**: 32 bob-chemical-plant-4 on plastic-bar ran at full rate with 2,172 petroleum gas + 1,086 chlorine /s through one supply line of up to 185 pipes. Segments with about 400 or more fluid boxes stopped every plant (cause unknown). Rule used here: every wall fluid line is one infinity pipe; runs longer than the tested 185 boxes are built as copper-tungsten pipe-to-ground chains (27 tiles per pair, 2 fluid boxes).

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

| Fluid | Block | Rate /s | Tiles | Plain pipe (tested up to 185 boxes) | Pipe-to-ground boxes |
|---|---|---|---|---|---|
| bob-ferric-chloride-solution | BRD-A | 320 | 125 | ok | 10 |
| sulfuric-acid | BRD-P | 40 | 128 | ok | 10 |
| bob-ferric-chloride-solution | BRD-P | 160 | 128 | ok | 10 |
| bob-ferric-chloride-solution | BRD-X | 180 | 128 | ok | 10 |
| bob-nitric-acid | BRD-X | 10 | 128 | ok | 10 |
| water | CRB | 227 | 125 | ok | 10 |
| sulfuric-acid | IE | 336 | 211 | too long | 16 |
| bob-nitrogen | NIT | 180 | 211 | too long | 16 |
| sulfuric-acid | PE | 144 | 128 | ok | 10 |
| petroleum-gas | PLA | 2172 | 211 | too long | 16 |
| bob-chlorine | PLA | 1086 | 211 | too long | 16 |
| heavy-oil | WOOD | 889 | 125 | ok | 10 |

Petroleum gas is at exactly the tested rate (2,172 /s), so it has no margin; the first real plastic block should be watched.

## 5. Power plant

- Fixed 810 MW blueprint, fed by three `ee-infinity-loader` coal belts and two infinity water pipes (see `gen_plant.py`).
- Measured with belt-fed coal: it holds 100 to 805 MW with every boiler fuelled, and **drops to 0 MW at exactly 810 MW** (cause unknown). The factory needs 500.4 MW (561.8 worst case), 62% to 70% of 805, so one plant is enough and the 810 MW edge is never reached.
- Cold start needs a one-time 20 coal per boiler. Plant coal 124.6 /s plus 45.4 /s process coal = 3 coal belts.

## 6. Still estimate or open

- Block sizes: the factor 1.18 comes from 9 of 18 blocks; every new slice we generate replaces an estimate with a real outline (order in `new-testworld-foundation.md`).
- Strips are not yet validated at entity level (belts, pipes, inserters inside a strip); only the generated slices are.
- Belt tiles are straight-line distances between block centres, not routed.
- Wall to plant connection and the plant position next to the wall are not placed in this plan.
- Pipe throughput has no real maximum yet; a pump-fed test with a growing consumer count and a bisect of the 400-box cutoff would give one.
