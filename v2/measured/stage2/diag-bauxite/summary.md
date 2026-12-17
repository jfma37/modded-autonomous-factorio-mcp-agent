# Stage 2 run 4 save: where bauxite is lost (read-only diagnostic, 2026-12-17)

Save `factorio-testworld-v2-stage2-run4` (copy; originals byte-identical, backup in `saves/backup-2026-12-17-diag-bauxite/`). Crude top-up on, 5 game min warm-up at 60 UPS, then 3 x 60 s windows with a per-tick meter. Server killed, nothing saved.

Result: the bauxite is not lost on the way. The two drills deliver only 29.4-29.9 items/s each (58.3-60.3 total, need 64). Everything downstream runs free and carries exactly that.

| point | items/s (3 windows) |
|---|---|
| drill belt (231.5, 8.5), lane 1 / lane 2 | 29.4 / 30.8, 29.6 / 29.6, 28.9 / 29.4 |
| splitter outputs 230.5 and 231.5 (y 14.5) | 30.05 + 30.05, 29.7 + 29.6, 29.1 + 29.1 |
| trunk middle (229.5 y 117.5; 235.5 y 110.5) | 29.95 / 29.97, 29.85 / 29.85, 29.2 / 29.2 |
| trunk head before packer (230.5 y 233.5; 235.5 y 232.5) | 29.7 / 29.7, 29.9 / 29.9, 29.2 / 29.2 |
| alumina input belt 228.5 (y 237.5) and 233.5 (y 237.5), bauxite lane | 29.7 / 29.7, 30.0 / 30.0, 29.2 / 29.3 |
| belt heads 228.5 y 240.5 / 229.5 y 241.5 | 28.1 / 27.7, 28.4 / 27.8, 27.7 / 27.3 |
| alumina crafts/s (34 machines) | 59.4, 59.9, 59.1 (need 64) |

Lane loads: free flow everywhere (about 1.55 items per tile per lane on the trunks, 3.1 on the shared drill belt, bauxite lane at the block 3.1 at the head). Only the dead-end tile behind each packer is 4.0 (full), as expected. No back-up along the 220-tile trunks. Bauxite lane at the block thins from 3.1 per tile at the head to 0.3-0.8 per tile in the last 20 tiles because 12 machines per column are at 2.00 crafts/s and the last 5 per column starve (crafts/s at y 280.5 / 283.5 / 286.5 / 289.5: 1.85 / 1.28 / 0.52 / 0.14, the same on the east column). NaOH lane is full everywhere (about 3.9 per tile).

Packers: 8 inserters (2 per lane per belt) work 41-69% of the time and wait for space 31-59% (the lane is a moving 79%-full lane, they need gaps); waiting for source items under 1%. They are not the limit: items in = items out. (Per-inserter items/s from my counter are wrong, it only counted the last item of a swing; the flow counts by item id are the reliable numbers.)

Choke: the two bauxite drills. Each is "waiting_for_space_in_destination" 12-13% of ticks and delivers 29.4-29.9/s on its lane, while the belt in front of it and after is not backed up. Control test in the throwaway world copy (not saved): two more `bob-mining-drill-4` with the same 8 `ee-super-speed-module`, mirrored on fresh infinite bauxite ore, facing each other onto a fresh ultimate belt whose end was emptied every tick: 29.4 and 29.5 items/s, blocked 11.8% / 11.7%. Real drills in the same window: 29.85 / 29.77, 12.8% / 12.5%. So the limit is the drill dropping onto a belt lane, not anything downstream (the drill is nominally 168 x 0.2 yield = 33.6/s). Two drills can give at most about 59-60/s; 64/s needs more drills (or drills that each get their own belt/lane spread) at the bauxite field, not a change at the distributor, packers or trunks.

HCl (3 header segments, fill 1.00 / 0.85 / 0.98, flat over the 3 windows): 42 producers make 129-130 crafts/s (3,250 /s), 37 calcium chloride machines use 114-115.5 crafts/s (2,890 /s) and 10 ferric chloride use 12.1 crafts/s (363 /s): made = used. Producers are output-full 11-12% of ticks, calcium chloride and ferric chloride machines are also output-full 11-13% (their own products back up), HCl shortage under 0.6%. HCl is not limiting anything, it is oversupplied; it does not touch alumina.

Files: `window_1-3.json` (raw), `ab_test.json`, `belts_raw.json`, `analysis_output.txt` (all tables), `scripts/` (meter, run and analysis).
