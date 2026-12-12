# Game test of slices 1a, 1b, 2, 4, 5, 6, 7, 8 and the lane packers (plan for the session on the PC)

Goal: find out whether every generated slice runs at its designed rate in the real game, with real power, before anything is set up as a factory. Slice 3 (wafers) passed on 2026-12-12 with the same method ([results](../measured/slice3/results.md)); this run repeats it for every other slice. Asked for by Joseph in the project thread on 2026-12-12 ("complete all slices ... then test them all ... stop before the setup in v2"). Nothing is guessed: every number below is checked against what the game reports.

Not part of this test: the factory setup in the v2 world (wall, plant position, blocks at their floorplan places), the whole chain run, final assembly, optimisation.

## What is tested

Each harness is the validated slice plus sources and sinks: `ee-infinity-loader` (type output, a filter on each lane) above every input belt, `infinity-pipe` (mode at-least, 100%) on every fluid trunk, `mdrn-ultimate-loader` (type input) into a `void-chest` below every output belt, and a pole row under the sinks. Flow runs south. Pole wires are stored in each blueprint (`"wires": [[a, 5, b, 5]]`, 5 = pole copper connector).

| Slice | Harness (in `v2\gen\`) | Entities | Sources | Sinks | Machines | Machine MW |
|---|---|---|---|---|---|---|
| 1a tinned cable | `cable_slice_slice_harness.txt` | 1,501 | 18 | 18 | 90 | 32.4 |
| 1b plain + gilded cable | `cable_slice_1b_harness.txt` | 356 | 6 | 9 | 36 | 13.0 |
| 2 solder | `solder_slice_harness.txt` | 1,086 | 16 | 8 | 72 | 23.5 |
| 4 resin, wood, plastic, glass, nitride, carbon | `slice4_harness.txt` | 1,573 | 21 (11 belts, 10 fluid) | 22 | 155 | 61.8 |
| 5 components | `slice5_harness.txt` | 4,598 | 76 | 40 | 310 | 111.6 |
| 6 boards | `slice6_harness.txt` | 5,581 | 116 | 64 | 353 | 127.1 |
| 7 circuits and units | `slice7_harness.txt` | 1,301 | 24 | 12 | 89 | 32.0 |
| 8 robot brain + module case | `slice8_harness.txt` | 115 | 6 | 4 | 8 | 2.9 |
| Lane packers (13 kinds) | `v2\handover\pack_harness.txt` | 241 | 26 | 13 | 0 | 0 |

Together about 16,400 entities and 404 MW of machines (plus inserters, loaders, idle drain: about 450 MW). One 810 MW plant carries that. The slice 3 harness is still in the world; leave it, power it or not, as you like.

Per recipe numbers (machines, crafts/s at full speed, need share = the gate) are in `v2\plan\slices-game-test-expect.json`, made by `v2\gen\test_expect.py`. The JSON of each harness (same name, `.json`) has every entity with its position, for fidelity checks.

Fluids on infinity pipes: slice 4 chlorine, nitrogen, heavy oil, petroleum gas, water; slice 5 sulfuric acid (integrated and processing electronics); slice 6 ferric chloride (circuit, superior, multi-layer board); slice 7 sulfuric acid (processing unit), nitric acid (advanced processing unit). Names are in each harness JSON (`infinity_settings.name`).

## Steps

1. Old server not running, v2 server up (`agent\tools\v2-start-server.cmd`), as for slice 3. The plant from the slice 3 test (`v2\gen\plant_feed.txt`) is in the world: use it. If it cannot carry the load or does not come up, use an infinity accumulator and say so (rates still count, MW does not).
2. **Wires first, on slice 8** (smallest): import it once the way you imported slice 3 and once through `build_blueprint` (import the string into a blueprint item, build with force, revive the ghosts with raise events). Count electric networks among its poles each way. Expected: 1 network if the stored wires are restored. Use whichever way gives 1 network and keeps `ee-infinity-loader` working (its hidden chest needs the raise event); if neither restores wires, connect them from the blueprint's `wires` list in your import script (each entry `[a, 5, b, 5]` = copper wire between entity numbers a and b). Report which way worked.
3. Place every harness in free space away from the origin (keep the area around (0,0) and the plant free for the later setup), at least 20 tiles apart, joined to the plant by poles. Sizes: 1a 80 x 34, 1b 52 x 28, 2 64 x 35, 4 157 x 34, 5 294 x 37, 6 469 x 64, 7 97 x 34, 8 28 x 11, packers 101 x 8.
4. Fidelity per harness: built against blueprint counts per entity name, machine recipes, loader filters (both lanes), custom inserter vectors (sample), pipe-to-ground directions on the fluid blocks, infinity pipe fluid names. List every difference.
5. Warm up 180 game seconds (fluid blocks fill their trunks first), then ten consecutive 60 s windows. Per recipe and harness: crafts/s from the machines' `products_finished`; status histogram per window (working, item_ingredient_shortage, fluid_ingredient_shortage / no_input_fluid, full_output, no_power, other); electric draw per harness if you can separate it, else the total. For the lane packers: items/s on each lane of the 13 packed belts at their last tile.
6. Gates:
   - each recipe: mean crafts/s over the ten windows at least its need share in the expect file (counting tolerance 0.5%), no window below 98% of it;
   - no machine in `no_power`; no fluid machine short of fluid after warm-up;
   - lane packers: each packed lane at least its design rate (`design_P`, `design_Q` in `v2\handover\pack_harness_report.json`); from these, the belt-to-belt rate of one fast inserter (design assumes 9.92 /s);
   - report every machine below 100% working and why (position along its belt, lane, inserter), as in slice 3.
7. Things to watch, with the number:
   - 15 blocks have no spare machine (crafts at full speed = need exactly, margin 0 in the expect file: basic and cp-electronic boards, circuit, superior, cp-advanced, cp-processing, phenolic, integrated electronics, advanced circuit, electronic circuit, processing unit, robot brain, gilded cable, glass, nitride). Any loss shows up as a failed gate: say how big.
   - Slice 1b plain cable belts carry 32 /s per lane at full speed (85%, our rule is 80%, slice 3 showed a loss at 90%): does the last machine on each of the 7 belts keep 100%?
   - Slice 1a was re-laid from 6 x 3 to 9 x 2 cells so its output lanes carry 24 /s (was 36 = 96%).
   - Split-lane input belts (one item per lane, filled here by loaders with two filters) on slices 5, 6, 7, 8: does each machine get both items?
   - Electronics machines with fluid (pitch 3, pipe-to-ground jumps under the trunks): any `no_input_fluid`?
8. Plain Save, then Save as `factorio-testworld-v2-slices test` (`agent\tools\v2-save-as.cmd`). Stop the v2 server at the end; do not restart the old server.

## Part C, only if time allows (about 30 minutes): pipe limits

Known: one line carried 2,172 petroleum gas + 1,086 chlorine /s to 32 plants over up to 185 pipes; segments of about 400 or more fluid boxes stopped every plant (cause unknown).

1. Read from the game prototypes: `max_pipeline_extent` of the fluid boxes of `pipe`, the plain and copper-tungsten pipe-to-ground, `bob-pump-4`, `infinity-pipe` and `storage-tank` (Factorio 2 default is 320; mod ducts show 1000 in our dump). Hypothesis: the 400-box cutoff is this extent limit.
2. Straight line: infinity pipe (water, at-least 100%) -> N plain pipes -> `bob-pump-4` -> empty `storage-tank`; flow = tank fill rate over 60 ticks (then empty the tank by script and repeat). N = 50, 185, 300, 319, 320, 321, 400. Same with copper-tungsten pipe-to-ground chains of the same tile extents (does the limit count tiles or boxes?).
3. If the pump is the limit everywhere below the cutoff, say so: then the line carries at least that much.
4. Joseph's rule (2026-12-12): when the game shows a pipe as overextended, put a 4,800 /s pump (`bob-pump-4`) in the line. Check it: the N = 400 line with one `bob-pump-4` in the middle should flow again; report the flow.

## Finding for later tests

One sink (`mdrn-ultimate-loader` into a `void-chest`) took only 56 to 59 items/s from a packed belt in every packer run, the east lane of a south-flowing belt first; the west lane then backed up. Slice 3's wafer belts passed 61.5 /s through one sink, so the limit depends on how the items sit on the belt; why is not established. Packer 5 looked 10.8% short until its belt was split to two sinks (`v2/measured/slices/pack5_variants3.md`). A harness output that carries more than about 50 /s needs a splitter and two sinks. The slices all passed with one sink per belt, so their results stand.

## Deliverables (in the repo folder, do not commit or push)

`v2\measured\slices\` with `results.json` (all numbers above, per window, per harness and recipe), `results.md` (short table per slice: designed against measured, gate pass or fail, surprises), `fidelity.json`, the wires finding (step 2), Part C results if done, and the scripts you used. Report anything that contradicts the design, with the number.

## Rules

Work only inside `C:\projects\modded-bobs-automation-test`. Do not touch the old world's save, `blueprints\components\components automation blueprint book.txt` (it has an unrelated local change), or `.git`. No deletions of files. Never write the RCON password into any file or message.
