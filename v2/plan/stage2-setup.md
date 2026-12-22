# Stage 2 in the game: setup procedure (plan for the session on the PC)

Status: **first game test 2026-12-13 failed, fixes made 2026-12-14 (round 2 not run yet).** Round 1 findings: ore painted at 8,000 gave only 2.7% yield (6.4 /s per drill; the one-drill test shows items/s = 8 x 1.5 x (1 + speed bonus) x amount / 300,000 with the infinite minimum 60,000 as floor), sulfur and sulfuric-acid recipes are locked in Bob's, offshore pumps are 1.2 wide (one per 2 tiles), 20 coal per boiler is not a start. Round 2 changes: ore at 60,000 (20% yield, about 50 /s per drill, never depletes), 9 pumps in the waterworks and 2 per plant inlet, `import_bp.py` enables the locked recipes, `bootstrap.py` pre-fills the coal belts (`coal_belts` in `final_s2_setup.json`, 1,144 tiles) and gives every boiler 200 coal. Start round 2 from the save `factorio-testworld-v2-before-stage2` (copy it over `factorio-testworld-v2.zip`), because the stalled world holds 8,000 ore and water tiles.

**Round 3 (2026-12-14, runs 1 and 2 failed):** run 1 0.314 /s (crude spots fell to the 20% floor), run 2 with the crude top-up (`game/topup_crude.py`, spots reset to 300,000 every 10 game s; a deliberate cheat Joseph chose over a bigger starting amount) 0.366 /s then stalled: **oxygen has no sink**. Electrolysis and the nitrogen plants make 608.6 /s of oxygen, the consumers (sulfur 3, steel, peroxide, nitric oxide and dioxide) use 608.4 /s, so any dip fills the pipe, the nitrogen plants block, silicon nitride starves, brains stop (a probe draining oxygen every 10 s brought back 1.05 /s). Fix in the blueprint: the oxygen manifold now ends in an overflow valve (`bob-overflow-valve`, opens above 80% full, flow east) -> pipe -> 3 `bob-void-pump` (recipe `void-bob-oxygen`, about 300 /s), so consumers come first and only a full header drains. final_s2.txt has 65,021 entities (+36 vs round 2). Check in the game after the import: the valve at (295.5, 295.5) passes oxygen when the header is above 80% (void pumps working), and the valve is not open at the start.

**Round 4 (2026-12-14, run 3 = 0.526 /s):** the oxygen valve worked (595 /s made, 325 used, 270 voided, header held near 80%). Two new limits: (1) the alumina block (34 machines) had ONE input belt shared by both column sides: sodium hydroxide and bauxite ore need 67.2 /s each, one lane carries 37.5, so 37.5 / 64 = 0.586, the flat rate of the first 60 windows; fixed in `gen_stage2.py` (`two_belt`: one input belt per side, block 14 x 51, 2 input ports of 33.6 /s per item). (2) Chlorine from brine electrolysis had no sink: it filled up by window 40, 39 of 55 electrolysers blocked, sodium hydroxide fell, hence the decline after window 60; fixed with the same overflow valve + 3 void pumps (`OVERFLOW = (oxygen, chlorine)` in `extract.py`). The first alumina fix (4 columns, 26 x 27) made the fluid router fail 1 to 2 nets in 15 layout variants; the one-extra-column fix routes with the default layout. New blueprint: `final_s2.txt` md5 below, 65,0xx entities. Other greedy sinks to watch: `bob-sodium-hydroxide-sink` (2 chemical plants, can take about 70 NaOH /s) competes with alumina when sodium hydroxide is short.

**Round 5 (2026-12-14 to 17, run 4 = 0.943 /s, steady 0.92):** the bauxite diagnostic (`v2/measured/stage2/diag-bauxite`, PC) showed no loss on the way: each drill drops only about 29.5 /s onto a free lane (blocked 12% of the time even on an empty belt), so an ore belt with 2 drills gives about 59 /s, not 75; alumina got 59.4 of 64 crafts/s. All fields now size belts at 58 /s: 100 drills instead of 78 (copper 15 belts, coal 10, tin 10, quartz, iron and stone 3, gold and bauxite 2). Hydrogen chloride is oversupplied but does not limit anything, so no valve there. The sodium hydroxide split (alumina 58.9, sink 58.5) is not short.

**Result: STAGE 2 PASSED (run 7, 2026-12-17, accepted by Joseph).** Mean 1.0047 robot brain 4 /s over 2 game hours, fed from the ground (ore, water, crude), steady about 1.008 /s from window 48, last 30 windows 1.007; power mean 1,736 MW, peak 1,751 MW; no stall, no input dry; petroleum gas feeds full (0.96), hydrogen sulfide valve voids about 27 /s, oxygen 34 /s, chlorine valve never opened. Recorded exception: the lowest 10-window block is 0.948 (windows 28-40, lowest window 0.917): the start buffers from the bootstrap run out between minutes 28 and 47 and the line settles to its steady rate; nothing is short in steady state. Joseph chose to accept the run with this dip recorded rather than rerun with a 50-minute warm-up. Lowest recipe: carbon dioxide oil processing 0.974 (output-blocked by heavy oil, limits nothing). Run history: 0.314 (crude depleted), 0.366 (oxygen stall), 0.526 (alumina belt, chlorine), 0.943 (drill drop 29.5 /s), 0.982 (unmirrored packers, iron lane), 0.987 (petroleum gas / hydrogen sulfide), 1.005.

**Round 7 (2026-12-17, run 6 = 0.987 /s, steady 0.977):** the mirrored packers fixed the iron feed (542 and 543 now full), but the run 6 diagnostic (`v2/measured/stage2/diag-run6`, PC) found the next limit: petroleum gas. Feed 547 (plastic bar) stayed empty all run, the tail plastic bar plants missed petroleum gas 3-13%, and that starved electronic components, then the board and processing unit chain, then 2 of the 6 robot brain assemblers (APU short). The cause is hydrogen sulfide: the sulfur block (bob-sulfur-3) is 14.8% blocked by surplus sulfur, so hydrogen sulfide backs up and the sweetening plants (the largest petroleum gas source, 1,395 /s) are output-blocked 8.1%; petroleum gas made 2,220 /s against 2,267 needed. On a copy, adding 80 petroleum gas /s at feed 547, or voiding the hydrogen sulfide, gave 1.000 /s. Fix: hydrogen sulfide joins the overflow fluids (`extract.OVERFLOW`): it now always gets a manifold with an overflow valve (opens above 80%) and 3 void pumps (void-bob-hydrogen-sulfide), so sweetening never waits for the sulfur block. Heavy oil (carbon dioxide oil processing output-blocked 13.7%) only costs light oil and is left as is. Rebuilt: 564 x 904, 65,347 entities, routed first try, all checks 0 errors, lane check 1.0, 1,213 coal belt tiles; `final_s2.txt` md5 a640160e6ebacd927a3dc3423040fb01. Run 7 starts from the save `factorio-testworld-v2-before-stage2-2` exactly as run 5 and 6; the valve check now covers 3 valves.

**Round 6 (2026-12-17, run 5 = 0.982 /s, steady 0.973):** the run 5 diagnostic (`v2/measured/stage2/diag-run5`, PC) traced the shortfall to iron plate: factory feed 542 (electronic circuit) got 53.3 of 62.4 /s while its sibling 543 was backed up, and the last furnaces of two iron columns were output-blocked 17%. Injecting about 9 iron plates/s gave about 1.05 /s. The slide from 0.99 to 0.97 was only the start buffers running out. Cause: none of the 12 stage 2 lane packers was mirrored (the factory got that fix before its run 5), so the 4 iron packers of the sulfuric acid block emptied one lane of the iron distributor; that lane ran short for feed 542 while the other lane backed up into the furnaces. Fix in `assemble2.py`: each packer, largest first, takes the orientation (plain or mirrored) that keeps its two items' packer demand most even over the two lanes (6 of 12 now mirrored), and a new lane check runs the splitter simulation per lane (37.5 /s per lane, packers on their near lane, far lane where the near lane runs dry) for every distributor and stops the build below 0.995. Without mirroring it flags iron plate 0.874 (game: 53.3 / 62.4 = 0.854) and sodium hydroxide 0.871; with it all 23 distributors reach 1.0. Petroleum gas feed 547 (almost empty pipe) is not a limiter: the three factory petroleum gas feeds join one pipe network inside the plastic block. Rebuilt: 564 x 904, 65,322 entities, all checks 0 errors, routed first try, 1,212 coal belt tiles; `final_s2.txt` md5 bd110c7c495ee707d2852952e3508758. Run 6 starts from the save `factorio-testworld-v2-before-stage2-2` exactly as run 5.

Original status: prepared, not run. It needs Joseph's typed go before any game run. Stage 2 is the offline design in `v2/stage2/` (main at 0ded64f): ore fields, waterworks, oilfield, 38 processing blocks and 3 coal steam plants around the factory that made 1.000 robot brain 4 /s in run 5.

Goal of the game test: the same factory, but fed from the ground instead of from boundary loaders, still delivers at least 0.995 /s. Everything is built from one blueprint, `v2/stage2/final_s2.txt`.

## What is imported

| | |
|---|---|
| Blueprint | `v2/stage2/final_s2.txt` (JSON: `final_s2.json`, 64,961 entities) |
| Extent | x 4.5 to 556, y 4.5 to 902.5 (553 x 900 tiles), blueprint coordinates = world coordinates (factory top left tile as in the earlier runs) |
| Sources | 78 `bob-mining-drill-4`, 5 `bob-pumpjack-3`, 28 `offshore-pump` (9 waterworks, 4 per plant) |
| Machines | 1,993 stage 2 processing machines plus the 1,306 of the factory |
| Pipes | 98 `bob-pump-4` in long pipe runs, 69 `bob-void-pump` for unused byproducts |
| Power | 3 plants of 90 `bob-boiler-5` and 90 `bob-steam-turbine-3` (810 MW each), design load about 1,840 MW (factory 525 measured, stage 2 about 1,315 estimated) |
| Not in it | no `ee-infinity-loader`, no `infinity-pipe`, no void chests at the boundary (the factory output still goes into 2 void chests as in run 5) |

## World preparation (new, before the import)

`v2/stage2/final_s2_setup.json` lists the ground the blueprint expects, in blueprint coordinates. The v2 world is the flat Editor Extensions scenario, so only the sources need painting.

1. **State and backup.** v2 server up (`agent\tools\v2-start-server.cmd`), the old world never touched. Plain save, then Save as `factorio-testworld-v2-before-stage2` and a zip copy `backup-<date>-before-stage2.zip`. The world holds `...-final-assembly-5` as the factory reference.
2. **Chunks.** Generate x -20 to 580, y -20 to 930 (`request_to_generate_chunks` + `force_generate_chunk_requests`). The world is the Editor Extensions scenario, which is already completely flat with no obstructions (Joseph, 2026-12-13), so no flattening is needed.
3. **Check only.** Count water, cliffs, trees and resources in that rectangle; expected 0 each. Report anything else instead of removing it.
4. **Clear the surface** of every entity except characters (the factory of run 5 is replaced by the factory inside the stage 2 blueprint). Count entities by name before and after.
5. **Paint the sources** from `final_s2_setup.json`:
   - 10 ore areas along the north edge (y 3 to 8): one `creative-mod_infinite-*` resource entity per tile, 60,000 per tile (the infinite variants of Editor Extensions; the minimum of the infinite resource, 20% yield, about 50 items/s per drill with 8 super speed modules). Verify each prototype name exists in the game before painting.
   - 5 crude oil spots at y 345.5, x 5.5 to 17.5, 300,000 each (100% yield).
   - 7 water strips (1 waterworks, 6 at the plants): `set_tiles` to `water` over each listed area. Check that every offshore pump of the blueprint touches water after the import.

## Import

Same method as run 5: string into a blueprint item through RCON in pieces, `build_blueprint` with force and `raise_built`, then revive every ghost (`ee-infinity-loader` is not needed here, but power poles and wires must come out right). Aim for shift (0, 0); if the build is shifted, note it and use it in every check. 64,961 ghosts is about 2.2 times run 5, so expect a longer import; do it in the paused game and report the time.

After the import:
1. **Modules.** A script import does not fill module requests. Insert 8 `ee-super-speed-module` into every `bob-mining-drill-4` and 5 into every `bob-pumpjack-3`, then read the module inventories back (78 and 5 entities, all full).
2. **Wires.** Pole wires were lost after script import in slice 3. Check that all poles of the three plants and the factory are one network (expected 1, as in `connect.py` and the wire check). If not, restore the wires from the blueprint with `v2/tools/add_wires.py` logic.
3. **Fidelity** against `final_s2.json`: counts per entity name, positions and directions of all machines, recipes of all machines, module counts, `pipe-to-ground` and underground belt directions, custom inserter vectors on a sample of at least 200 inserters, electric networks: expected 1. List every difference.

## Bootstrap (the one thing that differs from run 5)

In run 5 the plant was fed by an infinity loader. Here the coal comes from drills that need power that needs coal.

1. `bootstrap.py` fills every coal belt tile of the coal nets with coal (so coal is at the boilers at once, the belt is about 950 tiles) and puts 200 coal (a full stack) into each of the 270 boilers. Round 1 showed 20 coal lasts only about 9 s at full power and boiler inserters need power.
2. Start the game. Coal reaches the boilers by belt from the coal field (8 belts, 2 drills each). Watch the lowest boiler fuel; if it falls to 0 before the belt delivers, put 50 more into the boilers of that plant.
3. Offshore pumps need no power. `bob-pump-4`, drills and processing machines start once the grid has power; do not tune anything by hand.

## Smoke test, 10 game minutes, sampled every 60 s

Same sampler as run 5 (`v2/measured/final5/smoke.py`), plus:
- per ore field: items per second on each ore belt, both lanes (**one drill should fill one lane, 37.5 /s**; this is the first open point);
- coal: fuel of the lowest boiler per plant, coal belt rate into each plant (about 202 /s per plant at full load, less in practice);
- fluids: for every pipe run longer than 200 tiles, the fluid amount at the far end and the `bob-pump-4` flows (320 tile per axis limit; a pipe flagged "overextended" gets a `bob-pump-4`, report where);
- power: MW produced and demanded per plant, expected total below 2,430 MW (3 x 810).

Gate: one electric network, no machine in `no_power` after the first 3 minutes, no machine in `other`, every fluid network filled after 5 minutes, first robot brains delivered. The rate does not have to be 1.0 yet.

## Whole chain run (separate go)

Same as step 3 of `final-assembly-setup.md`: warm up until a 60 s window reaches 0.98 /s (at most 30 game minutes, report the time), then 2 game hours as 120 windows of 60 s; gates 0.995 /s mean, no 10-window block below 0.98 /s, every recipe at or above its need (factory `final_kpi.json` and the 38 stage 2 recipes of `v2/extraction/lp.md`), no `no_power`, power below 2,430 MW. Report idle time per machine type and recipe, and which stage 2 recipe falls short first.

Expect several rounds: the factory needed five runs.

## Scripts (written, in `v2/stage2/game/`, adapted from `v2/measured/final5/`)

Order: `world.py`, `import_bp.py`, `fidelity.py`, `bootstrap.py`, `smoke.py`, then `run.py`. Results go to `v2/measured/stage2/`. Ore areas are half-open `[x0,y0,x1,y1)`; `world.py` stops, before clearing anything, if the terrain is not clean. All scripts refuse a server that was not started by `testworld.py serve` (restart an older server once). They take code, blueprint and data from their own checkout; in a git worktree set `TESI_ROOT` to the main checkout, which holds `factorio-test/` and `.rcon-password`. `S2_DESIGN=candidate/final_s2` imports and measures a rebuild that is not published yet.

| Script | Does |
|---|---|
| `common.py` | RCON helpers (copy of final5, port 27016, password file never copied) |
| `world.py` | Writes and verifies a backup save, chunks, terrain preflight, clears the stage 2 area; stops before clearing if anything stands outside it (`--wipe-surface` clears all of Nauvis), paint ore, oil and water, count |
| `import_bp.py` | Import in pieces, shift check, modules, wire check |
| `fidelity.py` | Checks against `final_s2.json`; exit code 1 on a difference that has no known harmless cause (`fidelity_rules.py`) |
| `bootstrap.py` | Coal into the 270 boilers, report |
| `sampler.py`, `smoke.py`, `run.py` | Samplers (ore lane rates, coal, long pipes, power per plant, recipes) |

## Rules

Work only inside `C:\projects\modded-bobs-automation-test` and the v2 world, never touch the old world's save, `.git` or the unrelated local blueprint book change. Never write the RCON password into any file or message. Results go to `v2\measured\stage2\` and are not committed or pushed unless Joseph asks. Saves: `factorio-testworld-v2-before-stage2` and `factorio-testworld-v2-stage2-1` (then -2, ...).

## Start-up fix run: sodium hydroxide overflow (2026-12-18, needs Joseph's typed go)

The balancer stage 2 run reached 1.005 /s only from minute 91 (mean 0.936). Cause (`v2/measured/stage2/balancers/diag-startup/live.md`): while the factory is idle, alumina takes no sodium hydroxide and the chemical sink runs out of sulfuric acid, so 46 of 55 brine electrolysers block with NaOH, chlorine stops, and silicon and titanium plate starve. Fix (commit 22245b6, `assemble2.overflow_head`): a priority splitter on each of the 3 NaOH belts in front of the distributor; only when the distributor backs up do items go to 21 electric incinerators (1 `ee-super-speed-module` each, 3.5 /s, 73.5 /s in all; the design of that day assumed 7 /s, see [the data re-dump](../../agent/tools/data_export/README.md)). `final_s2.txt` md5 b4524f1a645a734fb3d26e017cc96a42, 134,672 entities, 0 errors.

Procedure as for the balancer stage 2 run, starting **cold** (fresh import, nothing pre-filled except the coal bootstrap):
1. Save as `factorio-testworld-v2-before-run-s2-overflow`.
2. `world.py`, `import_bp.py` (now also puts 1 module into each electric incinerator and enables `item-bob-sodium-hydroxide-incineration`), `fidelity.py`, `bootstrap.py`, `smoke.py`, then `run.py` with the crude top-up. Results into `v2/measured/stage2/overflow/`.
3. Extra checks:
   - in the first 30 minutes, minute by minute: incineration crafts /s (NaOH burned), brine electrolysis working share, chlorine fill;
   - in steady state, incineration should be close to 0 /s and alumina at its need;
   - confirm in the game that each NaOH splitter sends items to the distributor side first: if the incinerators burn about 40 /s in steady state, `output_priority` points the wrong way. Swap 'right' for 'left' in `overflow_head` and rebuild.
4. Save as `factorio-testworld-v2-stage2-overflow`.

Known sampler leftovers: the alumina belt probe and the petroleum gas feed probe use coordinates of older layouts, so treat their numbers as noise.

## Ferric chloride +3 machines (ramp fix; run 2026-12-18: 0.9900 /s)

Stage 2 start-up climb (0.8 /s in minutes 11-40) coincides with ferric chloride pipe fill 0.40 -> 0.93 and circuit-board fluid shortage (22%) while the block had only 1% spare (10 machines built, 9.9 needed). `gen_stage2.py` now accepts `EXTRA_MACHINES=recipe:n,...`; the committed blocks were generated with `EXTRA_MACHINES=bob-ferric-chloride-solution:3` (since 2026-12-21 these 3 are in `v2/data/design.json`, `extra_machines`, so a plain `gen_stage2.py` gives them; before, a rebuild without the variable silently lost them) (13 machines, 9 x 39). Rebuild: `final_s2.txt` md5 `f54d9cfaf1433dd8b671649079d92a56`, 134,589 entities, 0 validate/connect/pairing/power/extraction errors (one sour-gas pipe failed on the first pass, fixed by the restart-first router; build 54 min). Run it like the overflow run (cold start, same setup) and compare the climb in minutes 11-40 with `v2/measured/stage2/overflow`.

## Rebuild from the current plan (2026-12-22)

`assemble2.py` on the current plan gives 11 coal belts instead of 10 (582.3 coal /s needed, 580 from 10 belts). Two builds, one of them with the re-dumped game data, gave the same file: SHA-256 `cd4ebf126c39edf7f891d0cd6517a713797e3f983dd9fccf7592aee80f0be2b3`, 134,956 entities, 0 errors. With the `lp.json` from before commit de6a00a the same code still gives the old file byte for byte, so the plan is the only cause of the difference. Game run, cold start: 0.9957 /s mean, 1,738 MW ([results](../measured/stage2/rebuild/run.md)); it was the exported build until the start-up fix.

## Start-up fix (2026-12-22)

New factory (`v2/assembly/final.txt`, SHA-256 8d528d26...), silicon plates behind one balancer, 3 more water electrolysers, 1 more pure water machine; causes and figures in step 16 of the [main README](../../README.md). `final_s2.txt` SHA-256 `f2d3b70a73827c069b44b1bd5ddc3fee3f352bb862514f835b5b6e0df9b3649e`, 134,620 entities, 0 errors. Game run, cold start: 1.0003 /s mean, lowest 10-window block 0.972, 1,745 MW ([results](../measured/stage2/ramp-fix/run.md)); this is the exported build. One command does the whole run: `python v2/tools/run_series.py stage2 OUT --live-copy NAME --base SAVE`, where SAVE is a world without water in the stage 2 area.

## Which blueprint a run measured

`import_bp.py` stores the blueprint's SHA-256, the git commit and the game's active mods inside the world, and `run.py` copies them into `run.json`. `export/build_export.py` only accepts a run whose digest matches the committed blueprint, so after a rebuild: import again, run, then point `DELIVERABLES` in `build_export.py` at the new `run.json`. A factory-only run script has to write the same `provenance` block (`tesi/provenance.py`).
