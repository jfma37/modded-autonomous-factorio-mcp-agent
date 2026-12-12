# Slice 3 game test: wafers and silicon powder at full rate

Measured in the real game (v2 world, 2026-12-12), real plant (90 boilers, 90 turbines), harness `v2/gen/wafer_slice_harness.txt` imported with `raise_built`. Warm-up 120 game s, then ten consecutive 60 s windows (about 144 samples each, sampled roughly every 25 ticks of real time). Data: `results.json`, raw samples `raw_samples.json`, scripts in this folder.

## Gate: PASS (every window, no machine in no_power)

| Window | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Wafers /s | 615.20 | 615.47 | 615.20 | 615.20 | 612.80 | 615.20 | 615.33 | 615.33 | 615.20 | 615.47 |
| Powder /s | 14.70 | 14.70 | 14.70 | 14.70 | 14.66 | 14.70 | 14.70 | 14.70 | 14.70 | 14.70 |

(Window 5 lasted 60.3 s and caught 4 crafts fewer. Machine counters and the force production statistics gave identical numbers.)

## Designed against measured

| Item | Design | Measured (mean of 10 windows) |
|---|---|---|
| Wafers | 616.0 /s | 615.0 /s (gate 603.2) |
| Powder | 14.7 /s | 14.70 /s (gate 14.4) |
| Plates drawn | 91.7 /s | 91.6 /s (76.9 wafer + 14.7 powder) |
| Wafer machines at 100% | 110 | 109 (one at 87.5%, see below) |
| Powder machines at 100% | 21 | 21 |
| Machine power | 62.88 MW rated | 64.91 MW (= 62.88 + 2.1 MW drain of 131 machines, 16 kW each) |
| Loaders (12 sinks) | not designed | 2.54 MW |
| Fast inserters | not designed | 2.03 MW (includes the 90 plant inserters) |
| Total electric load | n/a | 69.48 MW (plant output 69.48 MW, nothing else on the network) |
| Fidelity | 1,041 entities | 1,041 built, 0 differences (plus 6 hidden `ee-infinity-loader-chest` and 131 `assembler-lamp` that the mods add) |

Per pair block (wafers /s): 122.4, 123.2, 123.2, 123.2, 123.2 (design 123.2 each); powder block 14.7.

## Contradicts the design

1. **One wafer machine runs at 87.5%.** At blueprint (9.5, 31.5): block 0, east machine, the last (downstream-most) machine on belt x = 12.5. Product inserter at (11.5, 31.5) drops on the far lane (drop x 12.70). Over the run: working 1264, full_output 156 (10.8%), item_ingredient_shortage 22 samples. Rate 4.9 /s instead of 5.6 /s, so block 0 gives 122.4 instead of 123.2 /s (-0.7 /s overall). Cause: the far lane of a product belt is designed at 33.6 /s, which is 89.6% of the 37.5 /s lane limit. At the last drop position that lane is nearly compressed (instantaneous reads show 4 of 4 items on the tile), so the inserter often waits for a gap (status `waiting_for_space_in_destination`). The same position works on the other nine wafer belts in this run, so it is marginal, not systematic; with a different phase any last machine on a far lane could be the one. 603.2 gate still has 12 /s of margin.
2. **Blueprint carries no wires.** After the import the 24 slice poles stood in 21 separate electric networks (supply areas of medium poles do not connect networks). Imported by script (`build_blueprint`), the poles are not auto-wired. I connected them with a script (`link3.lua`, 21 wires, nearest-pole-in-reach) and one wire to a plant substation. In a normal player placement the game auto-wires on build; for any import through the bridge, wires must be made explicitly.
3. **Machine MW above rated:** 64.91 MW against 62.88 rated, the difference is the drain (131 x 16 kW = 2.1 MW). The design number is the working draw only.

## Lane loads (product belts, last tile)

Estimated from the average item count on the last belt tile times belt speed (0.15625 tiles/tick = 9.375 tiles/s); limit 37.5 /s per lane. The second column is the design.

| Belt (bp x) | Lane 1 /s | Lane 2 /s | Design far / near |
|---|---|---|---|
| 0.5 (block 0 west) | 27.7 | 32.8 | 33.6 / 28.0 |
| 12.5 (block 0 east, carries the 87.5% machine) | 32.4 | 28.1 | 33.6 / 28.0 |
| 25.5 (block 1 east) | 33.2 | 28.9 | 33.6 / 28.0 |
| powder 65.5 | 3.1 | 4.3 | ~7.3 total each |

All 12 belts are in `results.json` per window. The wafer belts carry 60.6 to 62.1 /s in total (design 61.6, estimate within 1%). No product belt is backed up: the first tile of every product belt holds 0 items in every sample, and each wafer belt holds about 110 items on 33 tiles (a full lane would hold 264).

## Plant

Coal in the 90 boilers stayed at 790 to 1,020 items in total during the run (each boiler 7 to 17), refilled by the plant's own inserters; no script top-up was needed after the one initial coal kick (50 coal per boiler, 4,500 in total). Load 69.5 MW of the 810 MW the plant can give.

## Not measured

- Plate belts were fed by infinite sources, so the plate-side shortage is not tested against a real supply; the plate draw is derived from crafts (1 plate per craft), not from a counter at the source.
- Lane loads are sample estimates, not exact passing counts (the sinks destroy items; a counter would need a modded sink).
