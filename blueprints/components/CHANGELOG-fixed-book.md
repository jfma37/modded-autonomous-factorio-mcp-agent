# Component book: fixed copy

`components automation blueprint book (fixed).txt` is a corrected copy of `components automation blueprint book.txt`. The original file is not changed. Machine counts, recipes, positions and belt layouts are the same; only the defects below are fixed.

The audit script is `agent/phase1/bp_audit/bpaudit.py`; `bookfix.py` writes the fixed copy and checks it again.

It checks each of the 26 blueprints for:

- inserters that pick up from, or drop onto, an empty tile;
- products dropped onto a belt that other machines take their inputs from (the product clogs that belt);
- machines with no recipe, or with no input or no output inserter;
- output belts whose output inserters all drop on one lane (one lane carries at most 37.5/s);
- side-loads.

## Defects found in the original

| Defect | Count |
|---|---|
| output belt filled on one lane only | 52 |
| product dropped onto an input belt of other machines | 2 |
| side-load | 2 |
| pickup on nothing | 1 |

After the fixes the audit finds 0 defects in all 26 blueprints.

## Changes, blueprint by blueprint


### tesi bobs copper wires

- 10 output inserters now drop on the other lane of their output belt, so every output belt is filled on both lanes

### tesi bobs tinned copper wires

- 4 output inserters now drop on the other lane of their output belt, so every output belt is filled on both lanes

### tesi bobs solder

- 4 output inserters now drop on the other lane of their output belt, so every output belt is filled on both lanes

### tesi bobs basic electronic components

- 11 output inserters now drop on the other lane of their output belt, so every output belt is filled on both lanes

### tesi bobs transistors

- 12 output inserters now drop on the other lane of their output belt, so every output belt is filled on both lanes

### tesi bobs integrated electronics

- 10 output inserters now drop on the other lane of their output belt, so every output belt is filled on both lanes

### tesi bobs cpus

- 3 output inserters now drop on the other lane of their output belt, so every output belt is filled on both lanes

### tesi bobs advanced circuit substrate

- 12 output inserters now drop on the other lane of their output belt, so every output belt is filled on both lanes

### tesi bobs processing substrate

- 6 output inserters now drop on the other lane of their output belt, so every output belt is filled on both lanes

### tesi bobs advanced processing substrate

- 2 output inserters now drop on the other lane of their output belt, so every output belt is filled on both lanes

### tesi bobs electronic circuit board

- added the missing belt at (160.5,43.5) facing east: the top BEC input row had a gap, so the 3rd and 4th machines of the top row got no basic electronic components
- 4 output inserters now drop on the other lane of their output belt, so every output belt is filled on both lanes

### tesi bobs advanced circuit board

- 8 output inserters now drop on the other lane of their output belt, so every output belt is filled on both lanes

### tesi bobs processing board

- 4 output inserters now drop on the other lane of their output belt, so every output belt is filled on both lanes

### tesi bobs advanced processing board

- output inserter at (241.5,46.5): drop [1.19921875, -3.203125] -> [1.19921875, -3.80078125], onto the output row 42 instead of the input belt row 43
- output inserter at (247.5,46.5): drop [1.19921875, -3.203125] -> [1.19921875, -3.80078125], onto the output row 42 instead of a one-tile stub that side-loaded the output row
- removed the stub belt at (248.5,43.5)
- output inserter at (241.5,57.5): drop [1.19921875, -3.203125] -> [1.19921875, -3.80078125], onto the output row 53 instead of the input belt row 54
- output inserter at (247.5,57.5): drop [1.19921875, -3.203125] -> [1.19921875, -3.80078125], onto the output row 53 instead of a one-tile stub that side-loaded the output row
- removed the stub belt at (248.5,54.5)

### tesi bobs basic circuit

- 4 output inserters now drop on the other lane of their output belt, so every output belt is filled on both lanes

### tesi bobs electronic circuit

- 2 output inserters now drop on the other lane of their output belt, so every output belt is filled on both lanes

### tesi bobs advanced circuit

- 6 output inserters now drop on the other lane of their output belt, so every output belt is filled on both lanes

### tesi bobs processing unit

- 2 output inserters now drop on the other lane of their output belt, so every output belt is filled on both lanes

### tesi bobs advanced processing unit

- 2 output inserters now drop on the other lane of their output belt, so every output belt is filled on both lanes

### tesi bobs silicon wafer

- 14 output inserters now drop on the other lane of their output belt, so every output belt is filled on both lanes

## The same defects in factorio-testworld

- Electronic circuit board belt gap: in the world, the routing (milestone 82) laid the belt row through the gap, so it was already fixed.
- Advanced processing board drops: the middle machine of each row was re-aimed in milestone 89 (fix A). The one-tile stubs of the third machine were removed on 2026-12-11, and that machine now drops straight onto its output row (milestone 91).
- One-lane output belts: the world output inserters were re-aimed to both lanes in milestone 87.

## Milestone 93 (2026-12-11): the lines with one output inserter

`bookfix.py` now also runs two steps from `bookfix_ic.py`:

- It groups drops per output belt up to the first splitter, not by the final belt end.
- It gives every line fed by a single output inserter a second one on the other lane.

`lanecheck.py` on the fixed book: no output belt uses only one lane.

| Blueprint | Change |
|---|---|
| tesi bobs gilded copper wires | a second output fast inserter at (180.5,-56.5) dropping on the other lane, and one belt tile at (180.5,-57.5) in front of the line's first tile, so the drop lands on the line |
| tesi bobs wooden board | the second of the two output inserters drops on the other lane |
| tesi bobs phenolic board | a second output fast inserter at (167.5,1.5) and one belt tile at (167.5,0.5) |
| tesi bobs fibreglass | a second output fast inserter at (177.5,1.5) and one belt tile at (177.5,0.5) |
| tesi bobs module case | a second output fast inserter at (253.5,85.5) and one belt tile at (253.5,84.5) |
| robot brain 4 0-2s | a second output fast inserter at (344.5,235.5) and one belt tile at (345.5,235.5) |

In factorio-testworld I made the same change for gilded wires, phenolic, fibreglass and module case (`agent/phase1/ratio_audit/pL4.py`: 4 inserters and 4 belt tiles). In the world the wooden boards and robot brain 4 already have two machines dropping on both lanes.

## How to use

Import `components automation blueprint book (fixed).txt` in game the same way as the original. If you accept the changes, you can replace the original with this copy.
