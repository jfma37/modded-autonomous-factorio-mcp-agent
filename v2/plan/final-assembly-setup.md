# Setting up the final assembly in the v2 world (plan for the session on the PC)

Status: **fifth run done 2026-12-13: 1.000 /s, every gate passed** (results `v2/measured/final5/`). Fourth run: 0.963 /s, lane imbalance at packer 9 (`v2/measured/final4/`). Third run: 0.947 /s. Earlier: **first run done 2026-12-13** (setup and smoke test passed; whole-chain run 0.696 /s, limited by the resin distributor; results in `v2/measured/final/run.md`). Distributors rebuilt to pass the splitter simulation and the infinity pipe temperature fixed, so the procedure below is now a **rerun** (see "Rerun"). Original status: prepared, not run. It needs Joseph's go-ahead, because step 2 removes everything that is in the v2 world now (the slice test harnesses, the Part C pipe lines, the slice 3 harness and the old plant). All of that is already saved as `factorio-testworld-v2-slices test`, and step 1 takes one more backup first.

Goal: bring the whole factory (`v2/assembly/final.txt`, one blueprint with the factory, the boundary sources and the 810 MW plant) into the v2 world, prove it was built exactly as designed, start the plant, and run a short smoke test. The 2 game hour whole-chain run is step 3 below and needs its own go-ahead (it can follow straight on if Joseph approves both).

Not part of this: optimisation (compaction), export of a thesis version, the old world (never touched).

## What gets imported

| | |
|---|---|
| Blueprint | `v2\assembly\final.txt` (0eN string, 240,933 characters); the same content as JSON in `final.json` (positions of every entity, for checks) |
| Entities | 28,719 after the distributor fix (first build: 27,789; counts per name in `final_report.json`, `counts`) |
| Factory box | 311 x 442 tiles after the distributor fix (first build 311 x 388), blueprint tiles from (0, 0) |
| Plant | 67 x 56 tiles west of the factory (x -73 to -7): 90 `bob-boiler-5`, 90 `bob-steam-turbine-3`, 3 coal `ee-infinity-loader`, 2 water `infinity-pipe`, 12 substations |
| Whole blueprint | 384 x 388 tiles, x -73 to 310 |
| Boundary | 65 `ee-infinity-loader` (type output, both lane filters set) and 29 `infinity-pipe` (at-least 100%, fluid name set) on the factory edge |
| Output | robot brains leave block 8 through 2 `mdrn-ultimate-loader` (type input) into 2 `void-chest` (loaders at blueprint tiles (109, 349) and (120, 349), right under block 8, chests one tile below) |
| Power | one copper network: 133 `bob-substation-4`, 330 `bob-medium-electric-pole-4`, all wires stored in the blueprint |
| Expected numbers | `v2\assembly\final_kpi.json`: machines per recipe, crafts/s need (`recipes[].crafts_need`), entity counts, power estimate |

Expected power at full rate: about **534 MW** (measured slice test 555.7 MW minus 25.2 MW of test sink loaders, plus 159 lane packer inserters). Upper bound with every inserter at full duty: about 600 MW. The plant serves up to 805 MW and collapses to 0 at exactly 810 MW, so there is room.

## Rerun after the distributor fix

The world now holds the first build (saved as `factorio-testworld-v2-final-assembly`). Do steps 1 to 8 and step 3 again with these changes:
- Step 1: Save as `factorio-testworld-v2-before-rerun` and a zip copy `backup-<date>-before-rerun.zip`.
- Step 2: the only entities are the first build: remove them all (except characters), count before and after.
- Step 4: import `v2\assembly\final.txt` as it is: the infinity pipes now carry each fluid's default temperature (25 degrees, water 15), no corrected copy needed. New numbers (after the packer re-rating as well): factory 311 x 442 tiles, 28,719 entities, 1,239 splitters (counts in `final_report.json`).
- Step 8 and the run: Save as `factorio-testworld-v2-final-assembly-2`. Run unthrottled as before (game speed as high as UPS allows, windows in ticks).
- Extra in step 3: for each of the 32 distributors, the delivered rate on each output belt against its demand (`v2\handover\handover.json`, `distributors[item].sim.delivered` is what the simulation expects).

## Fourth run: about 5% spare machines (2026-12-13)

Third run: 0.947 /s, with 15 recipes at exactly full load and no single cause left. Joseph chose (card, 2026-12-13) to size every recipe for 1.05 x the need: line sheet `--scale 1.05`, slices, hand-overs and assembly rebuilt. The world holds the third build (`factorio-testworld-v2-final-assembly-3`). Do steps 1 to 8 and step 3 again with these changes:
- Step 1: Save as `factorio-testworld-v2-before-rerun-4` and a zip copy `backup-<date>-before-rerun-4.zip`.
- Step 2: the only entities are the third build: remove them all (except characters), count before and after.
- Step 3: the factory is now **339 x 445** tiles (x 0 to 338, y 0 to 444), whole blueprint x -73 to 338: generate chunks for x -100 to 370, y -30 to 480.
- Step 4: import `v2\assembly\final.txt` (md5 in the commit message). **29,842 entities**, 1,306 machines (was 1,244), 967 splitters, 70 `ee-infinity-loader`, 33 `infinity-pipe`, 172 substations + 349 medium poles (one network). Robot brains now leave through the 2 `mdrn-ultimate-loader` at (105.5, 403.5) and (116.5, 403.5).
- Expected per recipe: `v2\assembly\final_kpi.json` `recipes[]` (`crafts_need` is at 1.0 /s; every recipe has at least 5% spare capacity, `crafts_cap`).
- Step 8 and the run: Save as `factorio-testworld-v2-final-assembly-4`. Unthrottled as before (windows in ticks), warm-up then 2 game hours, same gates, plus the 10-window minimum.
- Report as in the third run (`v2\measured\final3\` scripts can be reused), into `v2\measured\final4\`. If the rate is below 0.995 /s, trace the shortest recipe back to its cause as in `final2\diag2`.

## Fifth run: mirrored lane packers (2026-12-13)

Fourth run: **0.963 /s** (lowest window 0.917, lowest 10-window block 0.957), 507 MW, idle 9.2%, 31 of 34 recipes at 0.963 to 0.972 of need, import 29,842 of 29,842. Cause (lane balance, not machines): a packer's inserters stand on one side of each input belt and empty the near lane first. The 4 copies of packer 9 took 101.9 /s of electronic components from the right lane and 2.2 /s from the left. All right-lane takers together drew 326 /s, the right lane's supply limit (half of the 651 /s the makers can make, filled about 50/50), while the left-lane takers drew only 271 /s; the surplus on the left lane backed up into the makers (full output 8.2%) and everything downstream ran about 4% short. The splitter simulation treats a belt as one lane, so it could not see this.

Fix (`v2/assembly/model.py`, `mirror_packer`): every second copy of each packer kind is mirrored left to right (P input on the east, Q on the west), so it empties the other lane of each item. Packer 9: 2 of 4 copies mirrored, which moves about 51 /s of electronic components to the left lane (right about 275 /s, left about 322 /s, both under 325). The same applies to packers 1, 3, 4, 5, 6, 7, 8, 10, 11 and 12 (several copies each).

Rebuilt: 545 belt nets routed, 0 overused, 0 errors in every check; **29,789 entities** (65 fewer belts, 12 more undergrounds), the same 1,306 machines. `final.txt` md5 ce92d042f0b218c1fc04848ff91df4fd. The world holds the fourth build (`factorio-testworld-v2-final-assembly-4`). Do steps 1 to 8 and step 3 again as in the fourth run, with:
- Step 1: Save as `factorio-testworld-v2-before-rerun-5` and a zip copy `backup-<date>-before-rerun-5.zip`.
- Step 4: import `v2\assembly\final.txt` (md5 above, 29,842 -> 29,789 entities; counts in `final_report.json`).
- Step 8 and the run: Save as `factorio-testworld-v2-final-assembly-5`; results into `v2\measured\final5\`.
- Extra: on the 4 packer 9 Q input belts, report both lanes (rate and items per tile) as in the fourth run's diagnosis, and the electronic components makers' full-output share.

## Steps

1. **State and backup.** Old server not running; v2 server up (`agent\tools\v2-start-server.cmd`), the same way as for the slice tests. Plain save, then Save as `factorio-testworld-v2-before-final-assembly` (`agent\tools\v2-save-as.cmd`), and copy the save zip to `factorio-test\saves\backup-<date>-before-final-assembly.zip` as done before the packer rounds.
2. **Clear the surface.** Count entities by name, then destroy every entity on the v2 surface except characters (harnesses at x 400 to 800, y 412 to 860, Part C lines south of them, slice 3 harness and old plant near (140, 0)). Count again: expected 0 apart from characters. Terrain stays. List anything that would not go.
3. **Chunks.** Generate the area x -100 to 340, y -30 to 420 (`request_to_generate_chunks` + `force_generate_chunk_requests`) and check the tiles there are buildable (no water, no cliffs, no resources).
4. **Import.** Use the way that restored the wires in the slice tests: string into a blueprint item, `build_blueprint` with force, revive every ghost with raise events (`raise_built`), so `ee-infinity-loader` gets its hidden chest. Aim for blueprint coordinates = world coordinates (factory top left tile at (0, 0)). After building, compare entity 1 of `final.json` with what stands there; if the build is shifted, note the shift and use it in every check below.
5. **Fidelity** against `final.json`, listing every difference:
   - count per entity name (27,789 in all);
   - every entity at its position and direction (shift applied);
   - machine recipes (1,244 machines);
   - `ee-infinity-loader` type and both lane filters (68);
   - `infinity-pipe` fluid names (31);
   - pipe-to-ground directions (`bob-copper-tungsten-pipe-to-ground` 156, `pipe-to-ground` 718), underground belt types (4,166);
   - custom inserter vectors on a sample of at least 200 inserters;
   - electric networks among all poles: expected **1**.
6. **Start the plant.** 20 coal into the fuel slot of each of the 90 boilers (cold start kick, as measured on 2026-12-12); after that the 3 coal loaders keep them fed.
7. **Smoke test, 10 game minutes,** sampled every 60 s:
   - plant output and demand (MW), lowest boiler fuel;
   - status histogram per block (working, item_ingredient_shortage, fluid_ingredient_shortage / no_input_fluid, full_output, no_power, other);
   - after 5 minutes: every fluid machine has its fluid, every boundary loader is moving items (belt in front not empty);
   - robot brains in the 2 void chests: time of the first one and the count in the last 60 s.

   Gate: one electric network, no machine in `no_power` at any sample, power below 805 MW, every fluid network filled after 5 minutes, no machine in `other` (missing recipe, blocked output into nothing), first robot brains delivered. The rate does not have to be 1.0 yet: the chain is still filling.
8. Plain save, then Save as `factorio-testworld-v2-final-assembly`. Leave the v2 server as you found it (running if Joseph is connected); do not start the old server.

## Step 3: whole-chain run (separate go-ahead)

1. Warm up until a 60 s window gives at least 0.98 robot brains /s, at most 30 game minutes. Report the time it took.
2. Then 2 game hours as 120 windows of 60 s. Per window: robot brains into the void chests, crafts/s per recipe (`products_finished`), status histogram per recipe, plant MW, game ticks per real second (UPS).
3. Gates:
   - robot brain 4: mean over the 120 windows at least 0.995 /s (0.5% counting tolerance as in the slice tests), no block of 10 windows below 0.98 /s;
   - every recipe at or above its `crafts_need` in `final_kpi.json` (same tolerance);
   - no machine in `no_power`; power below 805 MW.

   The step table asked for 1.0 /s "with 10% margin". The design has no spare robot brain machine (5 machines, need 5.0), so 1.1 /s cannot happen; the gate above is the one every slice passed.
4. Idle time (thesis KPI c): per machine type and per recipe, the share of samples not `working`, and why.
5. Things to watch, with the number:
   - 17 recipes have less than 0.5% spare capacity (list in `final_kpi.md`): any loss there shows directly in the robot brain rate. Say which one first falls short.
   - The 32 distributors split evenly when nothing backs up; consumers with unequal rates (for example basic circuit board takers at 4 and 8 /s, cp-electronic 40 and 64 /s, gilded cable 33.2 and 38.8 /s) could see a small shortfall until their belts fill. Report per distributor output whether the belt in front of the consumer is full.
   - 34 connect notes say a lane group passes 80% where belts of several distributors join in the check; the slices passed their lane checks in the game. Report any machine at a belt end below 100%.
   - Fluid: longest segment 148 tiles, no pumps placed. Any machine short of fluid?

## Deliverables (in the repo folder, do not commit or push)

`v2\measured\final\` with `setup.json` (counts before and after clearing, import method, shift), `fidelity.json`, `smoke.json` and `smoke.md`, and for step 3 `run.json` (per window), `run.md` (gates, idle time, power, UPS, surprises), plus the scripts you used. Report anything that contradicts the design, with the number.

## Rules

Work only inside `C:\projects\modded-bobs-automation-test` and the v2 world. Do not touch the old world's save, `blueprints\components\components automation blueprint book.txt` (unrelated local change) or `.git`. No deletions of files (the world clear in step 2 is about entities in the v2 world only, after the backup). Never write the RCON password into any file or message.

## Run: balanced supply slack in the hand-overs (2026-12-18)

Cap diagnostic (copy of the balancers-run2 world, 0.9872 /s): the shortage at the starved cp-advanced-circuit-board machines is bob-electronic-components (columns x 109, 123) or bob-basic-electronic-components plus bob-circuit-board (x 137, 151), only at the last machine of a column; the packed belt of pack3@28 and pack3@42 has an empty lane in 100% of the samples. Cause in the generator: `plan_groups` put consumers of equal rate into one balancer and a group's supply margin was 1.0005, so the 4 bob-circuit-board groups had 0.23 / 0.23 / 10.3 / 10.3% margin (basic-electronic-components 0.27% in 4 of 6 groups); a balancer cannot move items between groups.

Change (`v2/handover/distlib.py`, opt-in with env `SPREAD=1` since the run below; default off = the old plans, `MIN_GROUP_MARGIN` default 0.02): the old plan is built first; when its thinnest group is under 2% the generator tries mixed pairing (largest, smallest, 2nd largest ... in one balancer) with group margins 1.03, 1.02, 1.01, keeps the first plan that also passes the per-lane simulation, else the one with the best margin. Result: bob-circuit-board 0.23% -> 5.0%, bob-superior-circuit-board 0.23% -> 5.0%, bob-silicon-wafer -0.1% -> 3.1%, plastic-bar -2.6% -> 3.8%, bob-basic-electronic-components 0.27% -> 0.96% (best that passes the lane simulation). Splitter-row distributors (bob-electronic-components, bob-solder, processing-unit) unchanged. Machine count unchanged.

Rebuilt factory: 339 x 398 (unchanged), 52,276 entities, 0 validate / connect / pairing / unpowered errors, `final.txt` md5 `4fcf0d5e14a1a9ae317a0aececcb629a`. Stage 2 (`final_s2`) embeds the OLD factory: if this change holds in the game, stage 2 must be rebuilt on it (about 55 min).

Game run (needs Joseph's typed go): from the factory save used for balancers run 2, import the new `final.txt` the same way as in "Run 2", 2 h, compare with `v2/measured/balancers/` (0.9961) and `v2/measured/diag-cap` (0.9872): brains /s, cp-advanced-circuit-board, advanced-circuit, processing-unit and APU status, pack3@28 / pack3@42 lanes.

Result of the run (2026-12-18, 8f13551, `final.txt` md5 4fcf0d5e): 0.9868 /s mean (balancers run 2: 0.9961), lowest 10-block 0.965, 524 MW, 22 distributor outputs hungry (run 2: 0). The targeted starvation is gone (bob-circuit-board never missing, pack3@28 / pack3@42 lanes no longer empty, cp-advanced-circuit-board, advanced-circuit and processing-unit at 1.0027 of need), but the limit moved to the advanced processing unit block (electronic-circuit short 7.8%) and to electronic-components / basic-electronic-components at the last machine of the cp-advanced-circuit-board columns. Not adopted: the committed factory in `v2/assembly` is the old one (0.9961), the generator option stays for later experiments.
