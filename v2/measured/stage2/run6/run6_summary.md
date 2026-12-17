# Run 6 summary (2026-12-17, final_s2.txt md5 bd110c7c, 6 of 12 lane packers mirrored)
Mean 0.9867 /s (120 windows, warm-up 11 min), lowest window 0.900, lowest 10-block 0.943. First 20 windows 1.025 (start buffers), then flat 0.977 (windows 31-120 about 0.974-0.978). MW mean 1713, peak 1752.
Gate FAILED: mean (0.9867 < 0.995), 10-block (0.943 < 0.98), recipes (41 below 0.995). Passed: no_power (0 windows), power < 2430 MW.
Iron: factory feeds 542/543 are backed up at the boundary (tile x=118.5: both lanes 4.0 items/tile = full, whole run); upstream tile 117.5,853.5 lane1 4.6 / lane2 1.6 (542), 117.5,852.5 lane1 1.7 / lane2 4.7 (543). 4 iron packer belts in the sulfuric acid block: 0.00-0.02 items/tile (empty, drawn at once). Iron furnaces: 108, output-blocked 5.75 % overall, all in the two columns x=370 and x=376 (17.3 %, last 4 furnaces of each column 100 / 98 / 71 / 38 %); iron-plate crafts 127.18 of 127.97 (0.9938).
Alumina: 62.83 of 64 crafts/s (0.982), 8 % full_output, NaOH sink 59.95 /s; both NaOH belts about 205 items on the block belts all run (not short).
Valves: oxygen opened from window 16 (voided up to 35 /s, header 0.80), chlorine from window 57 (voided 68 /s, header 0.80).
Brain assemblers: 17.8 % item shortage; probe at end (120 samples x 6): bob-solder under recipe amount in 349/720, APU in 266/720 (inventory snapshots, not hard shortage).
Saves: factorio-testworld-v2-before-run-6, factorio-testworld-v2-stage2-run6 (end of the 2 h), backup-2026-12-17-before-run-6.zip (old live save = end of run 5).
