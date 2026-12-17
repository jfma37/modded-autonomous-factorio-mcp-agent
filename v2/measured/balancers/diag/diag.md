# Where the balancer factory stops (read only probes after the 2 hour run, `flows.py`, `solder_dist.py`)

Run: 0.9765 /s (gate 0.995), lowest 10-window block 0.9417. 17 recipes below 99.5% of need.

## Chain, from the robot brain upstream

1. Robot brain 4 (0.9768): item shortage 18.8% of samples; its APU input belt (Q) is empty 85.8% of samples (0.02 items per tile, 1.88 /s of 2.1).
2. Advanced processing unit (0.9765): short of **cp-advanced-processing-board** (belt to pack14: 17.07 /s of 18.9 sized, 0.98 items per tile, i.e. starved).
3. cp-advanced-processing-board (0.9655, item shortage 8.8%, full output 0.7%): the only one of its six inputs with starved belts is **solder** (pack10 Q belts, 1.0 / 1.2 / 0.9 / 0.7 items per tile per lane, delivered 17.5 / 17.4 / 16.5 / 16.5 /s against 18.9 sized = 18.0 at 1.0 /s). Multi-layer board, basic electronic components, electronic components, integrated electronics and processing electronics belts are full (4.0 per tile) at the packers.
4. Gilded copper cable and processing electronics sit at exactly the same 0.9655 and have output blocked 26.7% and 9.7%: they only follow the board, they are not the cause.
5. **Solder distributor** (`dist:bob-solder`, 24 x 6 tiles at (106, 118)): input 301.6 /s (need 309 at 1.0 /s, 324 sized), output 294.9 /s. Its 8 input belts from the solder makers are full on at least one lane (out32, out47, out15/16 at 4.0 items per tile, delivering 28.6 to 35.4 of 38.2 sized) and the makers show full output 7.3%, while the 4 pack10 output belts are starved. So the makers could make more but cannot get the solder through the distributor to pack10.
6. Inside the distributor lane L is the congested one: splitter inputs on lane L at fill 3.0 flowing about 15 /s (for example (11,1), (18,1), (22,1), (9,3)) while lane R of the same splitters flows 20 /s at fill 1.5. The same pattern as run 4 (lane balance), not a machine shortage. Which splitter is the narrowest was not isolated; raw per-splitter lane flows are in `solder_dist.json`.

Other distributors (flows.json, all 32): none delivers its sized demand; the two with the lowest delivered ratio are advanced-circuit and gilded cable (0.89 of sized), but their consumer belts are full except the cases listed in run.md (23 outputs empty in more than 1% of samples; worst: circuit-board to pack3 (97.9% empty), APU to pack15 (85.8%), silicon powder (74.7%)).

## Not the cause
Power (521 MW mean, 505 to 530), fluids (0 dry machines at minute 5), boundary supply (0 of 70 loaders with an empty belt), machine count (every recipe has at least 5% spare machines; 11 machines never worked: 3 electronic components, 1 each solder, solder alloy, silicon wafer, resin wood, plastic bar, superior board, integrated electronics, phenolic board).

## Files
`flows.json` (432 belt-end probes, items per second per lane against the net demand), `solder_dist.json`.
