# Files delivered in the v2 work thread

Every file attached to the v2 work thread (2026-12-11 to 2026-12-13), in the order it was delivered. Each file is the copy as delivered, named `NN_date_name` so the folder lists in timeline order and every file opens on its own. Later edits live in the repo path in the last column, which is the current version.

The date is when the delivered copy was last written (Rome time), so a copy that was refreshed later, such as `38_..._final_kpi.md`, shows the refresh date.

| # | Date (Rome) | File | What it is | Current version |
|---|---|---|---|---|
| 01 | 2026-12-12 00:12 | [01_2026-12-12_build-plan-models-and-tokens.md](01_2026-12-12_build-plan-models-and-tokens.md) | Build table start to finish, model per phase, token cost assessment | [v2/plan/build-plan-models-and-tokens.md](../plan/build-plan-models-and-tokens.md) |
| 02 | 2026-12-12 00:11 | [02_2026-12-12_tok.py](02_2026-12-12_tok.py) | Token-saving reader: file scan, one section, blueprint summary, capped output | [v2/token-tools/tok.py](../token-tools/tok.py) |
| 03 | 2026-12-12 00:12 | [03_2026-12-12_STATE.md](03_2026-12-12_STATE.md) | Short state note that replaces reading the analysis documents at thread start | not kept in the repo (local note) |
| 04 | 2026-12-12 00:12 | [04_2026-12-12_TOKEN-RULES.md](04_2026-12-12_TOKEN-RULES.md) | Token rules for project instructions and CLAUDE.md | [v2/token-tools/TOKEN-RULES.md](../token-tools/TOKEN-RULES.md) |
| 05 | 2026-12-12 00:12 | [05_2026-12-12_settings.deny.example.json](05_2026-12-12_settings.deny.example.json) | Read deny rules for the very large files | [v2/token-tools/settings.deny.example.json](../token-tools/settings.deny.example.json) |
| 06 | 2026-12-12 02:21 | [06_2026-12-12_new-testworld-foundation.md](06_2026-12-12_new-testworld-foundation.md) | v2 test world: step table and decisions | [v2/plan/new-testworld-foundation.md](../plan/new-testworld-foundation.md) |
| 07 | 2026-12-12 01:32 | [07_2026-12-12_linesheet-v2.md](07_2026-12-12_linesheet-v2.md) | Line sheet: machines per recipe at 1.0 /s | [v2/data/linesheet-v2.md](../data/linesheet-v2.md) |
| 08 | 2026-12-12 00:23 | [08_2026-12-12_registry-v2.json](08_2026-12-12_registry-v2.json) | Chain registry: recipes, machines, boundary items | [v2/data/registry-v2.json](../data/registry-v2.json) |
| 09 | 2026-12-12 01:32 | [09_2026-12-12_linesheet.py](09_2026-12-12_linesheet.py) | Line sheet generator | [v2/tools/linesheet.py](../tools/linesheet.py) |
| 10 | 2026-12-12 01:32 | [10_2026-12-12_budget-v2.md](10_2026-12-12_budget-v2.md) | Port budget: belts and inserters per machine port | [v2/data/budget-v2.md](../data/budget-v2.md) |
| 11 | 2026-12-12 01:32 | [11_2026-12-12_budget.py](11_2026-12-12_budget.py) | Port budget generator | [v2/tools/budget.py](../tools/budget.py) |
| 12 | 2026-12-12 01:31 | [12_2026-12-12_connect.py](12_2026-12-12_connect.py) | Connectivity validator (belts, pipes, inserters, power, rates) | [agent/tesi/connect.py](../../agent/tesi/connect.py) |
| 13 | 2026-12-12 00:30 | [13_2026-12-12_test_connect.py](13_2026-12-12_test_connect.py) | Validator unit tests | [agent/tests/test_connect.py](../../agent/tests/test_connect.py) |
| 14 | 2026-12-12 00:30 | [14_2026-12-12_validator-README.md](14_2026-12-12_validator-README.md) | Validator usage notes | [agent/docs/connect-validator.md](../../agent/docs/connect-validator.md) |
| 15 | 2026-12-12 00:33 | [15_2026-12-12_cable_slice_kpi.md](15_2026-12-12_cable_slice_kpi.md) | Slice 1a (tinned copper cable) KPI table | [v2/gen/cable_slice_kpi.md](../gen/cable_slice_kpi.md) |
| 16 | 2026-12-12 00:33 | [16_2026-12-12_gen_cable_slice.py](16_2026-12-12_gen_cable_slice.py) | Slice 1a generator | [v2/gen/gen_cable_slice.py](../gen/gen_cable_slice.py) |
| 17 | 2026-12-12 01:31 | [17_2026-12-12_cable_slice_slice.txt](17_2026-12-12_cable_slice_slice.txt) | Slice 1a importable blueprint string | [v2/gen/cable_slice_slice.txt](../gen/cable_slice_slice.txt) |
| 18 | 2026-12-12 00:39 | [18_2026-12-12_slice1_kpi.md](18_2026-12-12_slice1_kpi.md) | Slice 1 (1a + 1b) KPI table | [v2/gen/slice1_kpi.md](../gen/slice1_kpi.md) |
| 19 | 2026-12-12 01:31 | [19_2026-12-12_cable_slice_1b.txt](19_2026-12-12_cable_slice_1b.txt) | Slice 1b (plain and gilded cable) blueprint string | [v2/gen/cable_slice_1b.txt](../gen/cable_slice_1b.txt) |
| 20 | 2026-12-12 02:07 | [20_2026-12-12_floorplan-and-wall-v2.md](20_2026-12-12_floorplan-and-wall-v2.md) | Floorplan and boundary wall, first version | [v2/plan/floorplan-and-wall-v2.md](../plan/floorplan-and-wall-v2.md) |
| 21 | 2026-12-12 01:22 | [21_2026-12-12_floorplan-v2.png](21_2026-12-12_floorplan-v2.png) | Floorplan picture, first version | [v2/floorplan/floorplan-v2.png](../floorplan/floorplan-v2.png) |
| 22 | 2026-12-12 01:27 | [22_2026-12-12_floorplan-v2-explained.png](22_2026-12-12_floorplan-v2-explained.png) | Floorplan explained, picture | [v2/floorplan/floorplan-v2-explained.png](../floorplan/floorplan-v2-explained.png) |
| 23 | 2026-12-12 02:06 | [23_2026-12-12_floorplan-v2-explained.html](23_2026-12-12_floorplan-v2-explained.html) | Floorplan explained, page | [v2/floorplan/floorplan-v2-explained.html](../floorplan/floorplan-v2-explained.html) |
| 24 | 2026-12-12 02:21 | [24_2026-12-12_floorplan-reconciled-v3.md](24_2026-12-12_floorplan-reconciled-v3.md) | Floorplan v3 with real block sizes and measured pipe lines | [v2/plan/floorplan-reconciled-v3.md](../plan/floorplan-reconciled-v3.md) |
| 25 | 2026-12-12 02:20 | [25_2026-12-12_floorplan-v3-explained.png](25_2026-12-12_floorplan-v3-explained.png) | Floorplan v3 explained, picture | [v2/floorplan/floorplan-v3-explained.png](../floorplan/floorplan-v3-explained.png) |
| 26 | 2026-12-12 02:15 | [26_2026-12-12_solder_slice_kpi.md](26_2026-12-12_solder_slice_kpi.md) | Slice 2 (solder) KPI table | [v2/gen/solder_slice_kpi.md](../gen/solder_slice_kpi.md) |
| 27 | 2026-12-12 02:13 | [27_2026-12-12_solder_slice.txt](27_2026-12-12_solder_slice.txt) | Slice 2 blueprint string | [v2/gen/solder_slice.txt](../gen/solder_slice.txt) |
| 28 | 2026-12-12 02:22 | [28_2026-12-12_wafer_slice_kpi.md](28_2026-12-12_wafer_slice_kpi.md) | Slice 3 (silicon wafers) KPI table | [v2/gen/wafer_slice_kpi.md](../gen/wafer_slice_kpi.md) |
| 29 | 2026-12-12 02:19 | [29_2026-12-12_wafer_slice.txt](29_2026-12-12_wafer_slice.txt) | Slice 3 blueprint string | [v2/gen/wafer_slice.txt](../gen/wafer_slice.txt) |
| 30 | 2026-12-12 02:41 | [30_2026-12-12_v2-README.md](30_2026-12-12_v2-README.md) | v2 index after the repo tidy-up | [v2/README.md](../README.md) |
| 31 | 2026-12-12 03:02 | [31_2026-12-12_slice4_kpi.md](31_2026-12-12_slice4_kpi.md) | Slice 4 (resin, wood, plastic, glass, nitride, carbon) KPI table | [v2/gen/slice4_kpi.md](../gen/slice4_kpi.md) |
| 32 | 2026-12-12 13:27 | [32_2026-12-12_slices-game-test.md](32_2026-12-12_slices-game-test.md) | Game test plan for all slices | [v2/plan/slices-game-test.md](../plan/slices-game-test.md) |
| 33 | 2026-12-12 13:27 | [33_2026-12-12_handover-plan.md](33_2026-12-12_handover-plan.md) | Hand-overs: splitter distributors and lane packers | [v2/handover/handover-plan.md](../handover/handover-plan.md) |
| 34 | 2026-12-12 13:27 | [34_2026-12-12_slice5_kpi.md](34_2026-12-12_slice5_kpi.md) | Slice 5 (components) KPI table | [v2/gen/slice5_kpi.md](../gen/slice5_kpi.md) |
| 35 | 2026-12-12 13:27 | [35_2026-12-12_slice6_kpi.md](35_2026-12-12_slice6_kpi.md) | Slice 6 (boards) KPI table | [v2/gen/slice6_kpi.md](../gen/slice6_kpi.md) |
| 36 | 2026-12-12 13:27 | [36_2026-12-12_slice7_kpi.md](36_2026-12-12_slice7_kpi.md) | Slice 7 (circuits, processing units) KPI table | [v2/gen/slice7_kpi.md](../gen/slice7_kpi.md) |
| 37 | 2026-12-12 13:27 | [37_2026-12-12_slice8_kpi.md](37_2026-12-12_slice8_kpi.md) | Slice 8 (robot brain, module case) KPI table | [v2/gen/slice8_kpi.md](../gen/slice8_kpi.md) |
| 38 | 2026-12-13 11:52 | [38_2026-12-13_final_kpi.md](38_2026-12-13_final_kpi.md) | Final assembly KPI table (copy updated with the 5% spare machines build) | [v2/assembly/final_kpi.md](../assembly/final_kpi.md) |
| 39 | 2026-12-13 11:52 | [39_2026-12-13_final.png](39_2026-12-13_final.png) | Final assembly picture | [v2/assembly/final.png](../assembly/final.png) |
| 40 | 2026-12-13 11:52 | [40_2026-12-13_final.txt](40_2026-12-13_final.txt) | Final assembly importable blueprint string | [v2/assembly/final.txt](../assembly/final.txt) |
| 41 | 2026-12-13 11:52 | [41_2026-12-13_final-assembly-setup.md](41_2026-12-13_final-assembly-setup.md) | World setup and production run procedure | [v2/plan/final-assembly-setup.md](../plan/final-assembly-setup.md) |
| - | 2026-12-13 | | Distributor fix (link): [commit 3934f23](https://github.com/jfma37/modded-autonomous-factorio-mcp-agent/commit/3934f23) | |
| 42 | 2026-12-13 01:42 | [42_2026-12-13_extraction-sizing.md](42_2026-12-13_extraction-sizing.md) | Stage 2 sizing from raw resources | [v2/extraction/size.md](../extraction/size.md) |
| 43 | 2026-12-13 12:00 | [43_2026-12-13_plan.md](43_2026-12-13_plan.md) | Stage 2 layout plan | [v2/extraction/plan.md](../extraction/plan.md) |
| 44 | 2026-12-13 12:00 | [44_2026-12-13_lp.md](44_2026-12-13_lp.md) | Stage 2 recipe plan by linear program | [v2/extraction/lp.md](../extraction/lp.md) |
| 45 | 2026-12-13 13:27 | [45_2026-12-13_final_s2.png](45_2026-12-13_final_s2.png) | Factory with stage 2 extraction, picture | [v2/stage2/final_s2.png](../stage2/final_s2.png) |
| 46 | 2026-12-13 13:27 | [46_2026-12-13_final_s2_kpi.md](46_2026-12-13_final_s2_kpi.md) | Factory with stage 2 extraction, KPI table | [v2/stage2/final_s2_kpi.md](../stage2/final_s2_kpi.md) |
| 47 | 2026-12-13 13:27 | [47_2026-12-13_stage2-README.md](47_2026-12-13_stage2-README.md) | Stage 2 overview, setup and checks | [v2/stage2/README.md](../stage2/README.md) |
| 48 | 2026-12-13 14:20 | [48_2026-12-13_final_s2.png](48_2026-12-13_final_s2.png) | Factory with stage 2, picture redrawn with the factory's own routed belts and pipes in colour | [v2/stage2/final_s2.png](../stage2/final_s2.png) |
| 49 | 2026-12-13 17:39 | [49_2026-12-13_final-run5-layout.png](49_2026-12-13_final-run5-layout.png) | Factory layout with mirrored lane packers, the build that made 1.000 /s in run 5 | [v2/assembly/final.png](../assembly/final.png) |
| 50 | 2026-12-13 18:00 | [50_2026-12-13_final_s2.png](50_2026-12-13_final_s2.png) | Factory with stage 2, rebuilt on the run 5 factory | [v2/stage2/final_s2.png](../stage2/final_s2.png) |
| 51 | 2026-12-17 21:50 | [51_2026-12-17_final_s2-legend.png](51_2026-12-17_final_s2-legend.png) | Factory with stage 2, picture with a legend column on the left (areas, colours, processes) | [v2/stage2/final_s2.png](../stage2/final_s2.png) |
| 52 | 2026-12-18 | [52_2026-12-18_gap-1.0-vs-1.05.md](52_2026-12-18_gap-1.0-vs-1.05.md) | Why the factory delivers about 1.0 /s and not 1.05 /s: offline analysis and test plan | [v2/plan/gap-1.0-vs-1.05.md](../plan/gap-1.0-vs-1.05.md) |
| 53 | 2026-12-18 | [53_2026-12-18_export-README.md](53_2026-12-18_export-README.md) | Export package: deliverables, validation result, import steps | [export/README.md](../../export/README.md) |
| 54 | 2026-12-18 | [54_2026-12-18_export-KPI.md](54_2026-12-18_export-KPI.md) | Export KPI table (throughput, machines, tiles squared, belts, pipes, inserters) | [export/KPI.md](../../export/KPI.md) |
