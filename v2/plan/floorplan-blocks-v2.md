# Floorplan and boundary wall, world v2 (offline design)

> Superseded the same day by floorplan-reconciled-v3.md (block sizes from the strip construction, wall with measured pipe lines). This file keeps the first estimate (area = 7.2 x machine tiles, placeholder pipe cap 1000 /s).

Status: designed offline, validated with the connection checker, NOT yet placed in any world. Every size below is an estimate until real slice outlines replace it, and the fluid line counts use a placeholder pipe capacity until the pipe calibration returns.

## 1. What came out

- **Layout:** 3 columns of blocks, about 334 x 292 tiles (97,528 tiles in the bounding box). Machines cover 6,584 tiles of that, which is 7%. The rest is belts, inserters and corridors, so belts and not machines decide the footprint.
- **Belts:** 87 item belts run between the 18 blocks (about 10,442 belt tiles) and 35 item belts plus 15 fluid lines come from the wall.
- **Wall:** a vertical strip in the middle of the layout (x = 120 in plan coordinates), supply leaves it to the west (11 item belts) and to the east (24 item belts). It is 22 x 48 tiles with 485 entities and passes the connection checker with 0 errors and 0 warnings.
- **Power plant:** Joseph's fixed 810 MW array (67 x 56 tiles with its feeds): 3 coal feeds at the bottom edge, 2 water feeds at the top edge, 0 errors on collisions, power coverage and connections. At full load it burns 202.5 coal/s and takes 5400 water/s. The chain's machines need 464 MW, so it runs at about 57% of full load before inserter and pole losses.

## 2. How the floorplan was made

1. **Flows.** `flows.py` reads the registry and finds who makes and who uses every item. Each recipe belongs to one of 18 blocks, grouped by consumer (for example the three tinned-cable users get the cable slice next to them). The result is a block-to-block table of item belts (rate / 75 per belt) and a boundary table.
2. **Block size.** Machine tiles times 7.2. The factor is the mean of the two generated slices (slice 1a 6.6, slice 1b 8.5). It is the weakest number in this plan: with 6.6 the box is about 91,000 tiles, with 8.5 about 113,000.
3. **Search.** `floorplan.py` places blocks in columns and anneals three things: which column and order, the shape of each block, and which gap holds the wall. The cost is belts x Manhattan distance between block centres, plus the same for wall supply, plus the bounding box area. A gap between columns is 8 tiles plus one tile per belt that crosses it, so corridors grow with the traffic they carry.
4. **Result.** Cost 47,259 against 129,103 for the naive order (slice order, three blocks per column), 63% lower. Six seeds land within 3% of each other, so the cost surface is flat and the exact column order is not meaningful; the wall in the middle and the grouping of big flows are.

## 3. Blocks (plan coordinates, top left corner, x grows east, y south)

| Block | Contents | Machines | MW | Size w x h | x, y |
|---|---|---|---|---|---|
| WOOD (col 1) | synthetic wood, resin | 53 | 25.4 | 72 x 48 | 4, 0 |
| BRD-A (col 1) | phenolic, circuit, cp-advanced boards, advanced circuit | 212 | 76.3 | 79 x 79 | 0, 56 |
| BEC (col 1) | basic electronic components | 91 | 32.8 | 73 x 37 | 3, 143 |
| BRD-E (col 1) | wooden, basic, cp-electronic boards, electronic circuit | 72 | 25.9 | 65 x 33 | 7, 188 |
| CAB-P (col 1) | plain + gilded cable (slice 1b) | 36 | 13.0 | 40 x 27 | 20, 229 |
| CRB (col 1) | carbon | 23 | 6.9 | 55 x 28 | 12, 264 |
| CAB-T (col 2) | tinned cable + its cable (slice 1a) | 90 | 32.4 | 72 x 36 | 164, 0 |
| IE (col 2) | integrated electronics | 84 | 30.2 | 70 x 35 | 164, 44 |
| EC (col 2) | electronic components | 109 | 39.2 | 69 x 46 | 165, 88 |
| BRD-P (col 2) | superior, cp-processing boards, processing unit | 100 | 36.0 | 76 x 38 | 162, 142 |
| BRD-X (col 2) | multi-layer, cp-adv-processing boards, adv processing unit | 54 | 19.4 | 56 x 28 | 172, 188 |
| FIN (col 2) | robot brain 4, module case | 8 | 2.9 | 22 x 11 | 188, 224 |
| SOL (col 2) | solder, solder alloy | 71 | 23.2 | 73 x 49 | 163, 242 |
| WAF (col 3) | silicon powder, wafers | 129 | 61.9 | 65 x 130 | 269, 2 |
| PLA (col 3) | plastic | 32 | 15.4 | 65 x 33 | 269, 140 |
| GLS (col 3) | glass, fibreglass board | 24 | 7.4 | 47 x 31 | 278, 181 |
| PE (col 3) | processing electronics | 26 | 9.4 | 39 x 20 | 282, 220 |
| NIT (col 3) | silicon nitride | 27 | 8.1 | 42 x 42 | 280, 248 |

Machine total in this plan is 1,241 (the 1,237 of the line sheet, plus 4 because slices 1a and 1b were built with whole cells: 54 + 33 cable machines instead of 84, 36 tinned instead of 35).

## 4. Where the belts go

The ten longest block-to-block flows are 48% of the 10,482 belt tiles between blocks:

| Flow | Belts | Distance | Share |
|---|---|---|---|
| CAB-T to BEC (tinned-copper-cable) | 3 | 304 | 9% |
| EC to BRD-A (electronic-components) | 4 | 176 | 7% |
| WAF to EC (silicon-wafer) | 4 | 146 | 6% |
| CAB-T to EC (tinned-copper-cable) | 5 | 94 | 4% |
| SOL to BRD-E (solder) | 2 | 222 | 4% |
| WAF to IE (silicon-wafer) | 4 | 108 | 4% |
| BEC to BRD-X (basic-electronic-components) | 2 | 201 | 4% |
| WOOD to SOL (resin) | 1 | 402 | 4% |
| SOL to BRD-A (solder) | 1 | 331 | 3% |
| WAF to PE (silicon-wafer) | 2 | 163 | 3% |

Three things follow for the next stage (compaction):
- The components that go to the boards are the heaviest trunk: 28 belts if the four items are counted as one stream, 30 once they are split by consumer as follows: 4 + 6 + 2 + 2 (basic), 4 + 4 + 2 (electronic), 3 + 2 (integrated), 1 (processing electronics). Putting each component maker beside the board maker it feeds most, and using direct insertion where one side is small, removes whole belts.
- Tinned cable (11 belts) feeds three component makers. BEC sits 300 tiles from it in this plan; moving the cable slice between BEC, EC and IE is the first thing to try once real outlines exist.
- Solder (5 belts) goes to five consumers and sits far from two of them (BRD-E 222 tiles, BRD-A 331). Its only input from another block is resin (1 belt), so solder is the block to place centrally.

## 5. Boundary wall

**Parts.** Item port: one Editor Extensions infinity loader (type output, coal or plate on both lanes, filter per lane) followed by 8 belt tiles. It needs no chest and no power and fills a whole ultimate belt (measured 74/s on the PC, both lanes full). One belt per port. Fluid port: one infinity pipe at 100% followed by 8 pipes; fluid rows are 2 tiles apart so two fluids can never touch. Alternative `--feed mdrn`: an infinity chest plus a powered `mdrn-ultimate-loader` (measured 75.6/s) with 5 medium poles; it draws about 7 MW at full boundary flow that would have to be left out of the MW metering.

**Counts.** 35 ee-infinity-loader, 315 bob-ultimate-transport-belt, 15 infinity-pipe, 120 pipe. Rows: 24 item rows east, 11 west.

| Fluid | Rate /s | Destination | Lines (cap 1000/s placeholder) |
|---|---|---|---|
| bob-chlorine | 1086 | PLA | 2 |
| bob-ferric-chloride-solution | 320 | BRD-A | 1 |
| bob-ferric-chloride-solution | 160 | BRD-P | 1 |
| bob-ferric-chloride-solution | 180 | BRD-X | 1 |
| bob-nitric-acid | 10 | BRD-X | 1 |
| bob-nitrogen | 180 | NIT | 1 |
| heavy-oil | 889 | WOOD | 1 |
| petroleum-gas | 2172 | PLA | 3 |
| sulfuric-acid | 40 | BRD-P | 1 |
| sulfuric-acid | 336 | IE | 1 |
| sulfuric-acid | 144 | PE | 1 |
| water | 227 | CRB | 1 |

| Item | Belts | Destinations |
|---|---|---|
| copper-plate | 14 | BRD-A x1, BRD-P x1, BRD-X x1, CAB-P x4, CAB-T x6, SOL x1 |
| bob-tin-plate | 8 | BRD-A x1, CAB-T x4, SOL x3 |
| bob-silicon-plate | 2 | WAF x2 |
| bob-silver-plate | 2 | BRD-P x1, SOL x1 |
| bob-gold-plate | 2 | BRD-X x1, CAB-P x1 |
| iron-plate | 2 | BRD-E x2 |
| bob-titanium-plate | 1 | BRD-P x1 |
| bob-quartz | 1 | GLS x1 |
| steel-plate | 1 | FIN x1 |
| bob-aluminium-plate | 1 | BRD-A x1 |
| coal | 1 | CRB x1 |

**Loader finding (PC, 2026-12-12).** A script test first moved no items. The cause is that `mdrn-ultimate-loader` is electric (2 kW drain + 4 kJ per item) and the EE infinity loader only creates its hidden chest when the build event is raised; a blueprint import raises it. Both now work in the PC test. Infinity chest filters, infinity pipe settings, loader type and direction and both lane filters survive a blueprint import.

**Fallback.** `wall_sources.json` lists every source as a call for the existing `place_source` tool, in case infinity settings do not survive the blueprint import (the import test in the calibration run will say).

## 6. Power plant block

The plant is Joseph's fixed array (90 boilers 9 MW, 90 turbines, 12 substations, 135 ultimate belts, 6 undergrounds, 90 fast inserters) moved to start at (1, 0), plus 5 entities: three EE infinity loaders under the coal entrances (x = 12.5, 34.5, 56.5) and two infinity pipes on top of the water inlets (x = 10.5, 58.5). The three coal feeds are EE infinity loaders (coal on both lanes, no chest, no power). Each coal belt carries up to 67.5/s at 810 MW, a loader gives 75/s. Each water inlet has to pass 2,700/s at full load; on the PC one infinity pipe per inlet supplied it and the plant served 100, 543 and 810 MW (it saturates at 810). Coal was fed there by script, so the belts and loaders are still to be run.

## 7. What is estimated and what will replace it

| Estimate | Replaced by |
|---|---|
| Block footprint = 7.2 x machine tiles | outlines of the generated slices 2 to 8, then the compaction pass |
| Inserter hand size 8, derate 0.8 | MEASURED on the PC: fast 17.8 chest to chest, 12.4 from a belt, 12.5 onto a belt; express 52.9 / 30.4 / 26.1; line sheet, budget and validator still to be updated |
| Pipe cap 1000/s, fluid line counts | the PC test joined tanks and saw no length limit, but that is not a flow rate; a rate test was asked |
| EE loader blueprint field names for lane filters (index, name) | import of wall.txt on the PC (not yet done) |
| Single infinity pipe feeds a 2,700/s plant inlet | MEASURED on the PC: one infinity pipe on each of the two inlets supplied the 5,400/s and the plant held 810 MW (coal was topped up by script there, the coal belts are still to test) |
| Distances as centre-to-centre Manhattan | the routed layout |

## 8. Regenerate

```
cd v2/floorplan && python3 flows.py && python3 floorplan.py --lam 0.3 --seed 11 --iters 400000 && python3 make_doc.py
cd ../gen && python3 gen_wall.py --floorplan ../floorplan/floorplan-v2.json --all-items ../../data/all-items.json --merged ../merged.json --tesi-path ../../agent --out wall --pipecap <measured>
python3 gen_plant.py --plant "../../blueprints/power/810MW steam turbines (fixed).txt" --all-items ../../data/all-items.json --merged ../merged.json --tesi-path ../../agent --out plant_feed
```

