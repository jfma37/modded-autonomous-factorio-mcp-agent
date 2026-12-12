# Slice 3 game test: wafers and silicon powder at full rate (plan for the session on the PC)

Goal: find out whether the generated wafer slice runs at its designed rate in the real game, with real power, before slices 4 to 8 copy its patterns. Nothing here is guessed: every number below is checked against what the game reports. Chosen by Joseph in the project thread on 2026-12-12 (decision card "Test slice 3 now, build slice 4 too").

## What is tested

`v2/gen/wafer_slice_harness.txt` (JSON: `wafer_slice_harness.json`, generator `gen_wafer_harness.py`): the validated slice 3 plus a test harness. 1,041 entities, bounding box about 78 x 36 tiles, flow runs south.

| Part | Count | Notes |
|---|---|---|
| Wafer machines `bob-assembling-machine-6`, recipe `bob-silicon-wafer` | 110 | 5 pair blocks of 2 x 11; 5.6 wafers/s each at full speed |
| Powder machines, recipe `bob-silicon-powder` | 21 | 1 pair block, 11 + 10; 0.7 powder/s each |
| Fast inserters | 262 | one plate inserter and one product inserter per machine; product inserters alternate far lane / near lane (custom drop vector `[-0.8, 0]`) |
| Belts `bob-ultimate-transport-belt` | 594 | 6 plate belts (top, flow south), 12 product belts (outer sides of each pair block) |
| Poles `bob-medium-electric-pole-4` | 24 | 18 in the slice, 6 below the sinks |
| Sources | 6 | `ee-infinity-loader` (type output, both lane filters `bob-silicon-plate`) in front of each plate belt: infinite plates |
| Sinks | 12 | `mdrn-ultimate-loader` (type input, electric) into `void-chest` at the end of each product belt |

Expected (design): wafers 616 /s on 10 belts of 61.6 /s (far lane 33.6, near lane 28.0 per belt, limit 37.5 per lane), powder 14.7 /s (need 14.4), plates in 91.7 /s (15.4 per wafer plate belt, 14.7 on the powder one), machine power 62.88 MW rated (plus inserters, loaders).

## Steps

1. Check that the old test server is not running (old and v2 cannot run together; the old one was stopped and saved on 2026-12-12 00:50). Start the v2 server with `agent\tools\v2-start-server.cmd`. World `factorio-testworld-v2` is empty (0 entities). The repo was reorganised on 2026-12-12: data is in `v2\data`, generators in `v2\gen`, your scripts in `v2\measured\scripts` (scratch paths now sit next to the scripts, RCON password read from the repo root).
2. Power with the real plant: import `v2\gen\plant_feed.txt` (90 boilers, 90 turbines, 3 coal feeds by `ee-infinity-loader`, 2 infinity water pipes) as in your plant test, including the one-time coal kick per boiler from cold. Place it anywhere free; position does not matter for this test. If the plant cannot be brought up in reasonable time, fall back to an infinity accumulator and say so in the report; the rate result then still holds, the MW result does not.
3. Place the harness blueprint near it (any free area, at least 20 tiles of space around) and join the networks with poles. Import with `raise_built` (as for the wall) so the `ee-infinity-loader` hidden chests exist.
4. Fidelity: count what was built against the blueprint (1,041 entities, counts above). Check on a sample: machine recipes, loader filters on both lanes, the near-lane drop vectors of every second product inserter, sink loader type and direction, void chests. List every difference.
5. Warm up 120 game seconds, then measure ten consecutive 60 s windows:
   - finished wafers and powder per second (machines' `products_finished` in the slice area, or production statistics), total and per pair block;
   - machine status histogram per window (working, item_ingredient_shortage, full_output, no_power, other), separately for wafer and powder machines;
   - electric draw of the slice in MW (network consumption with and without the slice, or the plant's output);
   - on three product belts: items per lane passing the last tile per second (lane loads), and whether any product belt is backed up to its first machine;
   - plates drawn per second at the sources.
6. Gate (the plan's rule: every port at or above need): wafers at least 603.2 /s and powder at least 14.4 /s in every window, no machine in `no_power`. Report which machines are not at 100% and why (shortage position along the belt, lane, inserter).
7. Plain Save when done. If the gate passes, Save as `factorio-testworld-v2-slice 3 wafers` (`agent\tools\v2-save-as.cmd`). Stop the v2 server at the end (`v2-stop-server.cmd`); do not restart the old server.

## Deliverables (in the repo folder, do not commit or push)

`v2\measured\slice3\` with `results.json` (all numbers above, per window), `results.md` (short table: designed against measured, gate pass or fail, surprises) and the scripts you used. Report anything that contradicts the design (for example inserter rates, lane use, power), with the number.

## Rules

Work only inside `C:\projects\modded-bobs-automation-test`. Do not touch the old world's save, `blueprints\components\components automation blueprint book.txt` (it has an unrelated local change), or `.git`. No deletions. Never write the RCON password into any file or message.
