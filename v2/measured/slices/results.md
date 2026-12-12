# Game test of slices 1a, 1b, 2, 4, 5, 6, 7, 8 and the lane packers (2026-12-12)

Plan: [../../plan/slices-game-test.md](../../plan/slices-game-test.md). Real game (v2 world, 2.1.25), real plant. Warm-up 180 game s (the harnesses had already been running for several minutes), then ten consecutive 60 s windows, 1,157 samples, game speed 1.

## Result

- **All 33 slice recipes pass** (mean over ten windows at or above need, no window below 98%). No machine in `no_power`, no machine short of fluid.
- **Lane packers: 25 of 26 packed lanes pass.** Packer 5, electronic-components lane: 25.14 /s against 28.17 (-10.8%). **Fail.**
- Fidelity: 16,352 entities in nine harnesses, 0 differences, 0 missing pole wires (`fidelity.json`). The mods add hidden loader chests and assembler lamps.

## Slices

| Slice | Recipe | Machines | Need crafts/s | Full speed | Measured mean | Lowest window | Gate |
|---|---|---|---|---|---|---|---|
| 1a | tinned copper cable | 36 | 274.13 | 288 | 288.00 | 288.00 | pass |
| 1a | copper cable | 54 | 414.12 | 432 | 432.00 | 432.00 | pass |
| 1b | gilded copper cable | 3 | 24.0 | 24 | 24.00 | 24.00 | pass |
| 1b | copper cable | 33 | 253.08 | 264 | 260.02 | 259.90 | pass |
| 2 | solder | 32 | 61.8 | 64 | 62.01 | 61.92 | pass |
| 2 | solder alloy | 40 | 22.47 | 22.86 | 22.54 | 22.46 | pass |
| 4 | glass | 20 | 25.0 | 25 | 25.00 | 25.00 | pass |
| 4 | resin from wood | 27 | 93.8 | 94.5 | 94.50 | 94.50 | pass |
| 4 | silicon nitride | 27 | 14.4 | 14.4 | 14.40 | 14.40 | pass |
| 4 | synthetic wood | 26 | 88.9 | 91 | 91.00 | 91.00 | pass |
| 4 | carbon | 23 | 45.4 | 46 | 46.00 | 46.00 | pass |
| 4 | plastic | 32 | 108.6 | 112 | 112.00 | 112.00 | pass |
| 5 | basic electronic components | 91 | 90.8 | 91 | 91.00 | 91.00 | pass |
| 5 | electronic components | 109 | 124.0 | 124.57 | 124.57 | 124.57 | pass |
| 5 | integrated electronics | 84 | 67.2 | 67.2 | 67.20 | 67.20 | pass |
| 5 | processing electronics | 26 | 14.4 | 14.86 | 14.86 | 14.86 | pass |
| 6 | basic circuit board | 26 | 104 | 104 | 104.00 | 104.00 | pass |
| 6 | circuit board | 80 | 64 | 64 | 64.00 | 64.00 | pass |
| 6 | fibreglass board | 4 | 25 | 32 | 32.00 | 32.00 | pass |
| 6 | multi-layer board | 23 | 18 | 18.4 | 18.40 | 18.40 | pass |
| 6 | phenolic board | 4 | 32 | 32 | 32.00 | 32.00 | pass |
| 6 | superior board | 40 | 32 | 32 | 32.00 | 32.00 | pass |
| 6 | wooden board | 7 | 52 | 56 | 56.00 | 56.00 | pass |
| 6 | advanced circuit board (cp) | 80 | 64 | 64 | 64.00 | 64.00 | pass |
| 6 | advanced processing board (cp) | 23 | 18 | 18.4 | 18.40 | 18.40 | pass |
| 6 | electronic circuit board (cp) | 26 | 104 | 104 | 104.00 | 104.00 | pass |
| 6 | processing board (cp) | 40 | 32 | 32 | 32.00 | 32.00 | pass |
| 7 | advanced circuit | 48 | 32 | 32 | 32.00 | 32.00 | pass |
| 7 | advanced processing unit | 8 | 2.0 | 2.13 | 2.13 | 2.13 | pass |
| 7 | electronic circuit | 13 | 104 | 104 | 104.00 | 104.00 | pass |
| 7 | processing unit | 20 | 8 | 8 | 8.00 | 8.00 | pass |
| 8 | module case | 3 | 1.0 | 1.2 | 1.20 | 1.20 | pass |
| 8 | **robot brain 4** | 5 | 1.0 | 1.0 | **1.00** | 1.00 | pass |

The blocks with no spare machine all ran at exactly full speed. The split-lane input belts of slices 5 to 8 delivered both items to every machine, and the electronics machines with fluid never lacked it.

## Machines below 100% (30, all in slices 1b and 2; the gates still pass)

Positions are blueprint coordinates. Inserter and lane details per machine: `results.json`, `machines_below_100`.

| Slice | Machines | Rate | Why (status samples) |
|---|---|---|---|
| 1b copper cable | 2, at (1,16) and (1,22) | 75% | output blocked about 16% of samples, copper plate missing about 8% |
| 2 solder | 16, rows y = 12 and y = 19 | 90 to 96% | waiting for solder alloy. The solder machines at full speed want more alloy (about 256 /s, from the 64 crafts/s) than the furnaces can make (251 /s), so this is mostly designed spare |
| 2 solder alloy | 12, rows y = 1.5 and y = 29.5 | 95% | output blocked about 4% of samples, some tin plate missing |

Contradiction to note: the solder alloy furnaces lose a little to blocked output although alloy demand is above their output, so the alloy does not spread evenly over the solder machines. Slice 2 passes with only 0.2 to 0.4% above need.

## Lane packers

| Packer | P lane: design / measured | Q lane: design / measured |
|---|---|---|
| 1 | 5.62 / 10.25 | 5.62 / 10.25 |
| 2 | 8 / 10.25 | 8 / 10.25 |
| 3 | 8 / 10.25 | 16 / 20.49 |
| 4 | 24 / 30.73 | 16 / 20.49 |
| 5 | 28.17 / 30.73 | **28.17 / 25.14** |
| 6 | 4.70 / 10.25 | 18.78 / 20.49 |
| 7 | 18.78 / 20.49 | 9.39 / 10.25 |
| 8 | 23.48 / 30.73 | 23.48 / 25.14 |
| 9 | 3.91 / 10.25 | 15.65 / 20.49 |
| 10 | 12.52 / 20.49 | 6.26 / 10.25 |
| 11 | 16 / 20.49 | 16 / 20.49 |
| 12 | 18 / 20.49 | 20 / 27.94 |
| 13 | 2 / 10.25 | 2 / 10.25 |

Counted exactly with a pulse-read belt tile and an adding combinator per packer (removed after the test).

- One fast inserter, belt to belt: **10.25 /s** when nothing is in its way (design assumed 9.92).
- **A third inserter on the Q lane is slower**: the lane totals are 25.14 /s (electronic components, 8.38 per inserter) and 27.94 /s (gold plate, 9.31), against 30.73 on the P side. In packers 5 and 8 that third inserter waited for space on the destination belt in 56 to 59 of 100 samples (others 18 to 29), see `pack_probe.json`. Why the Q side differs from the P side is not established.
- Packer 8 passes with 7% to spare; packer 5 needs a change (for example a fourth Q inserter or a different split), not yet designed or tested.

**Update after three follow-up rounds (same day): packer 5 passes as built.** The short Q lane came from the test sink, not the packer. One `mdrn-ultimate-loader` into a `void-chest` took only 56 to 59 /s from a packed belt, east lane first, so the west (Q) lane backed up. With the belt split to two sinks, packer 5 (3 + 3 fast inserters) gave 30.73 /s on both lanes (gate 28.17). A fourth inserter per side did not help with one sink (P 35.85, Q 23.42) and was dropped. Details: `pack5_retest.md`, `pack5_variants.md`, `pack5_variants2.md`, `pack5_variants3.md`.

## Power

| | MW |
|---|---|
| Total on the plant | 555.7 (max 557.9) |
| Slice 3 harness, measured before the new ones were connected | 69.5 |
| So the nine new harnesses | about 486 (plan estimate: about 450) |
| All electronics machines | 341.0 |
| All other machines (assembler 6, mixing furnaces, chemical plants) | 141.0 |
| All inserters | 48.4 |
| Sink loaders (test only) | 25.2 |

The 810 MW plant carried it; coal in the 90 boilers stayed between 761 and 1,109.

## Wires (step 2)

Both import ways (`build_blueprint` + revive with raise events, and the bridge `import_blueprint`) restored the stored wires: one network, 5 wires on slice 8, hidden loader chests present. All nine harnesses came in as one network each. No script wiring is needed inside a blueprint; only the link from a harness to the plant was made by script (chain of substations).

## Part C: pipe length limit

Infinity pipe, then E tiles of pipe, `bob-pump-4`, empty tank (`partc.json`, `partc_L.json`, `partc_pumps.json`).

- Lines up to 319 tiles (320 with the infinity pipe) carry the pump's full 4,800 /s. At 320 tiles (321) and more: **0**.
- Plain pipes and copper-tungsten pipe-to-ground chains cut off at the same tile length (34 fluid boxes are enough to fail). The limit is **length in tiles, not number of pipe pieces**.
- It is **per axis**: an L of 319 + 319 pipes (bounding box 320 x 320) still carries 4,800 /s.
- A pipe over the limit says "overextended". With one `bob-pump-4` in the middle, all six dead lines carried 4,800 /s again. Owner's rule for layouts: add a 4800/s pump when a pipe says overextended.

This replaces the earlier guess that "about 400 fluid boxes" was the cutoff. The pump kept the status `working` while moving nothing.

## Notes on how the run differed from the plan

- The v2 server was already running with a player connected; it was used as it was and **left running**.
- One substation of the power chain first landed inside the lane-packer harness; it was moved before the fidelity check and the measurement (0 differences there).
- Test lines of Part C stay in the world south of the harnesses (y 700 and below). The slice 3 harness was left powered.

## Files

`results.json` (per window, per recipe and lane, status histograms), `fidelity.json`, `wires.json`, `raw_samples.jsonl.gz`, `measure.log`; scripts: `common.py`, `rc.py` (reads the RCON password from the repo root file), `wire_test.py`, `power.py` then `link_rest.py`, `fidelity.py`, `lane_counters.py`, `measure.py`, `analyse.py`, `slow_probe.py`, `pack_probe.py`, `partc*.py`. Packer 5 follow-up: `pack5_retest.*`, `pack5_variants.*`, `pack5_variants2.*`, `pack5_variants3.*` (json, md, py each), `pack5_lane_diag.py`; their harnesses are in `v2/handover/` (`pack5_harness`, `pack5_variants*_harness`, made by `pack_variants.py`).
