# Stage 2: resource extraction and processing for the v2 factory (plan, 2026-12-13)

Joseph, 2026-12-13: "add the necessary resource extraction with the proper max tiers of drills and pumpjacks. Of course the ore patches MUST not be in the middle of the final assembly, but near so that everything looks good and tidy." Earlier rules (2026-12-13): infinite resource variants from the Editor Extensions menu, max tier electric drills (not area drills) and pumpjacks with every slot an `ee-super-speed-module`, max tier furnaces, electrolysers, refineries and chemical plants, water from offshore pumps.

Note (2026-12-21): the power, coal, water and drill-rate figures below are the first plan, which assumed 37.5 /s per drill. Current figures, at the measured 58 /s per two-drill belt, are in [lp.md](lp.md).

## 1. What has to be made (linear program, `lp.py` -> `lp.md`)

Every input the factory now takes from its wall (19 items and fluids, sized for 1.05 robot brains /s), plus the coal and water of the steam plants that power the factory and stage 2. The program chooses among 121 candidate recipes (allowed machines, ingredients reachable from raw) and minimises machine tiles plus power, with no byproduct left over: every byproduct is used, or voided by `bob-void-pump` if it is a fluid (solids cannot be voided, so their balance is exact).

| | |
|---|---|
| Recipes chosen | 38 (copper, tin, iron, gold, silver plates; alumina, aluminium, titanium, silicon plates; brine and water electrolysis; advanced and CO2 oil processing, cracking, sweetening; limestone, calcium chloride, hydrogen chloride, ferric chloride; sulfur, sulfuric acid; nitrogen chain; voids) |
| Machines | **1,993** (copper plate alone 691 furnaces, tin 454), 18,018 machine tiles |
| Power | 1,172 MW processing + 84 MW extraction; with the factory (523 MW) **about 1,780 MW = 2.2 steam plants of 810 MW** |
| Raw per second | water 22,476 (12,100 of it for the boilers), crude oil 2,978, copper ore 863, tin ore 567, coal 541 (492 for the boilers), iron ore 148, stone 128, quartz 121, gold ore 84, bauxite 67, silver ore 57, rutile 34 |
| Extractors | offshore pumps 19 (1,200 /s each); pumpjacks 5 (`bob-pumpjack-3`, 5 super speed modules, 675 /s each at 100% yield); drills `bob-mining-drill-4` with 8 super speed modules: 75 at one belt lane each (37.5 /s), or 39 with chest + `mdrn-ultimate-loader` (75 /s, to confirm in the game) |

Compared with the first estimate (`size.md`, fixed recipes): the program drops the light oil / hydrogen sulfide surplus by mixing advanced and CO2 oil processing and cracking more light oil; brine electrolysis instead of salt water electrolysis; the sodium hydroxide left after the alumina is sunk.

## 2. Layout (tidy, nothing in the middle of the factory)

```
            ore fields (one patch per ore, drills + loaders), belts run south
   ----------------------------------------------------------------------------
   oil field |  smelting band (copper, tin, iron, gold, silver, alumina, carbon, salt)
   lake +    |  chemistry / electrolysis band (brine, chlorine, HCl, CaCl2, silicon, aluminium, titanium plates)
   offshore  |  oil band (refineries, cracking, sweetening, sulfur, acids, voids)
   pumps     |----------------------------------------------------------------------------
   3 steam   |  factory (unchanged, 339 x 445): its wall items now arrive as belts and pipes from above
   plants    |
```

- Same conventions as the factory: every block runs its belts south, inputs at the top, outputs at the bottom, so raw material flows north to south: mines, smelting, chemistry, factory.
- The existing assembler places and routes everything as one netlist: the plates and fluids that came from the wall become intermediate items made by blocks, so the same hand-over distributors (splitter simulation) and lane packers feed the factory's blocks.
- Mines: the infinite patches are created by the setup script under each drill field (resources cannot be in a blueprint); water tiles for the offshore pumps the same way.
- Power: the existing 810 MW plant plus two more next to it on the west side, fed with mined coal and offshore water.

## 3. New pieces of work

| # | piece | notes |
|---|---|---|
| 1 | Block generators | smelting columns (the slice 4 belt cell, 3x3 furnace pairs around an ore belt); electrolysis and chemistry cells with fluid outputs; refinery cell (5x5, 2 fluid in, 3 out); distillery, air pump, void pumps |
| 2 | Mining fields | drill rows on a patch, drills into chests + loaders (or straight onto lanes), one output belt per 75 /s; pumpjacks on crude oil; offshore pumps on a generated lake |
| 3 | Fluid nets between blocks | today a fluid only comes from the wall; producers now feed a fluid header per fluid with one stub per consumer, a `bob-pump-4` where a segment would pass 320 tiles (measured limit) |
| 4 | Placement and routing | new bands above the factory, wall sources only for nothing (the factory keeps no infinity source); plants on the west side |
| 5 | Checks | the same validators (collisions, connections, lanes, fluid segments, power), splitter simulation for the new distributors, KPI table and picture |
| 6 | Game test | needs Joseph's go-ahead: create patches and lake, import, fidelity, smoke test, whole-chain run |

Sizes are first estimates; every number in the KPI table will come from the built blueprint.
