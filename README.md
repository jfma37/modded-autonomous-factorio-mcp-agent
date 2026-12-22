# Factorio Supply Chain Optimisation: Bob's Robot Brain 4 at 1.0 /s

A modded Factorio 2.1 factory is used as a fully observable model of a multi-tier manufacturing supply chain. The aim is to design, validate, deploy and measure a production network that delivers **1.0 `bob-robot-brain-4` per second**. The design is judged on four KPIs: footprint (tiles²), belt and pipe length, power per unit of output (MW per unit/s), and machine idle time.

**Measured on the currently exported blueprints** (`v2/assembly` and `v2/stage2`, balancer layout). These are the figures that belong to the files you can import.

| Headline KPI | Value | Source |
|---|---|---|
| Boundary-fed factory | **1.0007 /s** mean, lowest 10-window block 0.9917, 525 MW, idle 5.7%. Every gate passed, lowest recipe at 99.8% of need | [regroup/run2](v2/measured/regroup/run2/run.md) |
| Whole network from ore, water and crude oil (**crude oil topped up by script**) | **1.0003 /s** mean over 2 game hours from a cold start, lowest 10-window block 0.972. The mean and power gates passed; the block check (0.98) and the recipe check failed | [stage2/ramp-fix](v2/measured/stage2/ramp-fix/run.md) |
| Factory, repeated from five different starts | <!-- repeats:factory -->0.9999 /s mean of 5 different runs, sample SD 0.0009, 95% confidence interval 0.9988 to 1.0010; lowest 10-window block of any run 0.988<!-- /repeats --> | [measured/repeats](v2/measured/repeats/README.md) |
| Whole network, repeated from three different starts | <!-- repeats:whole_network -->1.0009 /s mean of 3 different runs, sample SD 0.0006, 95% confidence interval 0.9995 to 1.0024; lowest 10-window block of any run 0.967<!-- /repeats --> | [measured/repeats](v2/measured/repeats/README.md) |
| Whole network, power | 1,745 MW mean, 1,785 MW peak (about 1,745 MW per robot brain /s) | [stage2/ramp-fix](v2/measured/stage2/ramp-fix/run.md) |
| Build size (offline KPI) | <!-- size:build -->Factory 339 x 396 = 134,244 tiles, 1,306 machines. Whole network 572 x 809 = 462,748 tiles, 134,620 entities, 3,315 production machines<!-- /size --> | [factory KPI](v2/assembly/final_kpi.md), [stage 2 KPI](v2/stage2/final_s2_kpi.md) |

**Historical peaks, measured on older builds.** These are not the exported files.

| Build | Value | Source |
|---|---|---|
| Boundary-fed factory, first layout (run 5) | **1.000 /s**, 525 MW, idle 5.8%, all gates passed | [final5](v2/measured/final5/run.md) |
| Whole network, first layout (stage 2 run 7, **crude oil topped up by script**) | **1.0047 /s** mean, 1,736 MW. Gate failed on the lowest 10-window block (0.948, start-buffer drain) and the recipe check; accepted by the owner | [stage2/run7](v2/measured/stage2/run7/run.md) |
| First world (owner's blueprints, one module) | 0.22 /s against a 0.2 /s target, 523 MW average | [milestones/TIMELINE.md](milestones/TIMELINE.md) |

**Status and limits.**
- The exported builds deliver about 1.0 /s. The factory (1.0007 /s) passes every gate. The whole network (1.0003 /s) passes the mean and power gates but still dips to 0.967 to 0.972 /s for ten minutes about half an hour after the cold start, in every run, and two to four recipes stay up to 1.8% under their planned rate (section 5, step 16).
- The two exported builds were run again from different start states: the mean moves by about 0.1% (section 5, step 16). Every older configuration has one game run.
- Crude oil in every stage 2 run was **topped up by script** (the five infinite spots are reset to 100% yield every 10 game seconds). That is a deliberate shortcut, see [section 4.7](#47-assumptions-and-deliberate-shortcuts).
- The factory is sized for 1.05 /s but delivers about 1.0 /s. A test with 31 more machines delivered less (0.9471 /s), which points to distribution and hand-over rather than machine count (section 5, step 15).

---

<!-- gallery:start -->
## Project steps in pictures

Swipe the strip sideways (the table scrolls on narrow screens) and click a picture to open it with a short explanation of the project step at that time. A real slider with a pop-up viewer is in [v2/gallery/index.html](v2/gallery/index.html) (open it locally or through GitHub Pages). All 32 original pictures are in [v2/gallery/originals](v2/gallery/originals).

<table><tr><td align="center" valign="top"><a href="v2/gallery/steps/M01.md"><img src="v2/gallery/thumbs/M01.png" width="160" alt="M01"></a><br><sub><b>M01</b> 2026-12-09<br>Tidy lanes in the first test world</sub></td><td align="center" valign="top"><a href="v2/gallery/steps/M02.md"><img src="v2/gallery/thumbs/M02.png" width="160" alt="M02"></a><br><sub><b>M02</b> 2026-12-12<br>Floorplan v2</sub></td><td align="center" valign="top"><a href="v2/gallery/steps/M03.md"><img src="v2/gallery/thumbs/M03.png" width="160" alt="M03"></a><br><sub><b>M03</b> 2026-12-12<br>Floorplan v3</sub></td><td align="center" valign="top"><a href="v2/gallery/steps/M04.md"><img src="v2/gallery/thumbs/M04.png" width="160" alt="M04"></a><br><sub><b>M04</b> 2026-12-12<br>First full factory</sub></td><td align="center" valign="top"><a href="v2/gallery/steps/M05.md"><img src="v2/gallery/thumbs/M05.png" width="160" alt="M05"></a><br><sub><b>M05</b> 2026-12-13<br>Boundary-fed factory</sub></td><td align="center" valign="top"><a href="v2/gallery/steps/M06.md"><img src="v2/gallery/thumbs/M06.png" width="160" alt="M06"></a><br><sub><b>M06</b> 2026-12-13<br>Run 5: 1.000/s</sub></td><td align="center" valign="top"><a href="v2/gallery/steps/M07.md"><img src="v2/gallery/thumbs/M07.png" width="160" alt="M07"></a><br><sub><b>M07</b> 2026-12-13<br>Stage 2 on the run 5 factory</sub></td><td align="center" valign="top"><a href="v2/gallery/steps/M08.md"><img src="v2/gallery/thumbs/M08.png" width="160" alt="M08"></a><br><sub><b>M08</b> 2026-12-17<br>Factory with balancers</sub></td><td align="center" valign="top"><a href="v2/gallery/steps/M09.md"><img src="v2/gallery/thumbs/M09.png" width="160" alt="M09"></a><br><sub><b>M09</b> 2026-12-17<br>Stage 2 with balancers</sub></td><td align="center" valign="top"><a href="v2/gallery/steps/M10.md"><img src="v2/gallery/thumbs/M10.png" width="160" alt="M10"></a><br><sub><b>M10</b> 2026-12-17<br>Stage 2 after solder lane fix</sub></td><td align="center" valign="top"><a href="v2/gallery/steps/M11.md"><img src="v2/gallery/thumbs/M11.png" width="160" alt="M11"></a><br><sub><b>M11</b> 2026-12-18<br>Main factory picture</sub></td><td align="center" valign="top"><a href="v2/gallery/steps/M12.md"><img src="v2/gallery/thumbs/M12.png" width="160" alt="M12"></a><br><sub><b>M12</b> 2026-12-18<br>Main stage 2</sub></td><td align="center" valign="top"><a href="v2/gallery/steps/M13.md"><img src="v2/gallery/thumbs/M13.png" width="160" alt="M13"></a><br><sub><b>M13</b> 2026-12-22<br>Factory with regrouped distributors</sub></td><td align="center" valign="top"><a href="v2/gallery/steps/M14.md"><img src="v2/gallery/thumbs/M14.png" width="160" alt="M14"></a><br><sub><b>M14</b> 2026-12-22<br>Whole network with a faster start</sub></td></tr></table>

<!-- gallery:end -->

---

## 1. Project overview

### 1.1 Summary

The project treats a factory game as a manufacturing and logistics laboratory:

- **Recipes** are bill-of-materials (BOM) entries.
- **Machines** are work centres with fixed cycle times.
- **Belts and pipes** are transport links with hard capacities.
- **Inserters** are material handling with a measured service rate.
- **Power** is a shared utility with a hard ceiling.

Unlike a real plant, the system is deterministic and fully instrumented. Every throughput, utilisation and energy figure can be read directly, so design decisions are tested against measured outcomes rather than estimates.

The work ran in two phases:

1. **Baseline: first test world (`factorio-testworld`).** The project owner's existing blueprints for one 0.2 /s module were built, connected to real mining and pumping, and measured block by block. The module reached 0.22 /s. This phase produced the reference data that the second phase relies on: the item export, measured machine and handling rates, and a catalogue of design defects.
2. **Greenfield design: second test world (`factorio-testworld-v2`).**
   - A factory for 1.0 /s was designed from the recipe table.
   - It was generated as blueprints by code and validated offline with zero errors.
   - It was then deployed into a separate world and measured.
   - A second stage replaces the boundary supply with real extraction and primary processing.

The governing rules:

- Machines are restricted to the max-tier entities the owner verified.
- Prototype names and ratios are never guessed: everything is checked against the game's own data export.
- Every design passes an automated validation gate before it is exported or built.

### 1.2 Real-world applications

| In this project | Supply chain and operations | Operations research | Business intelligence and DevOps |
|---|---|---|---|
| Recipe chain and total demand | Material requirements planning (MRP), BOM explosion, sourcing | Input-output (Leontief) models, network flow | Demand drill-down per material, data lineage |
| Machines per recipe, 5% capacity buffer | Capacity planning, line balancing, takt rate | Integer programming (whole machines) | Utilisation dashboards, planned versus actual |
| Belt, lane and inserter limits | Conveyor, dock and fleet capacity, material handling | Bottleneck analysis, theory of constraints | Constraint alerts, exception reporting |
| Splitter distributors, lane packers | Cross-docking, sortation, kitting | Max-flow and discrete flow simulation | Flow monitoring |
| Stage 2 recipe plan (linear program) | Make-or-buy, product mix, by-product valorisation | Linear programming (HiGHS solver) | Scenario comparison, cost per unit |
| Floorplan and routing | Facility layout, intralogistics design | Facility layout problem, routing with negotiated congestion | Space and energy KPIs |
| Offline validation, then game test | Production ramp-up, factory and site acceptance tests (FAT/SAT) | Simulation-based validation | CI quality gates, regression tests |
| Measured runs in 60 s windows | Overall equipment effectiveness (OEE) style monitoring | Statistical process control | Time-series KPIs, single source of truth |

**Limits of the analogy.** The game has none of the following:

- breakdowns or quality losses;
- demand uncertainty or lead-time variability;
- inventory holding cost or prices.

Test inputs can also be unlimited. The results show the structure of a problem and the relative value of design choices, not figures that transfer directly to a real plant.

### 1.3 Repository structure

| Folder | Purpose | Key files |
|---|---|---|
| `agent/` | Execution layer: game bridge, MCP server, validators, tests | See the list below this table |
| `blueprints/` | Owner's source blueprints, original and corrected | Components book, smelting and chemicals books, 810 MW steam plant, resource-gathering arrays, each with a CHANGELOG of fixes |
| `data/` | Master data | `all-items.json` (complete export of recipes, items and entity prototypes from the modded game), its index, the Factory Planner export |
| `analysis/` | First-world engineering reports | Upstream demand analysis, connection plan, component routing plan, completion assessment, blueprint modification report |
| `milestones/` | First-world release records, one folder per accepted block | Blueprint string, JSON and KPI file per block; `TIMELINE.md` |
| `v2/` | Second world: the greenfield design | Index in [v2/README.md](v2/README.md) |
| `v2/data/` | Planning data | `registry-v2.json` (chain), `linesheet-v2.*` (machines per recipe), `budget-v2.*` (belts and inserters per port) |
| `v2/tools/` | Planning tools | `build_merged.py` (prototype table), `linesheet.py`, `budget.py`, `add_wires.py`, `calc_tables.py` (writes section 3 of this page) |
| `v2/plan/` | Design documents | Step table, floorplans, game test plans, setup procedures, `calculations.md` |
| `v2/floorplan/` | Block layout search | `floorplan.py`, `strips.py`, `areas.py`, pictures |
| `v2/gen/` | Blueprint generators (blueprints as code) | Build slices 1 to 8, test harnesses, boundary wall, power plant. Each output comes as a `.txt` importable string, `.json`, validation report and KPI file. |
| `v2/handover/` | Material flow between slices | `flows.py`, `distlib.py` and `gen_handover.py` (splitter distributors, lane packers), `splitsim.py` + `splitsim.c` (belt and splitter simulator) |
| `v2/assembly/` | Factory integration | `place.py`, `router.cpp` (A* belt router with negotiated congestion), `assemble.py`, `kpi.py`, `final.txt`, `final_kpi.md` |
| `v2/extraction/` | Stage 2 sizing | `size.py`, `lp.py` (linear program for the recipe mix), `lp.md` |
| `v2/stage2/` | Stage 2 integration: extraction and primary processing | `gen_stage2.py`, `extract.py`, `assemble2.py`, `kpi2.py`, `final_s2.*`, [README](v2/stage2/README.md) |
| `v2/measured/` | Measured data from the game | `measurements-v2.json` (inserter, loader, power plant and pipe tests), slice and production run results, the scripts that took them |
| `v2/thread-outputs/` | Delivery timeline of the v2 work thread | Every delivered file as `NN_date_name`, [index](v2/thread-outputs/README.md) |
| `v2/token-tools/` | Cost control for AI sessions | `tok.py` (token-aware file reader), `TOKEN-RULES.md`, deny-rule example |

Key files in `agent/`:

| File | What it is |
|---|---|
| `mod/tesi-bridge/` | Factorio mod with a remote interface |
| `mcp_server/server.py` | MCP server, 14 tools over RCON |
| `tesi/validate.py` | Collisions, entity names, inserter endpoints |
| `tesi/connect.py` | Belt, pipe, inserter and power connectivity, with rate checks |
| `tesi/wires.py` | Pole wiring |
| `tools/testworld.py` | Server control and milestone recording |
| `tools/*.cmd` | Start, play, save and stop for both worlds |
| `tests/` | pytest suite |

---

## 2. Workflow, AI models and human-AI interaction

### 2.1 Operating model

The project runs as a human-in-the-loop engineering pipeline. The project owner is the decision authority. AI agents do the analysis, design, coding, validation and in-game execution.

| Role | Who | Responsibilities |
|---|---|---|
| Project owner, blueprint designer, debugger | Joseph | Goals, constraints (machine tiers, sources, layout rules), approval of every irreversible step: releases to `main`, opening the game, building in a world |
| Coordinator agent | Claude, project chat | Takes requests, opens one work thread per task, summarises results |
| Design agent | Claude, cloud work thread | Data analysis, line balancing, generators, routing, validation, KPI reports, commits to a work branch |
| Execution agent | Claude Code on the owner's PC, started through Remote Control | Runs the game server, imports blueprints, runs measurement scripts, writes results |

### 2.2 Workflow stages

The pipeline follows a design, validate, deploy, measure cycle with explicit quality gates, comparable to a CI/CD release process:

1. **Requirement.** The owner states a target or a rule, for example "max tier drills with 8 super speed modules; ore fields near the factory, never inside it".
2. **Master data check.** Every prototype name and ratio is looked up in `data/all-items.json`, the game's own export.
3. **Calculation.** Line-balancing math (section 3) gives machines per recipe, items per second per port, belts and inserters.
4. **Generation.** Python generators write the blueprint as JSON and as an importable `0e...` string. This is blueprints as code: deterministic, so the same input gives the same file.
5. **Offline validation gate.** A release is blocked unless all of these checks pass:
   - collisions (`validate.py`);
   - belt, pipe, inserter and power connectivity with rate checks (`connect.py`);
   - pole wiring;
   - the splitter simulation;
   - layout-specific checks.
6. **Change control.** Work is committed to a work branch. `main` is fast-forwarded only after the owner approves.
7. **Deployment to the test world.** The execution agent then:
   1. fetches the released commit;
   2. takes a backup save;
   3. clears the area;
   4. imports the blueprint;
   5. checks fidelity (built entities against the blueprint).
8. **Measurement and acceptance.** After a warm-up, output is counted in 60-game-second windows. The gates are:
   - throughput at target;
   - every recipe at or above need;
   - no unpowered machine;
   - power under the plant limit.
9. **Root cause and iteration.** A failed gate leads to a diagnosis run (status histograms, lane loads, per-machine states), a fix in the generator and a new release.

### 2.3 Models, effort and when they were used

| Phase | Model and setting | Why |
|---|---|---|
| Design, analysis, generators, routing, diagnosis (cloud threads) | Claude Opus 5.5. The owner set the reasoning effort (Extra high for the v2 design). | Layout and balance decisions, multi-file code, root-cause work |
| In-game execution (PC) | Claude Code sessions on the owner's PC, started through Remote Control | Local game server, RCON, measurement scripts, local files |
| Coordination | Claude in the project chat | Routing requests to threads, short summaries |

Model allocation policy by task type, from [v2/plan/build-plan-models-and-tokens.md](v2/plan/build-plan-models-and-tokens.md):

| Task type | Model tier |
|---|---|
| Running scripts, polling measurements, mechanical edits | Haiku 5.5 |
| Writing and fixing placement, routing and audit scripts, validation, KPI export | Sonnet 5.5 |
| Layout choices, bottleneck diagnosis, balance math, power sizing, thesis text | Opus 5.5 or Fable 5.2 |

Switches happen at phase boundaries, not every turn, because each switch re-reads the thread.

### 2.4 AI interactions and governance

- **Decision cards.** Choices that change the goal or cannot be undone go to the owner as multiple-choice cards with a recommended option. Examples: a release to `main`, a rerun, adding spare capacity.
- **Typed approvals.** Opening the game and building in a world need a message the owner typed.
- **Project memory.** Lasting facts and rules are kept in a project memory, one file per subject: the owner's rules, measured constants, PC sync state. A new thread starts from that memory instead of asking again.
- **Token governance.** `v2/token-tools/` keeps session cost down:
  - `tok.py` reads one heading of a document, summarises a blueprint in about 300 tokens instead of 30,000, and caps command output;
  - the rules forbid whole-file reads of multi-megabyte data;
  - each thread covers one phase.
- **Privacy and safety.**
  - Never committed: secrets (RCON password), saves, the local game copy, personal paths and names.
  - On the PC nothing is deleted: stale lock files are moved aside.
- **Reporting.** The result comes first, then the evidence: a KPI table, a picture, a link to the measured file.

---

## 3. Calculations

### 3.1 Formulas and constants

| Quantity | Formula or measured value |
|---|---|
| Crafts per second, one machine | `crafting speed / recipe time` |
| Machines needed (exact) | `crafts needed per s / crafts per machine per s` |
| Machines built | `ceil(exact)`, rounded up to whole cells or pairs where the layout repeats |
| Utilisation | `crafts needed / (built x crafts per machine)` |
| Item rate on a port | `crafts per s x amount per craft` |
| Total demand of an item (BOM explosion) | Direct need plus every upstream recipe's consumption of it (the chain is a network, not a tree) |
| Design rate | 1.0 /s x 1.05 = **1.05 /s** (5% capacity buffer, added after the third run showed most recipes at 94 to 95% of need) |
| Belts | `ceil(rate / 75)` for an Ultimate belt (37.5 /s per lane). Lane load is kept under 80%; at 89.6% the last inserter waits for gaps and loses 12%. |
| Inserters per port | `ceil(rate / (measured rate x 0.8))` |
| Inserter rates (measured) | Fast inserter: 12.4 /s pick, 12.5 /s drop. Express inserter: 30.4 /s pick, 26.1 /s drop. Belt to belt inside the factory: about 8.5 /s, rated at 7.5 /s. |
| Drill output | Mining speed 8 x (1 + 8 x 2.5) = 168 ore/s. The belt lane limits each drill to 37.5 /s, so 2 drills per belt give 75 /s. |
| Pumpjack output | 675 crude/s with 5 super speed modules on a 100% yield spot |
| Offshore pump | 1,200 water/s, no power needed |
| Pipe line | At most 320 tiles per axis per segment, then a `bob-pump-4` (4,800 /s). Measured: a 321-tile segment carries nothing. |
| Steam plant | 810 MW per plant (90 boilers, 90 turbines), 201.7 coal/s and 5,400 water/s at full load. It collapses at exactly 810 MW, so plan for 805 MW or less. |
| Machine power | `energy usage x utilisation + drain`. Drain is measured at about 1/30 of energy usage, e.g. 16 kW per assembling machine 6. |

### 3.2 Worked examples

**Robot brain 4 (final assembly).**

- One electronics machine 3 makes 4 / 20 s = 0.20 crafts/s.
- At 1.05 /s that needs 5.25 machines, so 6 are built, running at about 88% utilisation.

**Copper cable (largest flow in the factory).**

- Demand is 700.6 crafts/s, which is 1,401 cable/s.
- One electronics machine 3 makes 4 / 0.5 s = 8 crafts/s, or 16 cable/s.
- That needs 87.6 machines, so 88 are built.
- Each output port moves about 16 /s, more than one fast inserter handles (12.4 x 0.8 = 9.9 /s), so each port gets two inserters.
- 1,401 cable/s is the equivalent of 19 Ultimate belts. That is why the cable slices hand cable directly to the consuming machines (direct insertion) instead of belting it.

**Copper plate from ore (stage 2).**

- Demand is 862.8 plates/s.
- One mixing furnace 2 makes 4 / 3.2 s = 1.25 plates/s, so 690.2 furnaces are needed and 691 are built.
- They consume 862.8 ore/s. A drill drops at most about 29.5 /s onto a lane (measured), so an ore belt with two drills carries 58 /s: 15 belts, fed by 30 drills.

**Power.**

| Part | MW |
|---|---|
| Factory (measured in the fifth run at 1.000 /s) | 525 |
| Stage 2 processing | 1,172 |
| Stage 2 drills | 110 |
| Stage 2 inserters | 48 |
| Stage 2 pumps and pumpjacks | 13 |
| **Total (design estimate)** | **about 1,870** |

That needs 3 plants, each running at about 623 MW. The game measured 1,736 MW mean and 1,751 MW peak in run 7 (the estimate is conservative by about 7%).

### 3.3 Full line-balancing tables

These tables cover every recipe, every item and fluid flow, and every machine class of the full network (factory plus stage 2):

<!-- calc-tables:start (generated by v2/tools/calc_tables.py, do not edit between the markers) -->
Generated by `v2/tools/calc_tables.py` from the line sheet (factory, 34 recipes) and the linear program (stage 2, 38 recipes). Design rate 1.05 robot brains /s (5% capacity buffer over the 1.0 /s target). Utilisation = crafts needed / (built x crafts per machine). Factory counts are the line sheet; the assembled factory has a few more machines (1,306) because some cells repeat in whole pairs.

<details><summary><b>Machine count per class</b></summary>

| Part | Machine | Built |
|---|---|---|
| Factory | Assembler 6 | 165 |
| Factory | Chemical plant 4 | 60 |
| Factory | Electronics 3 | 962 |
| Factory | Mixing furnace 2 | 116 |
| Stage 2 | Air pump 4 | 1 |
| Stage 2 | Chemical plant 4 | 255 |
| Stage 2 | Distillery 5 | 10 |
| Stage 2 | Electrolyser 5 | 172 |
| Stage 2 | Mixing furnace 2 | 1,443 |
| Stage 2 | Refinery 4 | 43 |
| Stage 2 | Void pump | 69 |
| **Factory total** | | **1,303** |
| **Stage 2 total** | | **1,993** |

</details>

<details><summary><b>Recipe line balance: all 72 recipes</b></summary>

| Part | Recipe | Machine | Speed | Time (s) | Crafts/s per machine | Crafts/s needed | Machines (exact) | Built | Utilisation | Inputs /s | Outputs /s |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Factory | bob-robot-brain-4 | Electronics 3 | 4 | 20 | 0.20 | 1.05 | 5.25 | 6 | 87% | processing-unit 2.10, bob-solder 5.25, bob-advanced-processing-unit 2.10, bob-module-case 1.05 | bob-robot-brain-4 1.05 |
| Factory | processing-unit | Electronics 3 | 4 | 10 | 0.40 | 8.40 | 21.00 | 21 | 100% | advanced-circuit 33.6, cp-processing-board 33.6, sulfuric-acid 42.0, bob-titanium-plate 33.6 | processing-unit 8.40 |
| Factory | advanced-circuit | Electronics 3 | 4 | 6 | 0.67 | 33.6 | 50.40 | 51 | 99% | electronic-circuit 67.2, cp-advanced-circuit-board 67.2, copper-cable 134, bob-aluminium-plate 67.2 | advanced-circuit 33.6 |
| Factory | electronic-circuit | Electronics 3 | 4 | 0.5 | 8.00 | 109 | 13.65 | 14 | 98% | cp-electronic-circuit-board 109, iron-plate 109 | electronic-circuit 109 |
| Factory | cp-electronic-circuit-board | Electronics 3 | 4 | 1 | 4.00 | 109 | 27.30 | 28 | 98% | bob-basic-electronic-components 437, bob-solder 109, bob-basic-circuit-board 109 | cp-electronic-circuit-board 109 |
| Factory | bob-basic-electronic-components | Electronics 3 | 4 | 4 | 1.00 | 95.3 | 95.34 | 96 | 99% | bob-tinned-copper-cable 191, carbon 95.3 | bob-basic-electronic-components 953 |
| Factory | bob-tinned-copper-cable | Electronics 3 | 4 | 0.5 | 8.00 | 288 | 35.98 | 36 | 100% | copper-cable 864, bob-tin-plate 288 | bob-tinned-copper-cable 864 |
| Factory | copper-cable | Electronics 3 | 4 | 0.5 | 8.00 | 701 | 87.57 | 88 | 100% | copper-plate 701 | copper-cable 1,401 |
| Factory | carbon | Mixing furnace 2 | 4 | 2 | 2.00 | 47.7 | 23.84 | 24 | 99% | water 238, coal 47.7 | carbon 95.3 |
| Factory | bob-solder | Electronics 3 | 4 | 2 | 2.00 | 64.9 | 32.45 | 33 | 98% | bob-solder-alloy 260, bob-resin 64.9 | bob-solder 324 |
| Factory | bob-solder-alloy | Mixing furnace 2 | 4 | 7 | 0.57 | 23.6 | 41.29 | 42 | 98% | bob-tin-plate 212, copper-plate 23.6, bob-silver-plate 23.6 | bob-solder-alloy 260 |
| Factory | bob-resin-wood | Assembler 6 | 3.5 | 1 | 3.50 | 98.5 | 28.14 | 29 | 97% | wood 98.5 | bob-resin 98.5 |
| Factory | bob-synthetic-wood | Chemical plant 4 | 3.5 | 1 | 3.50 | 93.3 | 26.67 | 27 | 99% | heavy-oil 933 | wood 187 |
| Factory | bob-basic-circuit-board | Electronics 3 | 4 | 1 | 4.00 | 109 | 27.30 | 28 | 98% | bob-wooden-board 109, copper-cable 328 | bob-basic-circuit-board 109 |
| Factory | bob-wooden-board | Electronics 3 | 4 | 0.5 | 8.00 | 54.6 | 6.83 | 7 | 98% | wood 54.6 | bob-wooden-board 109 |
| Factory | cp-advanced-circuit-board | Electronics 3 | 4 | 5 | 0.80 | 67.2 | 84.00 | 84 | 100% | bob-circuit-board 67.2, bob-basic-electronic-components 269, bob-electronic-components 269, bob-solder 67.2 | cp-advanced-circuit-board 67.2 |
| Factory | bob-circuit-board | Electronics 3 | 4 | 5 | 0.80 | 67.2 | 84.00 | 84 | 100% | bob-phenolic-board 67.2, copper-plate 67.2, bob-ferric-chloride-solution 336, bob-tin-plate 67.2 | bob-circuit-board 67.2 |
| Factory | bob-phenolic-board | Electronics 3 | 4 | 0.5 | 8.00 | 33.6 | 4.20 | 5 | 84% | wood 33.6, bob-resin 33.6 | bob-phenolic-board 67.2 |
| Factory | bob-electronic-components | Electronics 3 | 4 | 3.5 | 1.14 | 130 | 113.93 | 114 | 100% | plastic-bar 130, bob-tinned-copper-cable 391, bob-silicon-wafer 260 | bob-electronic-components 651 |
| Factory | plastic-bar | Chemical plant 4 | 3.5 | 1 | 3.50 | 114 | 32.58 | 33 | 99% | petroleum-gas 2,281, bob-chlorine 1,140 | plastic-bar 228 |
| Factory | bob-silicon-wafer | Assembler 6 | 3.5 | 5 | 0.70 | 79.2 | 113.10 | 114 | 99% | bob-silicon-plate 79.2 | bob-silicon-wafer 633 |
| Factory | cp-processing-board | Electronics 3 | 4 | 5 | 0.80 | 33.6 | 42.00 | 42 | 100% | bob-superior-circuit-board 33.6, bob-basic-electronic-components 134, bob-electronic-components 269, bob-integrated-electronics 202, bob-solder 67.2 | cp-processing-board 33.6 |
| Factory | bob-superior-circuit-board | Electronics 3 | 4 | 5 | 0.80 | 33.6 | 42.00 | 42 | 100% | bob-fibreglass-board 33.6, copper-plate 33.6, bob-ferric-chloride-solution 168, bob-silver-plate 33.6 | bob-superior-circuit-board 33.6 |
| Factory | bob-fibreglass-board | Electronics 3 | 4 | 0.5 | 8.00 | 26.2 | 3.28 | 4 | 82% | plastic-bar 26.2, bob-glass 26.2 | bob-fibreglass-board 52.5 |
| Factory | bob-glass | Mixing furnace 2 | 4 | 3.2 | 1.25 | 26.2 | 21.00 | 21 | 100% | bob-quartz 26.2 | bob-glass 26.2 |
| Factory | bob-integrated-electronics | Electronics 3 | 4 | 5 | 0.80 | 70.6 | 88.20 | 89 | 99% | plastic-bar 70.6, sulfuric-acid 353, bob-tinned-copper-cable 282, bob-silicon-wafer 282 | bob-integrated-electronics 353 |
| Factory | bob-advanced-processing-unit | Electronics 3 | 4 | 15 | 0.27 | 2.10 | 7.88 | 8 | 98% | processing-unit 6.30, electronic-circuit 42.0, cp-advanced-processing-board 18.9, bob-nitric-acid 10.5, bob-gold-plate 21.0 | bob-advanced-processing-unit 2.10 |
| Factory | cp-advanced-processing-board | Electronics 3 | 4 | 5 | 0.80 | 18.9 | 23.63 | 24 | 98% | bob-multi-layer-circuit-board 18.9, bob-basic-electronic-components 113, bob-electronic-components 113, bob-integrated-electronics 151, bob-processing-electronics 75.6, bob-solder 75.6 | cp-advanced-processing-board 18.9 |
| Factory | bob-multi-layer-circuit-board | Electronics 3 | 4 | 5 | 0.80 | 18.9 | 23.63 | 24 | 98% | bob-fibreglass-board 18.9, copper-plate 37.8, bob-ferric-chloride-solution 189, bob-gold-plate 37.8 | bob-multi-layer-circuit-board 18.9 |
| Factory | bob-processing-electronics | Electronics 3 | 4 | 7 | 0.57 | 15.1 | 26.46 | 27 | 98% | sulfuric-acid 151, bob-silicon-wafer 90.7, bob-gilded-copper-cable 75.6, bob-silicon-nitride 15.1 | bob-processing-electronics 75.6 |
| Factory | bob-gilded-copper-cable | Electronics 3 | 4 | 0.5 | 8.00 | 25.2 | 3.15 | 4 | 79% | copper-cable 75.6, bob-gold-plate 25.2 | bob-gilded-copper-cable 75.6 |
| Factory | bob-silicon-nitride | Mixing furnace 2 | 4 | 7.5 | 0.53 | 15.1 | 28.35 | 29 | 98% | bob-silicon-powder 15.1, bob-nitrogen 189 | bob-silicon-nitride 15.1 |
| Factory | bob-silicon-powder | Assembler 6 | 3.5 | 5 | 0.70 | 15.1 | 21.60 | 22 | 98% | bob-silicon-plate 15.1 | bob-silicon-powder 15.1 |
| Factory | bob-module-case | Electronics 3 | 4 | 10 | 0.40 | 1.05 | 2.62 | 3 | 87% | plastic-bar 1.05, steel-plate 1.05 | bob-module-case 1.05 |
| Stage 2 | copper-plate | Mixing furnace 2 | 4 | 3.2 | 1.25 | 863 | 690.24 | 691 | 100% | copper-ore 863 | copper-plate 863 |
| Stage 2 | bob-tin-plate | Mixing furnace 2 | 4 | 3.2 | 1.25 | 567 | 453.90 | 454 | 100% | bob-tin-ore 567 | bob-tin-plate 567 |
| Stage 2 | iron-plate | Mixing furnace 2 | 4 | 3.2 | 1.25 | 134 | 107.50 | 108 | 100% | iron-ore 134 | iron-plate 134 |
| Stage 2 | bob-limestone | Chemical plant 4 | 3.5 | 2 | 1.75 | 128 | 73.08 | 74 | 99% | stone 128 | bob-limestone 128, bob-carbon-dioxide 3,197 |
| Stage 2 | bob-gold-plate | Mixing furnace 2 | 4 | 3.2 | 1.25 | 84.0 | 67.20 | 68 | 99% | bob-gold-ore 84.0, bob-chlorine 252 | bob-gold-plate 84.0 |
| Stage 2 | bob-brine-electrolysis | Electrolyser 5 | 3.5 | 1.5 | 2.33 | 128 | 54.84 | 55 | 100% | bob-brine 1,280 | bob-sodium-hydroxide 128, bob-chlorine 3,199, bob-hydrogen 1,280 |
| Stage 2 | bob-silver-plate | Mixing furnace 2 | 4 | 3.2 | 1.25 | 57.2 | 45.76 | 46 | 99% | bob-silver-ore 57.2 | bob-silver-plate 57.2 |
| Stage 2 | bob-silicon-plate | Electrolyser 5 | 3.5 | 3.2 | 1.09 | 47.1 | 43.10 | 44 | 98% | bob-calcium-chloride 94.3, carbon 47.1, bob-quartz 94.3 | bob-silicon-plate 94.3 |
| Stage 2 | bob-hydrogen-chloride | Chemical plant 4 | 3.5 | 1 | 3.50 | 145 | 41.29 | 42 | 98% | bob-chlorine 1,807, bob-hydrogen 1,445 | bob-hydrogen-chloride 3,613 |
| Stage 2 | bob-calcium-chloride | Chemical plant 4 | 3.5 | 1 | 3.50 | 128 | 36.54 | 37 | 99% | bob-hydrogen-chloride 3,197, bob-limestone 128 | bob-calcium-chloride 128, bob-hydrogen 1,279 |
| Stage 2 | advanced-oil-processing | Refinery 4 | 3.5 | 5 | 0.70 | 24.4 | 34.82 | 35 | 99% | water 1,219, crude-oil 2,437 | heavy-oil 609, light-oil 1,097, bob-sour-gas 1,341 |
| Stage 2 | bob-alumina | Mixing furnace 2 | 4 | 2 | 2.00 | 67.2 | 33.60 | 34 | 99% | bob-sodium-hydroxide 67.2, bob-bauxite-ore 67.2 | bob-alumina 67.2 |
| Stage 2 | bob-aluminium-plate | Electrolyser 5 | 3.5 | 3.2 | 1.09 | 33.6 | 30.72 | 31 | 99% | bob-alumina 67.2, carbon 33.6 | bob-aluminium-plate 67.2 |
| Stage 2 | bob-water-electrolysis | Electrolyser 5 | 3.5 | 2 | 1.75 | 44.8 | 25.60 | 26 | 98% | bob-pure-water 448 | bob-hydrogen 896, bob-oxygen 560 |
| Stage 2 | light-oil-cracking | Chemical plant 4 | 3.5 | 2 | 1.75 | 43.8 | 25.01 | 26 | 96% | water 1,313, light-oil 1,313 | petroleum-gas 875 |
| Stage 2 | carbon | Mixing furnace 2 | 4 | 2 | 2.00 | 48.8 | 24.39 | 25 | 98% | water 244, coal 48.8 | carbon 97.5 |
| Stage 2 | void-steam | Void pump | 5 | 1 | 5.00 | 122 | 24.30 | 25 | 97% | steam 1,215 | - |
| Stage 2 | void-bob-carbon-dioxide | Void pump | 5 | 1 | 5.00 | 117 | 23.42 | 24 | 98% | bob-carbon-dioxide 2,927 | - |
| Stage 2 | bob-petroleum-gas-sweetening | Chemical plant 4 | 3.5 | 1 | 3.50 | 73.8 | 21.08 | 22 | 96% | bob-sour-gas 1,476 | petroleum-gas 1,476, bob-hydrogen-sulfide 1,107 |
| Stage 2 | void-bob-hydrogen | Void pump | 5 | 1 | 5.00 | 98.8 | 19.75 | 20 | 99% | bob-hydrogen 1,975 | - |
| Stage 2 | bob-brine | Chemical plant 4 | 3.5 | 0.5 | 7.00 | 128 | 18.28 | 19 | 96% | bob-salt 128, bob-pure-water 1,280 | bob-brine 1,280 |
| Stage 2 | bob-salt | Mixing furnace 2 | 4 | 0.5 | 8.00 | 128 | 15.99 | 16 | 100% | water 3,199 | bob-salt 128 |
| Stage 2 | bob-titanium-plate | Electrolyser 5 | 3.5 | 3.2 | 1.09 | 16.8 | 15.36 | 16 | 96% | bob-calcium-chloride 33.6, carbon 16.8, bob-rutile-ore 33.6 | bob-titanium-plate 33.6 |
| Stage 2 | bob-ferric-chloride-solution | Chemical plant 4 | 3.5 | 2.5 | 1.40 | 13.9 | 9.90 | 10 | 99% | iron-ore 13.9, bob-hydrogen-chloride 416 | bob-ferric-chloride-solution 693 |
| Stage 2 | bob-pure-water | Distillery 5 | 3.5 | 2 | 1.75 | 17.2 | 9.84 | 10 | 98% | water 1,721 | bob-pure-water 1,721 |
| Stage 2 | bob-carbon-dioxide-oil-processing | Refinery 4 | 3.5 | 5 | 0.70 | 5.40 | 7.72 | 8 | 96% | bob-carbon-dioxide 270, crude-oil 540 | heavy-oil 324, light-oil 216, bob-sour-gas 135 |
| Stage 2 | sulfuric-acid | Chemical plant 4 | 3.5 | 1 | 3.50 | 23.1 | 6.59 | 7 | 94% | sulfur 115, iron-plate 23.1, water 2,307 | sulfuric-acid 1,154 |
| Stage 2 | bob-sulfur-3 | Chemical plant 4 | 3.5 | 1 | 3.50 | 22.1 | 6.32 | 7 | 90% | bob-hydrogen-sulfide 1,107, bob-oxygen 553 | sulfur 111 |
| Stage 2 | bob-nitrogen | Chemical plant 4 | 3.5 | 1 | 3.50 | 9.71 | 2.77 | 3 | 92% | bob-liquid-air 243 | bob-nitrogen 194, bob-oxygen 48.6 |
| Stage 2 | bob-sodium-hydroxide-sink | Chemical plant 4 | 3.5 | 0.1 | 35.0 | 60.8 | 1.74 | 2 | 87% | bob-sodium-hydroxide 60.8, sulfuric-acid 608, water 304 | steam 1,215 |
| Stage 2 | steel-plate | Mixing furnace 2 | 4 | 3.2 | 1.25 | 1.05 | 0.84 | 1 | 84% | iron-plate 2.10, bob-oxygen 10.5 | steel-plate 1.05 |
| Stage 2 | sulfur | Chemical plant 4 | 3.5 | 1 | 3.50 | 2.34 | 0.67 | 1 | 67% | water 70.3, petroleum-gas 70.3 | sulfur 4.68 |
| Stage 2 | bob-liquid-air | Air pump 4 | 5 | 1 | 5.00 | 2.43 | 0.49 | 1 | 49% | - | bob-liquid-air 243 |
| Stage 2 | bob-hydrogen-peroxide | Chemical plant 4 | 3.5 | 1 | 3.50 | 1.31 | 0.38 | 1 | 38% | bob-hydrogen 21.0, bob-oxygen 26.2 | bob-hydrogen-peroxide 10.5 |
| Stage 2 | ammonia | Chemical plant 4 | 3.5 | 1 | 3.50 | 0.53 | 0.15 | 1 | 15% | bob-nitrogen 5.25, bob-hydrogen 12.6 | ammonia 10.5 |
| Stage 2 | bob-nitric-acid | Chemical plant 4 | 3.5 | 1 | 3.50 | 0.53 | 0.15 | 1 | 15% | bob-nitrogen-dioxide 10.5, bob-hydrogen-peroxide 10.5 | bob-nitric-acid 10.5 |
| Stage 2 | bob-nitric-oxide | Chemical plant 4 | 3.5 | 1 | 3.50 | 0.53 | 0.15 | 1 | 15% | ammonia 10.5, bob-oxygen 13.1 | bob-nitric-oxide 10.5, bob-pure-water 6.30 |
| Stage 2 | bob-nitrogen-dioxide | Chemical plant 4 | 3.5 | 1 | 3.50 | 0.53 | 0.15 | 1 | 15% | bob-nitric-oxide 10.5, bob-oxygen 5.25 | bob-nitrogen-dioxide 10.5 |

</details>

<details><summary><b>Material balance: all 83 items and fluids</b></summary>

Coal and water consumption includes the steam plants (2.23 plants of 810 MW at 202.5 coal /s and 5,400 water /s each). Surplus 1.05 for `bob-robot-brain-4` is the finished output. Fluid by-products with no consumer end in `bob-void-pump`s (their recipes are in the table above).

| Item or fluid | Type | Produced /s | Consumed /s | Surplus /s | Transport (Ultimate belt 75 /s, pumped pipe line 4,800 /s) |
|---|---|---|---|---|---|
| copper-cable | item | 1,401 | 1,401 | 0 | 19 belts |
| bob-basic-electronic-components | item | 953 | 953 | 0 | 13 belts |
| bob-tinned-copper-cable | item | 864 | 864 | 0 | 12 belts |
| copper-ore (extracted) | item | 863 | 863 | 0 | 12 belts |
| copper-plate | item | 863 | 863 | 0 | 12 belts |
| bob-electronic-components | item | 651 | 651 | 0 | 9 belts |
| bob-silicon-wafer | item | 633 | 633 | 0 | 9 belts |
| bob-tin-plate | item | 567 | 567 | 0 | 8 belts |
| bob-tin-ore (extracted) | item | 567 | 567 | 0 | 8 belts |
| coal (extracted) | item | 548 | 548 | 0 | 8 belts |
| bob-integrated-electronics | item | 353 | 353 | 0 | 5 belts |
| bob-solder | item | 324 | 324 | 0 | 5 belts |
| bob-solder-alloy | item | 260 | 260 | 0 | 4 belts |
| plastic-bar | item | 228 | 228 | 0 | 4 belts |
| carbon | item | 193 | 193 | 0 | 3 belts |
| wood | item | 187 | 187 | 0 | 3 belts |
| iron-ore (extracted) | item | 148 | 148 | 0 | 2 belts |
| iron-plate | item | 134 | 134 | 0 | 2 belts |
| bob-salt | item | 128 | 128 | 0 | 2 belts |
| bob-sodium-hydroxide | item | 128 | 128 | 0 | 2 belts |
| bob-calcium-chloride | item | 128 | 128 | 0 | 2 belts |
| bob-limestone | item | 128 | 128 | 0 | 2 belts |
| stone (extracted) | item | 128 | 128 | 0 | 2 belts |
| bob-quartz (extracted) | item | 121 | 121 | 0 | 2 belts |
| sulfur | item | 115 | 115 | 0 | 2 belts |
| bob-basic-circuit-board | item | 109 | 109 | 0 | 2 belts |
| bob-wooden-board | item | 109 | 109 | 0 | 2 belts |
| cp-electronic-circuit-board | item | 109 | 109 | 0 | 2 belts |
| electronic-circuit | item | 109 | 109 | 0 | 2 belts |
| bob-resin | item | 98.5 | 98.5 | 0 | 2 belts |
| bob-silicon-plate | item | 94.3 | 94.3 | 0 | 2 belts |
| bob-gold-ore (extracted) | item | 84.0 | 84.0 | 0 | 2 belts |
| bob-gold-plate | item | 84.0 | 84.0 | 0 | 2 belts |
| bob-gilded-copper-cable | item | 75.6 | 75.6 | 0 | 2 belts |
| bob-processing-electronics | item | 75.6 | 75.6 | 0 | 2 belts |
| bob-alumina | item | 67.2 | 67.2 | 0 | 1 belt(s), 90% of one belt |
| bob-aluminium-plate | item | 67.2 | 67.2 | 0 | 1 belt(s), 90% of one belt |
| bob-bauxite-ore (extracted) | item | 67.2 | 67.2 | 0 | 1 belt(s), 90% of one belt |
| bob-circuit-board | item | 67.2 | 67.2 | 0 | 1 belt(s), 90% of one belt |
| bob-phenolic-board | item | 67.2 | 67.2 | 0 | 1 belt(s), 90% of one belt |
| cp-advanced-circuit-board | item | 67.2 | 67.2 | 0 | 1 belt(s), 90% of one belt |
| bob-silver-ore (extracted) | item | 57.2 | 57.2 | 0 | 1 belt(s), 76% of one belt |
| bob-silver-plate | item | 57.2 | 57.2 | 0 | 1 belt(s), 76% of one belt |
| bob-fibreglass-board | item | 52.5 | 52.5 | 0 | 1 belt(s), 70% of one belt |
| advanced-circuit | item | 33.6 | 33.6 | 0 | 1 belt(s), 45% of one belt |
| bob-rutile-ore (extracted) | item | 33.6 | 33.6 | 0 | 1 belt(s), 45% of one belt |
| bob-superior-circuit-board | item | 33.6 | 33.6 | 0 | 1 belt(s), 45% of one belt |
| bob-titanium-plate | item | 33.6 | 33.6 | 0 | 1 belt(s), 45% of one belt |
| cp-processing-board | item | 33.6 | 33.6 | 0 | 1 belt(s), 45% of one belt |
| bob-glass | item | 26.2 | 26.2 | 0 | 1 belt(s), 35% of one belt |
| bob-multi-layer-circuit-board | item | 18.9 | 18.9 | 0 | 1 belt(s), 25% of one belt |
| cp-advanced-processing-board | item | 18.9 | 18.9 | 0 | 1 belt(s), 25% of one belt |
| bob-silicon-nitride | item | 15.1 | 15.1 | 0 | 1 belt(s), 20% of one belt |
| bob-silicon-powder | item | 15.1 | 15.1 | 0 | 1 belt(s), 20% of one belt |
| processing-unit | item | 8.40 | 8.40 | 0 | 1 belt(s), 11% of one belt |
| bob-advanced-processing-unit | item | 2.10 | 2.10 | 0 | 1 belt(s), 3% of one belt |
| bob-module-case | item | 1.05 | 1.05 | 0 | 1 belt(s), 1% of one belt |
| bob-robot-brain-4 | item | 1.05 | 0 | 1.05 | 1 belt(s), 1% of one belt |
| steel-plate | item | 1.05 | 1.05 | 0 | 1 belt(s), 1% of one belt |
| water (extracted) | fluid | 22,659 | 22,659 | 0 | 5 lines |
| bob-hydrogen-chloride | fluid | 3,613 | 3,613 | 0 | 1 line(s), 75% of one line |
| bob-hydrogen | fluid | 3,454 | 3,454 | 0 | 1 line(s), 72% of one line |
| bob-chlorine | fluid | 3,199 | 3,199 | 0 | 1 line(s), 67% of one line |
| bob-carbon-dioxide | fluid | 3,197 | 3,197 | 0 | 1 line(s), 67% of one line |
| crude-oil (extracted) | fluid | 2,978 | 2,978 | 0 | 1 line(s), 62% of one line |
| petroleum-gas | fluid | 2,351 | 2,351 | 0 | 1 line(s), 49% of one line |
| bob-pure-water | fluid | 1,727 | 1,727 | 0 | 1 line(s), 36% of one line |
| bob-sour-gas | fluid | 1,476 | 1,476 | 0 | 1 line(s), 31% of one line |
| light-oil | fluid | 1,313 | 1,313 | 0 | 1 line(s), 27% of one line |
| bob-brine | fluid | 1,280 | 1,280 | 0 | 1 line(s), 27% of one line |
| steam | fluid | 1,215 | 1,215 | 0 | 1 line(s), 25% of one line |
| sulfuric-acid | fluid | 1,154 | 1,154 | 0 | 1 line(s), 24% of one line |
| bob-hydrogen-sulfide | fluid | 1,107 | 1,107 | 0 | 1 line(s), 23% of one line |
| heavy-oil | fluid | 933 | 933 | 0 | 1 line(s), 19% of one line |
| bob-ferric-chloride-solution | fluid | 693 | 693 | 0 | 1 line(s), 14% of one line |
| bob-oxygen | fluid | 608 | 608 | 0 | 1 line(s), 13% of one line |
| bob-liquid-air | fluid | 243 | 243 | 0 | 1 line(s), 5% of one line |
| bob-nitrogen | fluid | 194 | 194 | 0 | 1 line(s), 4% of one line |
| ammonia | fluid | 10.5 | 10.5 | 0 | 1 line(s), 0% of one line |
| bob-hydrogen-peroxide | fluid | 10.5 | 10.5 | 0 | 1 line(s), 0% of one line |
| bob-nitric-acid | fluid | 10.5 | 10.5 | 0 | 1 line(s), 0% of one line |
| bob-nitric-oxide | fluid | 10.5 | 10.5 | 0 | 1 line(s), 0% of one line |
| bob-nitrogen-dioxide | fluid | 10.5 | 10.5 | 0 | 1 line(s), 0% of one line |

</details>
<!-- calc-tables:end -->

Extraction sized to the material balance (stage 2):

| Raw material | Needed /s | Built | Capacity /s |
|---|---|---|---|
| Copper ore | 862.8 | 15 belts, 30 drills | 870 |
| Tin ore | 567.4 | 10 belts, 20 drills | 580 |
| Coal (processing and 3 plants) | 548.1, 582.3 with the plants' 8% margin | 11 belts, 22 drills | 638 |
| Iron ore | 148.2 | 3 belts, 6 drills | 174 |
| Stone | 127.9 | 3 belts, 6 drills | 174 |
| Quartz | 120.5 | 3 belts, 6 drills | 174 |
| Gold ore | 84.0 | 2 belts, 4 drills | 116 |
| Bauxite ore | 67.2 | 2 belts, 4 drills | 116 |
| Silver ore | 57.2 | 1 belt, 2 drills | 58 |
| Rutile ore | 33.6 | 1 belt, 2 drills | 58 |
| Crude oil | 2,978 | 5 pumpjacks | 3,375 |
| Water | 22,659 | 21 offshore pumps (9 for processing, 12 at the plants) | 25,200 |

An ore belt carries 58 /s (two drills, one per lane, about 29.5 /s per lane as measured), not the 75 /s belt limit, so belts and drills are sized on 58 /s.

---

## 4. Work environment architecture

### 4.1 Architecture

```
Cloud (design)                                   Owner's PC (execution)
  Claude work thread                               Claude Code session (Remote Control)
    reads data/all-items.json                        git fetch of the released commit
    generators, router, validators                   Factorio 2.1.25 headless server
    commits to the work branch  --- GitHub --->        + Bob's mods + Editor Extensions
    main fast-forward after approval                   + tesi-bridge mod (remote interface)
                                                     RCON on 127.0.0.1 only
  Project memory (rules, measured constants)         MCP server (14 tools) or Lua scripts
                               <--- results ---      measured results (JSON, Markdown) in v2/measured/
```

Only two things cross between the halves: blueprint data going to the game, and measured numbers coming back. The bridge mod turns a fixed set of actions into short JSON replies, so the agent never types long console commands:

- clear an area;
- place sources and sinks;
- import a blueprint;
- read back what was built;
- measure output;
- report machine status;
- check power;
- save.

### 4.2 Environment setup

1. **Isolated game copy.** Copy the Steam `Factorio` folder (2.1.25) to `factorio-test/` inside the repo root (it is gitignored). In the copy only, `config-path.cfg` points to its own `config/` and sets `use-system-read-write-data-directories=false`, so the player's own game and saves are never touched.
2. **Mods.** Copy into `factorio-test/mods/`:
   - the 75 mods pinned in [data/modpack/](data/modpack/README.md) (Bob's mods, Editor Extensions 2.7.1, Creative Mod items), with its `mod-list.json` and `mod-settings.dat`;
   - `agent/mod/tesi-bridge`.
3. **Worlds.** `factorio-testworld` (first world) and `factorio-testworld-v2` (second world) are Editor Extensions test-world scenarios: infinite reach, no walking, mining or crafting. Both share one game folder, so only one server runs at a time.
4. **RCON.** The server listens on 127.XXX only.
5. **Python.**
   - From the repo root: `python -m venv .venv`, activate it (`.venv\Scripts\activate` on Windows, `. .venv/bin/activate` on Linux and WSL), then `pip install -e ".[dev]"` and `pytest`. Extras: `v2` (numpy, scipy), `render` (Pillow), `dev` (both plus pytest). The install must be editable, because the code reads `data/` from the checkout.
   - For the v2 generators: `python v2/tools/build_merged.py data/all-items.json v2/merged.json`.
   - The router and the splitter simulator are compiled on first use; `python v2/native.py` builds them now. It needs GCC or Clang: `apt install build-essential` on Linux and WSL, `pip install ziglang` (found by itself) or MinGW-w64 on Windows (for example `pacman -S mingw-w64-ucrt-x86_64-gcc` in MSYS2, with `C:\msys64\ucrt64\bin` on `PATH`). `CC` and `CXX` choose another compiler.
   - `v2/floorplan/render_explained.py` also needs Node.js with the Playwright package (`npm install -g playwright`, then `npx playwright install chromium`).
6. **MCP server (optional).** From `agent/`, with `FACTORIO_RCON_PASSWORD` set, run `python -m mcp_server.server`. Register it in Claude Code with `claude mcp add tesi -- python -m mcp_server.server`.

### 4.3 Reproducing the results

0. **Prerequisites.** The install and compiler from 4.2, step 5. From the repo root, build the merged recipe file, which is not committed: `python3 v2/tools/build_merged.py data/all-items.json v2/merged.json`.
1. **Planning data and slices.** Rebuild them with the commands in [v2/README.md](v2/README.md#rebuilding). The generators are deterministic, so the files come out identical.
2. **Factory.** `cd v2/assembly && FLUID_CACHE=/tmp/fcache python3 assemble.py --channel 10 --side-gap 3 --stall-from 24` writes `final.json` and `final.txt` with 0 errors (about 13 minutes on 4 cores, mostly pipe and belt routing; a second run with the same `FLUID_CACHE` skips the pipe stage), then `python3 kpi.py`. Checked on 2026-12-22: the rebuilt `final.txt` is byte-identical to the committed file (SHA-256 8d528d26...).
3. **Stage 2.** From `v2/stage2`, run `gen_stage2.py`, `assemble2.py` and `kpi2.py`. With the balancer layout the router takes about 45 minutes the first time (pipes about 25 minutes, belts about 18); set `FLUID_CACHE` to a directory to reuse the pipe routing on later runs. The full commands are in [v2/stage2/README.md](v2/stage2/README.md). The factory and stage 2 outputs must be byte-identical between runs; see [export/README.md](export/README.md) for the checks.
4. **Deploy in the game.** Follow [v2/plan/final-assembly-setup.md](v2/plan/final-assembly-setup.md):
   1. backup save;
   2. clear the area;
   3. import with `raise_built`;
   4. fidelity check;
   5. pole wires;
   6. smoke test;
   7. measured run.

### 4.4 Running it

On a machine that has the local `factorio-test/` game copy, from `agent/tools/`. The `.cmd` files are Windows shortcuts that use `.venv`; on Linux run the same actions with `python agent/tools/testworld.py serve|play|save|stop`, and set `TESI_WORLD=factorio-testworld-v2` for the second world. From WSL with a Windows game, run these with Windows Python.

- `start-server.cmd`, then `play.cmd`
- `save-now.cmd` saves without stopping
- `stop-server.cmd` saves and quits
- `v2-start-server.cmd`, `v2-play.cmd`, `v2-save-now.cmd`, `v2-save-as.cmd` and `v2-stop-server.cmd` do the same for `factorio-testworld-v2` (stop the other server first)

> **Steam:** keeping Steam open is preferred, but not required. `play.cmd` joins under one fixed player name taken from `config/player-name.txt` (written into the client's `player-data.json`) and stops the game from relaunching through the Steam install. So joining with Steam closed gives you the same character, inventory and editor mode, and the world is not affected, because it lives in the server's save. If `config/player-name.txt` is missing, `play.cmd` warns and the client joins under whatever name Steam gives it; without Steam running that creates a new, empty character, so in that case keep Steam open.

Record a finished block with `python agent/tools/testworld.py complete-milestone` (see the workflow notes).

### 4.5 Data used and gathered

| Data set | Origin | Use |
|---|---|---|
| `data/all-items.json` (3.4 MB) | Exported from the modded game | Single source of truth for recipes, machine speeds, sizes, fluid boxes and inserter vectors |
| Owner's blueprint books | `blueprints/` | First-world baseline, designs and ratios |
| Factory Planner export | `data/factory planner tesi 1persec.txt` | Cross-check of machine counts |
| Measured constants | `v2/measured/measurements-v2.json` | Inserter, loader, belt, pipe and power plant rates used by every generator and validator |
| Milestone KPIs | `milestones/` | Throughput, power and entity counts per block |
| Production runs | `v2/measured/final` to `final5` (runs 1 to 5) | 120 windows of 60 s per run: output per recipe, power, UPS, machine states |

### 4.6 Tool catalogue

Every tool in the pipeline, in the order a design passes through it. Paths are relative to the repository root. "Gate" marks a tool whose pass is required before the next step.

**A. Master data and planning (offline, no game)**

| Tool | Role | Input to output | Why it matters |
|---|---|---|---|
| Data export ([agent/tools/data_export/](agent/tools/data_export/README.md), run on the PC) | Reads the game's own prototype data | Running game to `data/all-items.json` (items, recipes, machine speeds, sizes, fluid boxes, inserter vectors) | Single source of truth. No prototype name or ratio is ever guessed. |
| `v2/tools/build_merged.py` | Normalises the export | `all-items.json` to `v2/merged.json` (not committed) | Gives every tool the same data-raw shape. |
| `v2/data/registry-v2.json` | Chain registry | Hand-verified list of the 34 recipes and 19 boundary items | The bill of materials the design is sized against. |
| `v2/tools/linesheet.py` | Line balancer | Registry and merged data to `v2/data/linesheet-v2.json/.md`: machines per recipe, utilisation, flows, tiles, MW | Capacity planning. The 5% buffer (scale 1.05) and the measured ore-belt rate come from `v2/data/design.json`. |
| `v2/tools/budget.py` | Port and belt budget | Line sheet to belts and inserters per machine port, ports above one fast inserter's capacity flagged | Finds material-handling limits before layout. |
| `v2/extraction/size.py`, `v2/extraction/lp.py` | Stage 2 sizing and recipe plan | Raw resources to a linear program (scipy HiGHS) over 121 candidate recipes, 1,993 machines | Picks the make-or-buy mix with no unused by-product. |
| `v2/tools/calc_tables.py` | Documentation generator | Line sheet and LP to the section 3 tables in this README (`--check` verifies they are current) | Keeps the report in step with the data. |
| `v2/floorplan/` (`flows.py`, `strips.py`, `areas.py`, `floorplan.py`) | Floorplan model | Flows between blocks to block sizes and positions that minimise estimated belt length | Sets the layout before any entity is placed. |

**B. Generators (blueprints as code, deterministic)**

| Tool | Role |
|---|---|
| `v2/gen/gen_cable_slice*.py`, `gen_solder_slice.py`, `gen_wafer_slice.py`, `gen_slice4.py`, `gen_slices.py`, `celllib.py` | Slice generators. Each turns a line-sheet row into a blueprint block (machine columns, inserter vectors, belts, poles) and checks it before writing. `--selftest` on `gen_slices.py` seeds 9 defects to prove the validator catches them. |
| `v2/gen/gen_wall.py`, `gen_plant.py` | Boundary wall (35 item belts, 12 fluid lines) and the 810 MW steam plant block. |
| `v2/gen/harness.py`, `harnesslib.py`, `test_expect.py` | Test harness builder: wraps a finished slice in infinite sources and sinks and states the expected numbers for the game test. |
| `v2/handover/gen_handover.py`, `distlib.py`, `flows.py` | Hand-over modules between blocks: 32 distributors and 46 lane packers (two items on one belt, one per lane). |
| `v2/handover/balancers/` | Library of 112 tested belt balancer designs (Belt Balancer Compendium, converted to the ultimate tier) that `distlib.py` selects from. |
| `v2/handover/splitsim.py`, `splitsim.c`, `balsim.py` | Belt and splitter simulators with back-pressure. A distributor is accepted only if the simulation delivers at least 99.5% of demand. A plain max-flow check was not enough (it passed a design that starved in the game). |
| `v2/stage2/gen_stage2.py`, `cells.py`, `extract.py` | Stage 2 blocks: generic machine columns for each LP recipe, and the mining and pumping modules. |

**C. Assembly and routing**

| Tool | Role |
|---|---|
| `v2/assembly/model.py`, `place.py` | Model of the 26 blocks and 576 nets between their ports, and the band placement from raw material to product. |
| `v2/assembly/assemble.py` with `router.cpp` | Router. An A* belt router with negotiated congestion (compiled to a shared library by g++) and a pipe router with pipe-to-ground. It prefers surface belts and uses undergrounds only to cross. Output is deterministic. `FLUID_CACHE` reuses the pipe routing. Also places the plant and the power poles. |
| `v2/stage2/assemble2.py` | The same for the whole network: the unchanged factory plus ore, water, oil and processing. |
| `v2/assembly/kpi.py`, `v2/stage2/kpi2.py`, `render.py` | KPI tables (tiles squared, entity, belt, pipe and inserter counts, MW) and the pictures, including the legend column. |
| `export/build_export.py` | Export index: checksums, comparison KPI table, optional zip. |

**D. Validation (gates)**

| Tool | Role |
|---|---|
| `agent/tesi/validate.py` (gate) | Bounding-box collisions and inserter endpoints. Sizes come only from `all-items.json`. |
| `agent/tesi/connect.py` (gate) | Connectivity validator. Checks belts, undergrounds, splitters and loaders; pipes and pipe-to-ground reach; inserter pickup and drop on the right lane (adjustable vectors included); lane load above 80% or beyond what the belts ahead can take (`laneflow.py` follows each lane through the splitters); fluid segment span (320 tiles per axis); power coverage; rates per port. It found 57 defects in the owner's first component book that took hours to find in the game. |
| `agent/tools/run_check.py` | Command line for the complete offline validation (layout, connectivity, pole wires, power) on any blueprint string, book or file; exit code 1 on errors. Used before every export. |
| `agent/tesi/wires.py`, `v2/tools/add_wires.py` | Pole wiring (a script import leaves poles unwired). |
| `agent/tesi/blueprint.py` | Blueprint string `0eN...` to JSON and back. |
| `agent/tests/` | Unit tests (`python -m pytest` from the repository root). |

**E. Game bridge and measurement (on the PC, over RCON)**

| Tool | Role |
|---|---|
| `agent/mod/tesi-bridge`, `agent/mcp_server/` | Factorio mod and MCP server that let the agent import blueprints, place sources and read statistics without a player. |
| `agent/tools/testworld.py`, `agent/tesi/milestone.py`, `saves.py` | Server control, named saves, and milestone recording (a block is recorded only when validated and at target). |
| Game run scripts (factory: `v2/assembly/game/`, stage 2: `v2/stage2/game/`; the ones in `v2/measured/` are records) | Setup, fidelity check (every built entity against the blueprint), 10-minute smoke test, then the 2-hour run in 120 windows of 60 game seconds with gates (mean, 10-window block, per-recipe need, power). Stage 2 adds a cold-start bootstrap (coal into the boilers) and the crude top-up (section 4.7). |

**F. First-world audit tools (archived in `agent/phase1/`, not maintained)**

`bp_audit` (static audit of a blueprint book: inserters on nothing, products on input belts, one-lane outputs, side-loads), `ratio_audit` (measures real rates in the running world and compares them with the planned ratios), `assessment` (completion figures at 0.2 and 1.0 /s) and `power` (fixed copy of the 810 MW plant blueprint). Their findings became the validator's rule set.

**G. Process tooling**

`v2/token-tools/tok.py` reads large files in sections so that a new working session starts with about 5,000 tokens of context instead of 30,000 to 60,000.

### 4.7 Assumptions and deliberate shortcuts

These are stated so the results are not read as more than they are:

- **Crude oil top-up (deliberate cheat).** The five crude-oil spots are infinite resources, but their yield falls with every pumpjack cycle, from 100% to a floor of 20% after about 2.5 game hours (run 1: 0.314 /s). In all later stage 2 runs a script (`v2/stage2/game/topup_crude.py`) resets any spot below 300,000 back to 300,000 every 10 game seconds (3,930 to 4,500 resets per run). The pumpjacks therefore deliver their design rate of 3,375 /s for the whole run, against 2,978 /s needed. The alternative was a larger starting amount; Joseph chose the script. **Consequence for the thesis:** crude oil is a constant-supply boundary, not a depleting field. A real field with declining yield would need more wells or a lower production target, and this model does not test that.
- **Ore yield.** Ore patches are infinite variants at 60,000 per tile, which is the 20% yield floor, so they never deplete. Drill output (about 168 /s per drill with 8 speed modules) is far above the belt limit, so the yield level does not limit throughput.
- **Water is unlimited** (offshore pumps), and the electricity comes from coal burnt in the game's own boilers, so the coal supply is part of the measured system.
- **Start-up.** The stage 2 gate is a 2-hour mean, so a long start-up counts against it. Start buffers (coal pre-fill in the boilers, a bootstrap script) are part of the setup.
- **Test equipment.** Slice tests use infinite sources and sinks, and one sink takes only about 58 /s per loader, so sinks are sized to the measured rate.

---

## 5. v2 test world, step by step

1. **Chain registry.** All 34 recipes from `bob-robot-brain-4` down to 19 boundary items (plates, wafer inputs, fluids). Machine choice is restricted to verified max tiers. [v2/data/](v2/data/)
2. **Line sheet and port budget.** Machines per recipe, then belts and inserters per machine port, from measured inserter rates. Ports above one fast inserter's capacity are flagged. [Line sheet](v2/data/linesheet-v2.md), [budget](v2/data/budget-v2.md)
3. **Connectivity validator.** Built and unit-tested before any layout, so every later design passes the same gate. [Docs](agent/docs/connect-validator.md)
4. **Measurements.** Inserter, loader, belt, pipe and power plant rates were measured in the v2 world. They replace assumptions in all later math. [v2/measured/](v2/measured/)
5. **Floorplan and boundary wall.** Block sizes come from the real generated slices. The wall carries 35 item belts and 12 fluid lines, next to the power plant block. [v2/floorplan/](v2/floorplan/)
6. **Build slices 1 to 8.** All generated and validated with 0 errors. [v2/gen/](v2/gen/)

   | Slice | Products |
   |---|---|
   | 1a, 1b | Cables |
   | 2 | Solder |
   | 3 | Silicon wafers |
   | 4 | Resin, wood, plastic, glass, nitride, carbon |
   | 5 | Components |
   | 6 | Boards |
   | 7 | Circuits and processing units |
   | 8 | Robot brain |

7. **Game test of every slice.** Every slice ran inside test harnesses (infinite sources and sinks). All 33 recipes reached their need in ten 60 s windows, the robot brain ran at 1.00 /s, and 16,352 entities were imported with no difference. [Results](v2/measured/slices/results.md)
8. **Hand-overs.**
   - 32 splitter distributors, checked by max-flow and then by simulation.
   - Lane packers for the 46 belts that carry two items.

   [Plan](v2/handover/handover-plan.md)
9. **Final assembly.** All blocks, hand-overs, boundary sources, the 810 MW plant and poles go into one blueprint, routed and validated with 0 errors. [v2/assembly/](v2/assembly/)
10. **Production runs in the v2 world.** Each run lasted 2 game hours. [Run 5 results](v2/measured/final5/run.md)

    | Run | Output | Limited by | Fix that followed |
    |---|---|---|---|
    | 1 | 0.696 /s | Resin distributor | Distributors rebuilt to pass the splitter simulation |
    | 2 | 0.923 /s | Lane packer 7 | Packers re-rated to 7.5 /s per fast inserter |
    | 3 | 0.947 /s | No single bottleneck; most recipes at 94 to 95% of need | 5% capacity buffer (step 11) |
    | 4 | 0.963 /s | Lane imbalance: the four copies of lane packer 9 drew almost only from one lane of the electronic components belt | Every second packer copy mirrored, so it draws from the other lane |
    | 5 | **1.000 /s** | Target met; all 34 recipes at or above need, 525 MW, idle 5.8% | None needed |

11. **Capacity buffer.** Every recipe was re-sized for 1.05 /s, about 5% spare machines: 1,306 machines, 339 x 445 tiles, 0 errors. The fourth run then exposed a lane imbalance at the lane packers; after the mirror fix the fifth run met the target (step 10).
12. **Stage 2: supply from ore, water and oil.** Numbers below are the current balancer build (step 14); the first build had 78 drills, 28 pumps and 553 x 900 tiles. [v2/stage2/](v2/stage2/README.md)
    - **Factory:** the tested factory is kept unchanged.
    - **Supply:** its 98 boundary sources are replaced by:
      - 10 infinite ore fields with 102 `bob-mining-drill-4` (8 super speed modules each);
      - 5 `bob-pumpjack-3`;
      - 21 offshore pumps;
      - 1,993 max-tier processing machines chosen by linear program.
    - **Power:** 3 coal-fired steam plants.
    - **Layout:** ore fields on the north edge, then three processing bands (smelting, chemistry, oil), the factory to the south and the plants to the west.
    - **Result:** <!-- size:network -->572 x 809 tiles, 134,620 entities<!-- /size -->, 0 errors in every check. Game results: steps 13 and 14.
13. **Stage 2 in the game (2026-12-14 to 2026-12-17).** Seven whole-chain runs of 2 game hours each. [Run 7 results](v2/measured/stage2/run7/run.md)

    | Run | Output | Limited by | Fix that followed |
    |---|---|---|---|
    | 1 | 0.314 /s | Crude oil spots fell to the 20% yield floor | Crude top-up script (section 4.7) |
    | 2 | 0.366 /s | Oxygen had no sink, nitrogen plants blocked | Oxygen overflow valve and void pumps |
    | 3 | 0.526 /s | Alumina block (one input belt for two sides), chlorine with no sink | Alumina feed, chlorine valve |
    | 4 | 0.943 /s | Ore belts sized at 75 /s; a drill drops only about 29.5 /s per lane | Ore belts sized at 58 /s, 100 drills |
    | 5 | 0.982 /s | Iron feed short (53.3 of 62.4 /s) | Mirrored lane packers, lane-aware distributor check |
    | 6 | 0.987 /s | Petroleum gas short, hydrogen sulfide backed up the sweetening plants | Hydrogen sulfide overflow valve and 3 void pumps |
    | 7 | **1.0047 /s** | Target met: 1,736 MW mean, steady about 1.008 /s | None needed |

14. **Balancer distributors, surface-first routing (2026-12-17).**
    - **Why:** the first layout had undergrounds and splitter walls everywhere. Distributors now come from the Belt Balancer Compendium (ultimate tier, 112 tested designs) and belts and pipes stay on the surface unless they must cross.
    - **Offline result:** factory 339 x 398 tiles (was 339 x 445), splitters 967 -> about 300, routed underground ends 4,596 -> about 2,300; 0 errors in every check.
    - **Game result, factory:** run 1 0.9765 /s (solder balancers starved four belts, cause not found offline), after putting splitter rows back for solder, electronic components and processing unit: run 2 **0.9961 /s**, lowest 10-window block 0.9867.
    - **Game result, stage 2:** steady state **1.005 /s** from minute 91, but a 75-minute start-up (run 7: 13 minutes). Cause from a live probe: at start alumina is idle, so the sodium hydroxide sink (sized for the 61 /s surplus) cannot take the 128 /s the brine electrolysers make; they block, chlorine runs dry and the hydrogen chloride, calcium chloride, silicon and titanium chains stall. Fixed in step 15.
    - **Lesson:** an offline lane simulation passing is not proof; the solder balancers passed it and still lost 4.5 % in the game.
15. **Start-up fix, 1.0 vs 1.05 test, underground audit (2026-12-18).**
    - **Start-up fix (stage 2).** The stall was a loop: with the factory idle, alumina takes no sodium hydroxide and the chemical sink runs out of sulfuric acid (acid comes from sulfur, from hydrogen sulfide, from sweetening, which blocks while petroleum gas is unused), so the brine electrolysers fill up and chlorine stops. Fix: a priority splitter on each of the 3 sodium hydroxide belts in front of the distributor; only when the distributor backs up do items go to 21 electric incinerators (1 super speed module each, 3.5 /s, 73.5 /s in all; at most 54.5 /s were needed). Steady state is unchanged. Build: 134,672 entities, 0 errors. [Procedure](v2/plan/stage2-setup.md), [results](v2/measured/stage2/overflow/run.md).
    - **Game result (cold start, 2 h).** Electrolysers 96 to 100% working from minute 4, chlorine never stalled. Incinerators burned about 50 /s while alumina was idle and about 2 /s in steady state (priority correct). **Sustained 0.98 /s from minute 46 (was 91)**; blocks of 10 windows: 0.82, 0.82, 0.94, then 0.99 to 1.007; last 30 windows 0.994. Whole-run mean 0.9636 /s, so the gate still fails because of the climb. The best whole-run result stays run 7 (1.0047 /s, first layout). Left open: a slow climb at about 0.8 /s from minute 11 to 40, cause not traced.
    - **1.0 vs 1.05 /s hypothesis: rejected.** 31 machines were added to the 14 recipes with under 1.2% spare ([experiment](v2/experiments/gap-1.05/README.md), factory 341 x 400, 0 errors). Game result: **0.9471 /s**, lower than the 0.9961 /s of the tested build; lowest 10-block 0.905, idle 12.4%. Machines upstream were output-blocked (9 to 10%) while processing units (13.8%), advanced processing units (11.4%) and robot brains (21%) waited for input. So the cap is in distribution and hand-over, not in machine count, and the extra machines changed the hand-overs (splitter rows for basic electronic components, wider spacing) enough to cost throughput. The tested factory in `v2/assembly` is unchanged. [Results](v2/measured/gap105/run.md).
    - **Undergrounds.** [Audit and findings](v2/plan/undergrounds-and-compaction.md): factory 1,188 underground pairs, stage 2 2,070; the average jump is 17 tiles over 2 to 5 belts, and only 40 pairs cross nothing. A block-order optimiser predicted 34% fewer crossings but the real routing gave 4.5% more undergrounds, so it was dropped. A trim pass (`v2/assembly/trim_ug.py`) shortens every jump to the crossed span: 4,339 tiles (factory) and 7,997 tiles (stage 2) go back to the surface, 0 new errors; not applied to the committed blueprints yet. The number of ends only falls with fewer crossings by design.
    - **Ramp fix 2: ferric chloride +3 machines (stage 2, 13 instead of 10).** The block had 1% spare and its pipe filled slowly (0.40 to 0.93 over an hour) while circuit boards lost 22% to fluid shortage early. Game result (cold start, 2 h, [results](v2/measured/stage2/ferric/run.md)): **mean 0.9900 /s**, lowest 10-block 0.930 (overflow run 0.810), 1,736 MW; minutes 11 to 40 are 0.08 to 0.14 /s higher than before; steady state from about minute 60 is 0.998 to 1.010 /s. Ferric chloride 13.64 /s against 13.2 needed. The gate still fails on the ramp; the remaining tail is the oil and sulfur chain (bob-sulfur-3 0.978, CO2 oil processing 0.979 of need), a hypothesis not yet tested.
    - **Cap diagnostic and hand-over experiment (factory).** A read-only per-machine trace on the tested build's end state (0.9872 /s) put the shortage at the last machine of each cp-advanced-circuit-board column (electronic components, basic electronic components, circuit board) and at the advanced processing unit block. In the generator, balancer groups of equal-rate consumers had only 0.2% supply margin (a balancer cannot move items to a neighbouring group). Option `SPREAD=1` in `v2/handover/distlib.py` pairs one large and one small consumer per balancer (circuit board margin 0.2% to 5%). Game result: **0.9868 /s**, the targeted starvation disappeared (circuit board never missing, pack3 lanes full, cp-advanced-circuit-board, advanced circuit and processing unit at 1.0027 of need) but the limit moved to the advanced processing unit block (electronic circuit 7.8% short) and 22 distributor outputs ran hungry. **Not adopted**; the committed factory is the 0.9961 /s build. [Results](v2/measured/spread/run.md), [diagnostic](v2/measured/diag-cap/).
    - **Rebuild from the current plan (2026-12-22).** The committed stage 2 file was built before the drill rate and the design scale moved into one place, so a fresh build no longer matched it: the planner now asks for 582.3 coal /s, and 10 belts bring 580. The rebuild has 11 coal belts and 22 coal drills. That is the only planning difference; everything east and south of the coal field moves by one block width. Size 572 x 811 tiles (was 564 x 803, +2.4%), 134,956 entities (+367), +273 belt tiles, +12 splitters, +65 pipe pieces, +6 pumps, estimated power +3 MW, 0 errors. Game result (cold start, 2 h, [results](v2/measured/stage2/rebuild/run.md)): **mean 0.9957 /s** against 0.9900 before, lowest 10-block 0.930 as before, blocks from minute 50 on at 1.007 to 1.020, 1,738 MW. The difference is within the variation between runs, and both builds used about 526 coal /s, so the 11th belt is margin and not the reason for the better mean.
    - **Limits of the evidence (for the thesis).** Every configuration up to this step has one game run, no repeats. The same factory build gave 0.9961 /s in its two-hour run and 0.9872 /s in the diagnostic, but the diagnostic was a different kind of measurement (30 windows on a world that had already run); the repeats in step 16 replace the earlier estimate of 1% run-to-run variation. The factory build passes the 0.995 mean gate (0.9961) but not "every recipe at or above need". Stage 2 passes the mean gate in run 7 (1.0047 /s, first layout) and with the current build (0.9957 /s); the runs between them (overflow 0.9636, ferric 0.990) shortened the ramp but did not pass it. The crude oil top-up (300,000 every 10 s) is a deliberate simplification. The 0.5% counting tolerance comes from the slice tests (inserter and sampling granularity).
16. **Three improvements (2026-12-22): distributors, stage 2 start, repeat runs.**
    - **Thin distributors regrouped (factory).** A splitter balancer cannot pass items to a neighbouring balancer of the same distributor, so what counts is the spare supply of each group, not of the item as a whole. The old planner cut the consumers into groups in order of size. For basic electronic components that left 1.0 to 1.7% spare in the groups of the board belts while another group had 17% it could not use. The new search (`plan_mixed` in `v2/handover/distlib.py`, switched on per item by `mixed_groups` in `v2/data/design.json`) may mix consumers of any size; it keeps the two belt lanes balanced and simulates every balancer at the need plus the spare. Two builds, one change each:

      | | before (balancers run 2) | build 1: basic electronic components | build 2: plus circuit board, superior circuit board, silicon wafer |
      |---|---|---|---|
      | Smallest spare supply of the changed groups | 1.0% (0.2% circuit boards, 0.7% wafers) | 4.7% | 4.7% |
      | Robot brains, mean of 120 windows | 0.9961 /s | 0.9982 /s | **1.0007 /s** |
      | Lowest 10-window block | 0.9867 | 0.990 | 0.9917 |
      | Lowest recipe, share of need | 0.989 (12 recipes under 0.995) | 0.9955 | 0.9978 |
      | Power, idle share | 523 MW, 6.1% | 523 MW, 5.9% | 525 MW, 5.7% |
      | Tiles, entities | 339 x 398, 52,319 | 339 x 398, 52,395 | 339 x 396, 51,890 |
      | Gates | recipe gate failed | all passed | all passed |

      Build 2 is the exported factory ([run 1](v2/measured/regroup/run1/run.md), [run 2](v2/measured/regroup/run2/run.md)). The recipes behind the changed distributors moved most (cp-electronic-circuit-board 0.990, 0.9987, 0.9997 of need) and no recipe is under its need any more. The repeats below show that the whole step from 0.9961 is larger than the start state explains, while the step from build 1 to build 2 is not. The router needed one addition for build 2: when the last few belts only swap places, it routes their neighbourhood again (`--stall-from`).

      ![Factory: recipes short of their need, before and now](v2/gallery/improvements/1_factory-recipes.png)
    - **Slow start of the whole network.** The sampler now also records which ingredient a waiting machine misses. A 60-window [diagnosis](v2/measured/stage2/diag-ramp/run.md) of the previous build from a cold start found two causes that do not depend on each other. (1) Robot brains waited for advanced processing units, those for their boards, those for integrated electronics and those for silicon wafers: the wafer machines on five of the seven silicon plate belts had 2% spare supply, the other two belts 19%. (2) Sulfur ran 8% short of oxygen: until the nitric acid pipes are full (about 65 minutes) their makers use 119 oxygen/s instead of 42, and all 26 electrolysers were already at full speed. The heavy oil suspected in step 15 was not the cause. Fix, both in `v2/data/design.json`: one balancer for all seven silicon plate belts (7% spare for each), 3 more water electrolysers and 1 more pure water machine. Rebuilt once with the new factory inside, 0 errors, measured from a cold start without pre-filled belts or pipes:

      | | before (stage2/rebuild) | now (stage2/ramp-fix) |
      |---|---|---|
      | Robot brains, mean of 120 windows | 0.9957 /s | **1.0003 /s** |
      | Lowest 10-window block (gate 0.98) | 0.930 | 0.972 |
      | Minutes 1 to 10, 11 to 20, 21 to 30 | 0.99, 0.94, 0.96 | 1.01, 1.05, 0.975 |
      | Ramp-up: every later 10-window block at least 0.98 | 45 min after the cold start | 42 min |
      | Mean after the ramp-up | 1.007 /s, partly from stock | 0.995 /s |
      | bob-sulfur-3, share of need | 0.978 | 1.018 |
      | Recipes under 0.995 of need | 14 | 4 |
      | Power | 1,738 MW | 1,745 MW |
      | Tiles, entities | 572 x 811, 134,956 | 572 x 809, 134,620 |

      The sulfur goal is met, the block goal is missed by 0.8%. What is left has another cause: electronic components are made at a flat 1.00 of need, and while the belts behind cp-processing-board fill (until about minute 26) those boards run at 1.05 and take the parts that cp-advanced-circuit-board then lacks (0.94), so processing units dip about ten minutes later. The balance of electronic components closes within 0.5% in every 4-minute block. The repeat runs recorded what the waiting board machines miss, and it is the electronic components. The higher rate after the ramp-up in the previous build came from stock: from minute 60 it used processing units at 1.015 of need and made 0.993. bob-carbon-dioxide-oil-processing (0.984) is not a shortage: the heavy oil it makes is full, because advanced oil processing runs above its plan. The other three recipes under 0.995 are cp-advanced-circuit-board (0.990), wooden board and basic circuit board (0.994). Crude oil was topped up by script.

      ![Whole network: robot brains per second after a cold start, before and now](v2/gallery/improvements/2_network-cold-start.png)
    - **Repeat runs.** Both exported blueprints were frozen and built again from the same save, with nothing changed except 0 to 13 (factory: up to 37) extra game seconds before the power plant starts, because identical starts give identical runs. Five different factory runs and three of the whole network, 120 windows each; [all runs, the statistics and the limits](v2/measured/repeats/README.md) are generated from the run files by `v2/tools/repeats.py`. The factory passes every gate in every run. The whole network misses the block and recipe gates in every run, and the lowest ten minutes always lie between measured minutes 20 and 31, so that dip belongs to the design. After its ramp-up of 42 to 45 minutes it makes 0.996 /s.

      ![Repeated runs of both exported blueprints](v2/gallery/improvements/3_repeat-runs.png)

      The three charts and gallery steps [M13](v2/gallery/steps/M13.md) and [M14](v2/gallery/steps/M14.md) are drawn from the run files by `v2/tools/improvement_pictures.py`.
17. **Remaining work.**
    - Whole network, minutes 20 to 32 (0.967 to 0.972 /s): more electronic component capacity, or a priority for cp-advanced-circuit-board (optional, changes the factory).
    - Layout: bus-style channels or distributors in placed order to cut crossings; apply the trim pass to the final export.
    - Optional: a Power BI report on the exported data.

---

## 6. How the first test world fed v2

The first world built the owner's one-module design (0.2 /s) block by block:

- 40 upstream blocks and 26 component blueprints;
- 11 ore arrays (792 drills), 192 offshore pumps and 64 pumpjacks;
- power from a real 810 MW coal plant.

It reached 0.22 /s ([timeline](milestones/TIMELINE.md)). v2 took four things from it:

- **The master data**, verified against what the game actually built.
- **The defect catalogue** (missing belts, outputs on one lane, side-loads, a drain setting read as 5000%), which became the rule set of the connectivity validator.
- **The power reality**: 523 MW per 0.2 /s module, and the 810 MW plant limit.
- **The case for a new design.** Copying the module five times would build only 27% of the blocks that 1.0 /s needs, at utilisations from 2% to 100%, so v2 was designed from the recipe table instead. [Assessment](analysis/factory-completion-assessment.md)

---

## 7. Lessons learnt

**Throughput and capacity**

- **Material handling, not machines, sets the limit.** A tinned cable machine needs 24 cable/s. One fast inserter moves about 12 /s from a belt, and only about 8.5 /s belt to belt inside a dense factory. Handling rates have to be measured in context.
- **Capacity on paper is not throughput.** The salt block should make 96 /s by machine count but delivered 74.8 /s, capped by one output belt.
- **Lane load above 80% costs output.** At 89.6% the last inserter on the lane waits for gaps and loses 12%.
- **Splitters do not steer.** A max-flow check that assumed steerable splitters passed a distributor that starved in the game: 14 of 32 /s. A simulation with even splits and back-pressure predicted it, and is now a release gate.
- **Plan a capacity buffer.** Without spare capacity every recipe ran at 94 to 95% of need. A 5% buffer is cheaper than chasing each small loss.
- **Belts have two lanes, and inserters prefer the near one.** Inserters standing on one side of a belt empty the near lane first. Four identical packers took 101.9 /s from one lane and 2.2 /s from the other, so one lane hit its 37.5 /s limit while the other backed up into the makers. Mirroring every second copy balanced the lanes and lifted output from 0.963 to 1.000 /s.
- **A model is only as fine as its smallest unit.** The splitter simulation tracked items per belt tile, not per lane, so it could not see the lane imbalance. Only lane-level counts in the game found it.

**Measurement and validation**

- **Measure, do not only calculate.** Most blocks matched the math within 1%, which is what makes the exceptions informative.
- **Test equipment can be the bottleneck.** One test sink (a loader into a void chest) takes only about 58 /s, so a lane packer looked short until a second sink was added.
- **Validate the import, not only the design.**
  - A script import leaves poles unwired and module slots empty.
  - Infinity pipes stored the wrong fluid temperature, so 27 of 31 fluid sources were dropped until it was corrected.
  - Fidelity checks now compare every built entity with the blueprint.
- **Hidden limits need a test.** A fluid segment stops working past 320 tiles per axis, with no warning: 321 tiles carry nothing.
- **One wrong setting can starve a chain.** A drain level of 50 was read as 5000%. It filled tanks for hours, then stopped nitrogen, ammonia and silicon. Only a long run found it.

**Process and DevOps**

- **Blueprints as code.** Deterministic generators, a validation gate and version control make every layout reproducible and every change reviewable.
- **Gated releases.** Each change goes through these steps:
  1. a work branch first;
  2. `main` only with the owner's approval;
  3. a backup save before every in-game change;
  4. results committed next to the code that produced them.
- **Verified master data.** In-game names differ from internal IDs, and one instruction named a machine that does not exist. Every name is checked against the export.

**Working with AI agents**

- **Separate design from execution.** Cloud threads design and validate; a session on the PC runs the game. Only data and measured numbers cross between them.
- **Treat context as a cost.** Large files are read by section or summarised by script, each thread covers one phase, and lasting facts go into project memory.
- **Keep the human on the decisions.** The owner sets the constraints and approves irreversible steps. The agents do the rest and report results with evidence.
