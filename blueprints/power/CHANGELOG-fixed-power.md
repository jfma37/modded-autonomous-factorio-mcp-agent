# Fixed copy of "810MW steam turbines" (2026-12-11)

Joseph's original, `810MW steam turbines.txt`, is unchanged. The fixed copy is `810MW steam turbines (fixed).txt`. It is made by `agent/phase1/power/fixpower.py`.

## The defect

The original has 90 `bob-boiler-5` and 90 `bob-steam-turbine-3`, but no inserters and no belts. The boilers burn solid fuel, so none of them could run. The two boiler columns of each pair face each other across a 1-tile gap, which is too narrow for a belt with an inserter on each side.

## Changes

1. **Gaps widened.** Each gap is now 3 tiles: an inserter, a belt and an inserter. Everything east of each gap moved east by 2, 1 and 2 tiles, so the plant is 67 x 54 tiles instead of 62 x 53.
2. **Coal feed.**
   - 3 coal belts (`bob-ultimate-transport-belt`), one up each gap, enter at the bottom under the pipe rows on an underground belt.
   - 90 `fast-inserter`, one per boiler.
   - Each belt feeds 30 boilers: 67.5 coal/s at 810 MW, which is 90% of a belt.
3. **Pipes.**
   - 10 pipes were added where the top and bottom pipe rows cross the wider gaps.
   - The six steam underground pipe pairs on rows 572 and 618 would have become 12 tiles long, but the maximum is 11. Each one is split into two pairs inside the gap row.
4. **Water inlets.** Two pipes on the top water row, at the top left and the top right, each give 2,700 water/s at full load.
5. **Substations.**
   - The two middle substations that stood in the middle gap moved into the corridors.
   - The top and bottom middle substations moved off the coal belt column.
   - All 12 substations are on one network.
   - Every inserter is within a supply area.

## Checks

- **Script.** The script checks for tile collisions, that every inserter picks from a belt and drops into a boiler, and that every inserter has power.
- **Audit.** `bpaudit.py` finds 0 issues.

## In game (milestone 92)

- **Placement.** The plant is placed north of the coal array (x -636..-570, y -397..-344).
  - **Coal:** the three unused coal collector belts.
  - **Water:** one painted water block with 12 offshore pumps.
- **Result.** All 90 boilers and 90 turbines work, giving 543 MW.
