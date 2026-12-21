# Fixed copies of the two intermediate products books (2026-12-11, milestone 93)

The originals are unchanged:

- `intermediate products smelting blueprint book.txt`
- `intermediate products chemicals blueprint book.txt`

The fixed copies are the same names with ` (fixed)`. They are made by `agent/phase1/bp_audit/bookfix_ic.py` from the originals, so running the script again gives the same files.

## Defects

`agent/phase1/bp_audit/lanecheck.py` found three blueprints whose output belts were filled on one lane only. It follows each output belt from the output inserters up to the first splitter. A one-lane belt carries at most half a belt (37.5 items/s on `bob-ultimate-transport-belt`), and the other half stays empty.

| Book | Blueprint | Output belts | Lanes used before |
|---|---|---|---|
| smelting | bobs copper plates-oxide | 4 (2 of copper plate, 2 of cobalt oxide) | 11 drops on the left lane of two belts, 12 drops on the right lane of the other two |
| chemicals | bobs sodium bicarbonate and ammonium chloride | 4 | 4 drops each, all on one lane |
| chemicals | bobs steel plates | 1 | 1 furnace with 1 output inserter |

`bpaudit.py` found no other defect in either book: no overlaps, every inserter picks from and drops onto something, and recipes, fluids and power check out.

## Changes

### bobs copper plates-oxide (smelting)

- I re-aimed 22 output inserters, every second one along each output belt, to the other lane of the same belt. I mirrored the drop vector across the belt centre, so each inserter keeps its machine and its belt.
- Each of the 4 output belts now carries its item on both lanes.
- The sorting splitters below the block filter by item, so changing the lane does not mix copper plate and cobalt oxide.

### bobs sodium bicarbonate and ammonium chloride (chemicals)

- I re-aimed 8 output inserters the same way. Each of the 4 output belts is now filled on both lanes.

### bobs steel plates (chemicals)

- I added a second output `fast-inserter` at (127.5, 291.5), one tile below the first. It picks from the same furnace and drops at (126.7, 291.5), the other lane of output belt x 126.
- Entities: 16 to 17.

## Check after the fix

I re-ran `bpaudit.py` and `lanecheck.py` on both fixed books.

- No issues.
- No output belt uses only one lane.
- Each book decodes back to exactly the JSON that was encoded.

## The same changes in factorio-testworld (milestone 93)

- Copper plates from oxide: I re-aimed 22 output inserters in the world (11 per furnace column, every second furnace). In the world, the copper belts are x 18 and x 21 and the cobalt oxide belts are x 19 and x 20.
- Sodium bicarbonate: I re-aimed 8 output inserters (x 117.5 and x 122.5, every second plant).
- Steel: I placed a second output `fast-inserter` at (227.5, 418.5), dropping at (226.7, 418.5).

## Not in these books: R1 (more oxide furnaces)

- The oxide block has no free row for more furnaces. Its sorting splitters sit right below both furnace columns, both in the book and in the world. More furnaces would mean rebuilding the block and its sorting area, so R1 stays a proposal.
- With the CO2 fix the soda chain now uses cobalt oxide, and 22 of the 23 furnaces run 100%. The 23rd is held only because copper plate is backed up, which means copper is in surplus at the current draw.

## How to use

Import the `(fixed)` books in game the same way as the originals. If you accept the changes, you can replace the originals with these copies.
