# Factorio AI Automation: Bob's robot brain 4

A modded Factorio 2.1 factory used as a small, fully measurable model of a manufacturing supply chain. The target is `bob-robot-brain-4` at 1/s. Step 1, one module at 0.2/s built from the project owner's blueprints, is reached (0.22/s measured). Step 2 is a second, separate test world designed from scratch for 1.0/s; it is an offline design so far ([v2/](v2/README.md)).

This page covers both worlds: the status, method and results of the first world follow below, and the [v2 test world](#v2-test-world) has its own section (the same text is in [v2/README.md](v2/README.md), which is what GitHub shows when you open the `v2` folder).

## Status

| Stage | State |
|---|---|
| Recipe and demand analysis for one 0.2/s module | Done, calculated ([analysis](analysis/upstream-analysis.md)) |
| Smelting (12) and chemical (28) blueprints | Built and measured, each on its own ([milestones](milestones/TIMELINE.md)) |
| Connections from the resource arrays to the smelting and chemical blocks | Built (all 34 ore and 5 fluid inputs, see below) |
| Connections between the smelting and chemical blocks themselves | Built and re-laid as tidy lanes and streets (belts, splitters, pipes and pumps replace the temporary sources; surplus co-products keep a drain, see [plan and layout](analysis/connection-plan.md)) |
| Real resource extraction (mining, pumping) | Built and measured: 11 ore arrays (792 drills), water (192 pumps) and crude oil (64 pumpjacks) feed all 34 ore and 5 fluid inputs ([milestone 41](milestones/41-resource-gathering/kpi.md), [method](blueprints/resource-gathering/README.md)) |
| Component blueprints and final assembly | Built, routed and fixed: the 26 component blueprints are placed and linked; 57 defects in the component book (a missing belt, wrong drops, 52 outputs on one lane only, side-loads) were found by the validator and the ratio audit and fixed ([changes](blueprints/components/CHANGELOG-fixed-book.md), [routing](analysis/component-routing-plan.md)) |
| One module at 0.2/s, end to end | Reached: robot brain 4 at 0.22/s (110%) over two game hours after milestone 93, on a real 810 MW coal plant (523 MW average, no brownouts) ([report](analysis/blueprint-modifications-2026-12-11.md), [milestones](milestones/TIMELINE.md)) |
| 1.0/s by copying the module | Assessed, not built: 27% of the blocks and 24% of the machines would exist ([assessment](analysis/factory-completion-assessment.md)) |
| New test world v2, designed from scratch for 1.0/s | Offline design in progress: chain, line sheet, validator, measurements, floorplan and build slices 1a to 4 (480 of 1,240 machines) done and validated; slice 3 (wafers) passed its game test at 615 /s, the other slices are not imported yet ([section below](#v2-test-world)) |

Raw inputs (ores, water, crude oil) come from real mining and pumping arrays on infinite patches, the intermediate products travel between the blocks, and the component blueprints feed robot brain 4. Surplus co-products still end in void sinks and drains. Since milestone 89 the rates are measured on the connected chain, not only per block.

Totals for the 40 upstream blocks (milestone 41): 678 production machines, 1,215 inserters, 3,058 belt entities, 2,638 pipe and pump entities, 22,644 tiles² (sum of each block's bounding box) and 597 MW rated maximum power. Whole factory at 0.2/s (census of 2026-12-11): 79 blocks, 964 production machines, 1,048 extraction machines and 63,857 entities.

<!-- v2-readme:start (generated from v2/README.md by v2/tools/sync_readme.py, do not edit between the markers) -->
## v2 test world

*A new test world designed from scratch for 1.0 robot brain 4/s*

The first world (milestones 1 to 93) copies the project owner's blueprints and reaches 0.22/s for one module. v2 asks a different question: what is the best layout for 1.0/s when the factory is designed from the recipe table, with plates, wafer inputs and fluids supplied at a boundary wall, and judged on footprint, belt and pipe length, power and idle machines? It runs in its own world, `factorio-testworld-v2`, which never touches the first one. Everything is designed and validated offline first, then tested in the game slice by slice with test harnesses (infinite sources and sinks).

Step table and decisions: [plan/new-testworld-foundation.md](v2/plan/new-testworld-foundation.md). Current layout and numbers: [plan/floorplan-reconciled-v3.md](v2/plan/floorplan-reconciled-v3.md).

### Where it stands

| Step | State |
|---|---|
| Chain at 1.0/s from the registry | 1,237 machines (913 electronics machine 3, 156 assembling machine 6, 110 mixing furnaces, 58 chemical plants), 6,568 machine tiles, 464 MW machine power, 19 boundary items. [data/](v2/data/) |
| Line sheet and port budget | Done: machines per recipe, belts and inserters per port. [data/linesheet-v2.md](v2/data/linesheet-v2.md), [data/budget-v2.md](v2/data/budget-v2.md) |
| Connectivity validator | Done: [agent/tesi/connect.py](agent/tesi/connect.py), [docs](agent/docs/connect-validator.md) |
| In-game measurements (inserters, loaders, power plant, pipes) | Done on the PC, factual results in [measured/](v2/measured/) |
| Floorplan and boundary wall | Done offline: 18 blocks in 3 columns, wall in an inner gap, 270 x 233 = 62,910 tiles with every block at its real generated size. Wall: 35 item belts and 12 fluid lines. [floorplan/](v2/floorplan/), [gen/wall_v3.txt](v2/gen/wall_v3.txt) |
| Build slices, generated and validated (0 errors) | All 8: 1a tinned copper cable, 1b plain and gilded cable, 2 solder, 3 silicon powder and wafers (**tested in the game: 615 wafers /s, [results](v2/measured/slice3/results.md)**), 4 resin, synthetic wood, plastic, glass, silicon nitride, carbon, 5 components (310 machines), 6 boards (353), 7 circuits and processing units (89), 8 robot brain and module case (8). 1,244 machines at 1.0 /s (exact need 1,237; the rest are whole cells and pairs); since 2026-12-13 sized for 1.05 /s (about 5% spare): 1,306 machines. [gen/](v2/gen/) |
| Hand-overs between slices | Designed offline: 32 splitter distributors (max-flow checked) and 13 kinds of lane packers for the 46 two-item belts. [handover/handover-plan.md](v2/handover/handover-plan.md) |
| Game tests of every slice | **Passed 2026-12-12**: all 33 recipes of slices 1a to 8 at or above need in ten 60 s windows, robot brain 4 at 1.00 /s, 16,352 entities imported without a difference, about 486 MW. All 26 lane packer lanes pass (packer 5 first failed because one test sink, a loader into a void chest, takes only about 58 /s; with two sinks it gives 30.7 /s per lane). Pipe lines: 320 tiles per axis, then a `bob-pump-4`. [measured/slices/results.md](v2/measured/slices/results.md) |
| Final assembly | **Done offline 2026-12-12**: all 26 blocks, 32 distributors, 46 lane packers, boundary sources, 810 MW plant and poles in one blueprint, 563 nets routed (534 belts, 29 pipes), 0 collisions, 0 connection errors, one power network. Factory 311 x 442 = 137,462 tiles, 28,719 entities, 1,244 machines, about 534 MW. Whole-chain runs: 0.696 /s (resin distributor), then 0.923 /s after rebuilding the distributors to pass a splitter simulation (lane packer 7 too slow); packers re-rated at 7.5 /s per fast inserter: 0.947 /s. Rebuilt 2026-12-13 with about 5% spare machines (every recipe sized for 1.05 /s): factory 339 x 445 = 150,855 tiles, 29,842 entities, 1,306 machines, 967 splitters, 0 errors; fourth run pending. [assembly/](v2/assembly/), KPI [assembly/final_kpi.md](v2/assembly/final_kpi.md) |
| Setup in the v2 world, whole-chain run | **First run 2026-12-13**: built exactly (all entities, one power network), smoke test passed, 2 game hours at 1,379 UPS: **0.696 robot brains /s**, limited by the resin distributor. Distributors rebuilt to pass a splitter simulation: **0.923 /s** in the second run, limited by lane packer 7 (fast inserters reach about 8.5 /s belt to belt in the factory); packers re-rated at 7.5 /s: **0.947 /s** in the third run (most recipes at 94 to 95% of need, no single bottleneck left). Results [measured/final3/run.md](v2/measured/final3/run.md). Now rebuilt with about 5% spare machines (every recipe sized for 1.05 /s: 1,306 machines, 339 x 445 tiles, 0 errors); fourth run pending. Stage 2 sizing (extraction from infinite patches): [extraction/size.md](v2/extraction/size.md). [plan/final-assembly-setup.md](v2/plan/final-assembly-setup.md) |
| Stage 2: supply from ore, water and oil | **Done offline 2026-12-13**: the factory unchanged, its wall sources replaced by 10 infinite ore fields (78 `bob-mining-drill-4`, 8 super speed modules each), 5 `bob-pumpjack-3`, 28 offshore pumps, 1,993 max tier processing machines from a linear program and 3 coal-fired steam plants; ore fields on the north edge, processing bands, factory south, plants west. 553 x 900 = 497,700 tiles, 64,948 entities, about 1,840 MW, 0 errors in every check. Not built in the game yet. [stage2/README.md](v2/stage2/README.md), KPI [stage2/final_s2_kpi.md](v2/stage2/final_s2_kpi.md) |
| Optimisation, export | Not started |

### Folders

| Folder | What is in it |
|---|---|
| `data/` | Registry, line sheet and port budget for the chain (JSON and readable tables) |
| `tools/` | `build_merged.py` (item export to the prototype table the generators read), `linesheet.py`, `budget.py`, `add_wires.py` (adds the copper pole wires to a finished blueprint; a script import does not connect poles) |
| `plan/` | Step table, floorplan write-ups (v3 is current, `floorplan-blocks-v2.md` is the first estimate, `floorplan-and-wall-v2.md` is the strip floorplan from the measuring session), token plan |
| `floorplan/` | Block floorplan search (`floorplan.py`), strip construction (`strips.py`), block areas (`areas.py`), pictures and tables |
| `gen/` | Blueprint generators and their outputs: build slices (`gen_*_slice*.py` for 1 to 4, `gen_slices.py` + `celllib.py` for 5 to 8), test harnesses (`harness.py` + `harnesslib.py`, `*_harness.txt`), boundary wall (`gen_wall.py`), power plant feed (`gen_plant.py`), each with a `.txt` importable string, `.json`, validation report and KPI file; `test_expect.py` writes the expected game test numbers |
| `assembly/` | Final assembly: placement, belt and pipe router, power, checks, KPI table and picture; the whole factory as `final.json` and `final.txt` |
| `extraction/` | Stage 2 sizing and the recipe plan by linear program (`lp.py` -> `lp.md`) |
| `stage2/` | Stage 2 blocks, assembly with the factory, checks, KPI table and picture (`final_s2.*`) |
| `handover/` | Item flows between slices (`flows.py`), splitter distributors checked by a splitter simulation (`splitsim.py`) and lane packers (`gen_handover.py`, modules in `modules/`), lane packer test harness (`pack_harness.py`) |
| `measured/` | Measurements taken in the game (inserter and loader rates, power plant, pipe tests), the scripts that took them, and the strip floorplan of the measuring session |
| `token-tools/` | Small tools and rules to keep the cost of long sessions down |

### Rebuilding

From the repo root, with Python 3 and the repo's `data/all-items.json`:

```
python v2/tools/build_merged.py data/all-items.json v2/merged.json      # not committed
cd v2/tools
python linesheet.py ../data/registry-v2.json ../merged.json --out ../data/linesheet-v2
python budget.py ../data/linesheet-v2.json ../data/registry-v2.json ../merged.json --out ../data/budget-v2
cd ../gen
python gen_wafer_slice.py --all-items ../../data/all-items.json --merged ../merged.json --tesi-path ../../agent --out wafer_slice
python gen_slices.py --all-items ../../data/all-items.json --merged ../merged.json --tesi-path ../../agent             # slices 5 to 8 + harnesses (--selftest: 9 seeded defects)
cd ../handover
python gen_handover.py --all-items ../../data/all-items.json --merged ../merged.json --tesi-path ../../agent
```

The other generators take the same arguments (their usage line is at the top of each file). The floorplan rebuild commands are in [plan/floorplan-reconciled-v3.md](v2/plan/floorplan-reconciled-v3.md). All generated files in `data/`, `floorplan/` and `gen/` were rebuilt from this layout and came out identical (the `params` field of the data files records the command line; `flows.py` now sorts its items so repeated runs agree).

Notes: `floorplan/floorplan-v2-explained.html` is a frozen picture of the first estimate; `render_explained.py --tag v3` produces the current one and writes the PNG through Playwright. `measured/scripts/` write their scratch files next to themselves and read the RCON password from the repo root, which is not committed.
<!-- v2-readme:end -->

## How the process works

The blueprint designs and machine ratios are the project owner's. An AI agent (Claude) reads them, calculates, builds and measures them, and records the results.

1. **Data.** The game's own recipes and entity sizes are exported to `data/all-items.json`, so no name or ratio is guessed.
2. **Read.** Blueprint strings are decoded into JSON: machines, recipes, belts, pipes, inserter pickup and drop vectors.
3. **Calculate.** Output and input rates per blueprint, then the demand of the whole chain.
4. **Validate offline.** Python scripts check unknown entities, overlaps, inserter endpoints and loader orientation, and (connectivity validator) belt, pipe and inserter connections, power coverage and inserter capacity against the recipe need ([details](agent/docs/connect-validator.md)).
5. **Build.** A small bridge mod places the blueprint in one headless test world, controlled over a local connection (RCON).
6. **Measure and accept.** After 120 s of game time to warm up, finished crafts are counted over a 60 s window. The block is accepted only if it is fully powered, has no validator errors and reaches its target (0.5% tolerance).
7. **Record.** The world is saved under the blueprint's name, and the blueprint plus its KPIs are committed to `milestones/`.

## The calculations

**Capacity of one block**

```
rate = machines × crafting speed ÷ recipe time × output per craft × (1 + productivity)
```

Iron plates: 28 furnaces × 4 ÷ 3.2 s × 1 = **35.0/s**. Measured: 34.99/s.

**Demand through the chain.** An item's total demand is what the components take directly plus what other upstream steps consume. This is a bill-of-materials explosion, as in material requirements planning (MRP). Tin plates are needed at 67.6/s directly, but solder plate production also uses tin, so the real figure is 85.6/s.

**Blocks needed and utilisation**

```
copies needed = total demand ÷ capacity of one block     (build: rounded up)
```

For copper plates from ore, one module needs 0.73 of a block, so one block runs at 73%. Five modules need 3.66, so four blocks. Rounding up once for the whole factory can need fewer blocks than rounding up in each module.

**Transport capacity.** A line's output is the smaller of what its machines make and what its belts carry. One Ultimate belt carries 75 items/s:

| Block | Machine capacity | Measured | What it shows |
|---|---|---|---|
| Copper plates from ore | 172.5/s | 172.7/s | Output is split over several belts |
| Solder plates | 75.4/s | 70.8/s | One output belt; the last furnaces wait |
| Salt | 96.0/s | 74.8/s | One output belt caps the block |

For these last two, the acceptance target was set to what the design delivers, not to machine capacity. Solder plates still cover the 49.4/s one module needs, and salt is needed at about 0.44 of a block.

## Lessons so far

- **Capacity on paper is not throughput.** By machine count, salt should make 96/s; the measurement showed 74.8/s. The constraint was transport, not production.
- **Measure, do not only calculate.** Most blocks matched the calculation within 1%, which is what makes the exceptions informative.
- **Demand is more than the final recipe.** Intermediate steps consume each other's output, and some by-products feed other processes (cobalt oxide from copper smelting goes into sodium cobaltate), so the chain is a network rather than a tree.
- **Utilisation differs widely.** For one module it ranges from about 2% (hydrogen peroxide) to 100% (copper from oxide), so copying a whole module five times is simple but not the cheapest plan.
- **Power and space are real constraints.** Electrolysis blocks use far more power per machine than smelting; water electrolysis alone is rated near 100 MW.
- **Verified names and data matter.** In-game names differ from internal IDs (Solder plate is `bob-solder-alloy`), and one wrong assumption can send a calculation to the wrong recipe.
- **Make progress reproducible.** A named save and a committed KPI record per block give a timeline that can be checked later.
- **Inserters, not machines, set the limit.** In the component area the machines were sized for 0.2/s, but a tinned cable machine needs 24 cable/s and one fast inserter moves about 12/s from a belt. The inserter rates are now measured per type ([v2/measured](v2/measured/measurements-v2.json)) and the validator checks every machine port against them.
- **Lanes matter.** An output dropped on one lane only caps a belt at half its rate, and two items on one lane of a shared belt can deadlock it. Both were found in the component area.
- **One wrong setting can starve a chain.** An oxygen drain set to level 50 (read by the game as 5000%) let the tanks fill over hours and stopped nitrogen, ammonia and finally the silicon chain. Only a long measurement found it.

## Real-world applications

| In this project | Supply chain and operations | Operations research | Business intelligence |
|---|---|---|---|
| Recipe chain and total demand | MRP, bill of materials, sourcing | Input-output models, network flows | Demand drill-down per material |
| Copies needed per block | Capacity planning, number of lines or shifts | Integer programming (whole machines) | Utilisation per resource |
| Belt-limited blocks | Dock, conveyor or fleet constraints | Bottleneck analysis, theory of constraints | Planned versus actual alerts |
| Ore versus oxide copper routes | Make-or-buy, alternative suppliers | Linear programming over the product mix | Scenario comparison |
| Footprint, belt length, power | Facility layout, intralogistics, energy cost | Facility layout and multi-objective optimisation | Cost per unit of output |
| Gate before a milestone | Production ramp-up and acceptance testing | Simulation-based validation | One trusted source of KPIs |

**Limits of the analogy.** The game is deterministic: no breakdowns, quality losses, demand uncertainty, lead times, inventory cost or prices, and test inputs are unlimited. Results show the structure of a problem, not figures that transfer to a real plant. The formal optimisation (linear or integer programming, layout search) and a BI dashboard are possible next steps and have not been built.

## Architecture

```
Claude (cloud)              Author's PC
  reads data, calculates      Remote Control session
  writes reports      <-->    MCP server (about 10 tools, no movement, mining or crafting)
                              RCON on localhost
                              Factorio 2.1.25 headless server + tesi-bridge mod
                              world: factorio-testworld (Editor Extensions test world)
```

The second world, `factorio-testworld-v2`, is served the same way by the `v2-*.cmd` tools. Both worlds share one game folder, so only one server can run at a time.

Only two things cross between the halves: blueprint data going to the game and measured numbers coming back. The bridge mod turns a few fixed commands (clear an area, place sources, import a blueprint, read back what was built, measure output, report machine status, place and check power, save) into short JSON replies, so the agent never has to type long game console commands.

Power comes only from infinity substations wired into one network with a single infinity accumulator, so an unpowered machine is visible in the status check and blocks acceptance.

## By-products and sinks

Every by-product has a use or a sink, because a blocked output stops the machines behind it.

- Light oil is a fluid and goes to the flare stacks already in the carbon dioxide oil processing blueprint.
- Ammonium chloride and sodium cobaltate are items. Their output belt ends in a loader that matches the belt tier (`mdrn-ultimate-loader`, 75 items/s) feeding a Void Chest (`void-chest`).
- A loader cannot move fluids, so a fluid needs its own sink; `void-pipe` only works when placed by hand, which is why it is not used.

## Repository

| Folder | What is in it |
|---|---|
| `blueprints/components/` | Component blueprint book |
| `blueprints/intermediates/` | Smelting and chemicals blueprint books (original and fixed) |
| `blueprints/power/` | The 810 MW steam turbine plant (original and fixed copy with coal belts) |
| `blueprints/resource-gathering/` | Ore drilling blueprint: a realistic resource supply, to be used instead of infinity chests |
| `data/` | `all-items.json` (recipe and item export), its index, the factory planner export |
| `analysis/` | Calculation reports, component routing plan, completion assessment at 0.2/s and 1.0/s |
| `milestones/` | One folder per accepted block (blueprint, KPIs) and `TIMELINE.md` |
| `agent/` | `tesi-bridge` mod, MCP server, offline validators (`tesi/validate.py` and the [connectivity validator](agent/docs/connect-validator.md)), tools, tests, [workflow notes](agent/docs/workflow.md) |
| `v2/` | The new test world for 1.0/s: data, generators, floorplan, measurements and plans ([index](v2/README.md)) |

## Running it

On a machine that has the local `factorio-test/` game copy, from `agent/tools/`:

- `start-server.cmd`, then `play.cmd`
- `save-now.cmd` saves without stopping
- `stop-server.cmd` saves and quits
- `v2-start-server.cmd`, `v2-play.cmd`, `v2-save-now.cmd`, `v2-save-as.cmd` and `v2-stop-server.cmd` do the same for `factorio-testworld-v2` (stop the other server first)

> **Steam:** keeping Steam open is preferred, but not required. `play.cmd` joins under one fixed player name taken from `config/player-name.txt` (written into the client's `player-data.json`) and stops the game from relaunching through the Steam install. So joining with Steam closed gives you the same character, inventory and editor mode, and the world is not affected, because it lives in the server's save. If `config/player-name.txt` is missing, `play.cmd` warns and the client joins under whatever name Steam gives it; without Steam running that creates a new, empty character, so in that case keep Steam open.

Record a finished block with `python agent/tools/testworld.py complete-milestone` (see the workflow notes).
