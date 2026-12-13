# New test world: foundations and step table (nothing is built)

Reading used: a fresh Editor Extensions test world ("factorio-testworld-v2"), the factory designed from scratch by me for 1.0 robot brain 4/s, as in the project instructions (boundary-supplied plates and fluids, KPIs for footprint, belts, power, idle time). The old world stays untouched as the baseline. If you meant the full chain from ore in the new world, that is the optional stage 2 below.

## 1. What the numbers say before any design

From the planner solution (optimized-1per-s.json) and registry-bob-robot-brain-4.json, ground truth, no guessed names.

| Quantity at 1.0/s | Value | Note |
|---|---|---|
| Machines in the chain | 1,237 = 913 bob-electronics-machine-3 + 156 bob-assembling-machine-6 + 110 bob-electric-chemical-mixing-furnace-2 + 58 bob-chemical-plant-4 | 108 wafers, 27 resin-wood, 21 silicon powder on the 3x3 assembler; furnaces: solder alloy 40, silicon nitride 27, carbon 23, glass 20 (the planner's 69 carbon furnaces also fed upstream); plants: plastic 32, synthetic wood 26 |
| Machine tiles alone (lower bound) | 3,652 + 1,404 + 990 + 522 = 6,568 tiles | footprint with belts and gaps will be 2 to 3 times this |
| Machine power | 329 + 75 + 33 + 28 = 464 MW | before inserters; old world measured 523 MW avg per 0.2/s module for the whole chain incl. upstream |
| Biggest rows | integrated electronics 84, electronic components 109, basic components 91, circuit boards 80+80, copper cable 84, wafers 108 | these decide the shape of the layout |
| Boundary items | 19 items/fluids (wafer removed, see below), e.g. copper plate 822/s, tin plate 540/s, petroleum gas 2,172/s, chlorine 1,086/s, heavy oil 889/s, sulfuric 520/s | an Ultimate belt carries 75/s, so copper alone is 11 belts |

Decided by Joseph (2026-12-12): the six recipes the two allowed machines cannot craft (glass, silicon nitride, solder alloy, carbon, plastic, synthetic wood) are built in the factory with the highest-tier verified machine of each category: bob-electric-chemical-mixing-furnace-2 (speed 4, 3x3, 300 kW, categories smelting + bob-mixing-furnace + bob-chemical-furnace) and bob-chemical-plant-4 (speed 3.5, 3x3, 480 kW, chemistry). Checked against all-items.json: no faster machine has these categories; bob-electronics-machine-3 and bob-assembling-machine-6 are also the top tier of theirs. Wafers (Joseph, 2026-12-12): made by assemblers at the ratio needed. Recipe verified in all-items.json: 1 silicon plate gives 8 wafers in 5 s, so 603.2 wafers/s = 75.4 crafts/s = 108 bob-assembling-machine-6 at speed 3.5. The boundary item becomes silicon plate: 75.4/s for wafers + 14.4/s for powder = 89.8/s (1.2 Ultimate belts) instead of 603 wafers/s (8 belts). Power is metered in MW (Joseph). The new world is separate and does not replace factorio-testworld (Joseph). No modules or beacons are assumed (all four machines have 6 module slots; a module rule would change every count).

## 2. Lessons from the old world that become design rules

1. Size by inserters, not just machines. Fast inserters capped the old module (a tinned machine needs 24 cable/s, one inserter gave about 17). Rule: every machine port gets a computed items/s per inserter type (express, bulk, long variants, stack bonus), and the validator rejects ports below need.
2. Output on both lanes, but one item per lane on shared belts (silver/glass stalled otherwise).
3. Splitter balancing, no lane merges, no chained undergrounds (your layout rules from milestone 90).
4. Drain and sink settings checked numerically (the oxygen drain at level 50 = 5000% silently stopped the factory).
5. Run 2 game hours before declaring a rate, with a 10% margin target.
6. Count the real cost: the old build took about three days of sessions and about 20,000 entities placed by script per area, so every layout step must be generated, not drawn.

## 3. Foundation architecture (what I would set up first)

- World: clean copy of the factorio-test scenario, saved as `factorio-testworld-v2`, empty, flat, no ore. The old world is never opened by the new work.
- Boundary wall on the west edge: one labelled port per boundary item (Ultimate belt fed by infinity chests, pipes by infinity pipes), supply always above need so only the factory can limit the rate. Output on the east edge into a void chest, counted by the measure tool.
- Power for the thesis KPI: infinity substations plus a metered consumption read (MW per machine type) so MW/unit is measured in the production stats, not guessed. Real coal power is a later option, not needed for the optimization.
- Layout style: one flow from west to east in dependency order (cable, components, boards, circuits, processing units, robot brain). Each stage is a column of machine rows between two belts, so one machine row feeds from both sides and outputs on both lanes. Adjustable inserter vectors (up to 3 tiles plus lane offsets) are used to feed a neighbouring belt without extra splitters. This is the freedom the old blueprint copies did not use.
- Generator, not drawings: a Python layout generator writes the blueprint JSON from the recipe table. The same file is read by the validator, then exported as the 0e string. Nothing is placed by hand.

## 4. Step table

| # | Step | Output | Gate before the next step | Model | Tools |
|---|---|---|---|---|---|
| 1 | Confirm scope and boundary | all decided: scope, six recipes, wafers made, MW metering, separate world | closed 2026-12-12 | Opus or Fable | decision cards |
| 2 | Re-extract the registry (DONE 2026-12-12) | v2/data/registry-v2.json with exact boundary list, the 4 machine types allowed for their categories, recipes with `categories`, sizes | every name found in all-items.json, zero guessed ids | Haiku runs, Sonnet checks | extract_registry.py |
| 3 | Line-balancing sheet (DONE 2026-12-12, v2/data/linesheet-v2.md) | per recipe: machines exact and rounded, items/s per belt, saturation %, inserter need per port | totals match the planner (1,237 machines) | Sonnet | solve_lines.py |
| 4 | Port and belt budget | belts per item (75/s each), splitter taps, inserter type per port | no port below need | Sonnet | new script |
| 5 | Validator upgrade (DONE 2026-12-12, agent/tesi/connect.py, agent/tools/run_check.py, agent/tests/test_connect.py) | checks bounding boxes, belt/pipe/inserter connections, inserter throughput, lane rule | tests on the old milestone-93 blueprints pass and flag the known defects | Sonnet | agent/tesi/validate.py, pytest |
| 6 | Layout generator, first slice | stage 1 only: copper cable and tinned cable rows at 1.0/s | validator 0 errors offline | Opus or Fable designs, Sonnet codes | generator script |
| 7 | New world and bridge (world created and emptied 2026-12-12; wall and plant blueprints designed offline, see v2/plan/floorplan-reconciled-v3.md) | factorio-testworld-v2 created, tesi-bridge mod loaded, boundary wall and output counter placed | smoke test passes on the empty world | Haiku runs | testworld.py smoke |
| 8 | Place and measure slice 1 | slice 1 in the world, 10 minutes warm-up, measured rate against need | each port at or above need, idle time reported | Haiku polls | measure tool |
| 9 | Slices 2 to N in dependency order | one stage at a time: components, boards, circuits, units, robot brain | each slice measured alone before the next is added | Sonnet per slice, Opus or Fable on a failure | generator, validator |
| 10 | Whole-chain run | 2 game hours at 1.0/s, status histogram | 1.0/s with 10% margin, zero idle machines above threshold | Haiku polls, Opus or Fable diagnoses | measure, status |
| 11 | Optimize | compact the layout: shorter belts, fewer tiles, fewer machines idle; compare KPIs to the first run | KPI table beats the first run, validator still 0 errors | Opus or Fable | generator, KPI script |
| 12 | Export | validated .json, importable 0e blueprint string, KPI table (throughput, machines, tiles², belt and inserter counts, MW/unit) | validator 0 errors on the final file | Sonnet | validate, blueprint.py |
| 13 (optional) | Stage 2: upstream from ore | smelting, chemicals and extraction feeding the wall | each boundary item measured at the wall | Sonnet | reuse the upstream blueprints |

Milestones follow your rule: each completed slice gets one Save as and one commit to main.

## 5. How I would begin, concretely

1. Step 1 is closed: every decision is made, so work starts at the registry re-extraction.
2. Re-run the registry extraction and the line-balancing sheet. Both are offline, cheap, and give the exact machine and belt counts every later step depends on.
3. Extend the validator and test it against the milestone-93 blueprints. This catches the old defect classes before a single entity is placed in the new world.
4. Only then create `factorio-testworld-v2` and place the boundary wall.

## 6. Risks

- Server speed with 1,237 machines plus belts (about 30,000 to 60,000 entities for the chain alone).
- Inserter throughput may force more machines or more belts than the planner assumes; the line-balancing sheet shows this before building.
- The new world is separate: factorio-testworld is never opened, saved or changed by this work. The old rule (one world) is amended by Joseph to allow v2 next to it. Both must not run on the same server port at once.

## 7. Step 6 slices (machines from linesheet-v2, sum 1,237)

| Slice | Content | Machines | Status |
|---|---|---|---|
| 1a | tinned copper cable + the copper cable that feeds it | 90 built (36 tinned, 54 cable), 9 runs x 2 cells, 2,400 tiles | done, validated; re-laid 2026-12-12 from 6 x 3 cells (output lanes 96% to 64%); **game test passed 2026-12-12** ([results](../measured/slices/results.md)) |
| 1b | remaining plain copper cable (28) + gilded cable (3, with 5 cable machines) | 36, 1,248 tiles | done, validated; gilded output split over 2 belts 2026-12-12; plain cable lanes at 85% kept as a test point; **game test passed 2026-12-12** |
| 2 | solder (31) and solder alloy furnaces (40) | 72 built (40 furnaces, 32 solder) | done, validated; **game test passed 2026-12-12** |
| 3 | silicon powder (21) and silicon wafers (108) | 131 built (110 wafer, 21 powder) | done, validated, **game test passed 2026-12-12**: wafers 615 /s (need 603.2), powder 14.70 /s, 1,041 of 1,041 entities imported; [results](../measured/slice3/results.md) |
| 4 | resin-wood (27), synthetic wood (26), plastic (32), glass (20), silicon nitride (27), carbon (23) | 155 built (6 blocks, 3,212 tiles) | done, validated (0 errors, fluid feed check + 8 seeded pipe defects caught); `gen/gen_slice4.py`, KPI `gen/slice4_kpi.md`; **game test passed 2026-12-12** |
| 5 | basic electronic components (91), electronic components (109), integrated electronics (84), processing electronics (26) | 310 built, 4 blocks, 6,132 tiles | done 2026-12-12, validated (0 errors, 0 warnings); `gen/gen_slices.py`, KPI `gen/slice5_kpi.md`; **game test passed 2026-12-12** |
| 6 | boards: wooden 7, phenolic 4, fibreglass 4, basic 26, circuit 80, superior 40, multi-layer 23, cp-electronic 26, cp-advanced 80, cp-processing 40, cp-advanced-processing 23 | 353 built, 11 blocks, 7,162 tiles | done 2026-12-12, validated (0 errors, 0 warnings); KPI `gen/slice6_kpi.md`; **game test passed 2026-12-12** |
| 7 | electronic circuit (13), advanced circuit (48), processing unit (20), advanced processing unit (8) | 89 built, 4 blocks, 1,676 tiles | done 2026-12-12, validated (0 errors, 0 warnings); KPI `gen/slice7_kpi.md`; **game test passed 2026-12-12** |
| 8 | robot brain 4 (5) and module case (3) | 8 built, 2 blocks, 146 tiles | done 2026-12-12, validated (0 errors, 0 warnings); KPI `gen/slice8_kpi.md`; **game test passed 2026-12-12**; final assembly (placing the blocks together) not started |

Slice 1a number check: 36 tinned x 24/s peak = 864/s against 822.4/s need.

Hand-overs between slices (2026-12-12, `v2/handover/`, table `handover-plan.md`): 32 intermediate items, each with a splitter distributor module from its producer belts to its consumer belts (max-flow checked, all feasible, 582 splitters, 2,401 tiles), and 46 two-item input belts (one item per lane, as Joseph's milestone 90 rule asks: no side-loads) built by 13 kinds of inserter lane packers (159 fast inserters). Where they sit in the factory is final assembly. Game tests of all slices: [slices-game-test.md](slices-game-test.md), results [../measured/slices/results.md](../measured/slices/results.md): all 33 recipes at or above need in all ten windows, robot brain 4 at 1.00 /s; all 26 packed lanes pass (packer 5 first looked 10.8% short, but that was the test sink: one `mdrn-ultimate-loader` + void chest takes only 56 to 59 /s from a belt; split to two sinks, packer 5 as designed gave 30.73 /s on both lanes, [pack5_variants3.md](../measured/slices/pack5_variants3.md)); pipe lines carry 4,800 /s up to 320 tiles per axis, a `bob-pump-4` resets the limit.

Final assembly (2026-12-12, `v2/assembly/`, Joseph agreed the order: final assembly, setup, whole-chain run, export, optimisation, stage 2): every block, distributor and lane packer placed in 6 bands, 534 belt nets and 29 fluid nets routed by an A* router with negotiated congestion, boundary sources on the factory edge, the 810 MW plant to the west, substation grid. Factory 311 x 442 = 137,462 tiles after the distributor fix (first build 311 x 388), 28,719 entities, 0 collisions, 0 connection errors, one power network, about 534 MW (from the measured slice test). KPI table [../assembly/final_kpi.md](../assembly/final_kpi.md). The band layout leaves most of the box as routing space (blocks cover 27,972 tiles): compaction is the optimisation step. First whole-chain run 2026-12-13: 0.696 /s; the resin distributor passed the max-flow check but not the game, because splitters cannot steer items. All distributors are now checked by a splitter simulation (`v2/handover/splitsim.py`) and rebuilt: second run 0.923 /s, limited by lane packer 7, whose fast inserters reach only about 8.5 /s belt to belt in the factory; packers re-rated at 7.5 /s per fast inserter, third run pending. Procedure: [final-assembly-setup.md](final-assembly-setup.md).
