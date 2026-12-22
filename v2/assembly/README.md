# Final assembly (step 1 of the remaining v2 work)

Puts every tested piece together into one blueprint: the 26 blocks of slices 1a to 8, the 32 splitter distributors and 46 lane packers of `v2/handover/`, the boundary sources, the 810 MW plant and the power poles, then routes every belt and pipe between them and validates the result. Offline only; the setup in the world is [../plan/final-assembly-setup.md](../plan/final-assembly-setup.md).

**Result (2026-12-13, about 5% spare machines, line sheet sized for 1.05 /s):** factory 339 x 445 = 150,855 tiles, 29,842 entities, 1,306 machines, 576 nets all routed (545 belt, 31 fluid), 0 collisions, 0 connection errors, 0 underground pairing errors, one power network; default `--side-gap` is now 3 (with 4 one belt net crossed its own tile and the router could not resolve it). Third run (previous build) 0.947 /s.

**Earlier result (2026-12-13, after the distributor fix):** factory 311 x 442 = 137,462 tiles (plant 67 x 56 to the west), 28,719 entities, 1,244 machines, 563 nets all routed (534 belt, 29 fluid), 0 collisions, 0 connection errors, 0 underground pairing errors, one power network with every consumer covered. KPI table: [final_kpi.md](final_kpi.md). Picture: [final.png](final.png).

## Files

| File | What it is |
|---|---|
| `model.py` | Blocks with their ports (inputs enter at the top from the tile above, outputs leave at the bottom, fluid feeds at the topmost pipe) and the netlist: producer to distributor, distributor to consumer or lane packer, packer to consumer, boundary to consumer, fluid feeds (adjacent pipe tops of one fluid joined into one feed) |
| `place.py` | Places the blocks in 6 bands in dependency order (wafers, resin and cables first; robot brain last); each lane packer above the port it feeds, each distributor under its producer |
| `router.cpp` | A* belt router in C++ (compiled on first use by `v2/native.py`): states are tile and facing, moves are belt straight, turn, or an underground pair of 2 to 23 tiles; negotiated congestion (PathFinder) over surface tiles and the two underground axes |
| `assemble.py` | The main script: place, static grid, robot brain sinks, fluid routing (pipe-to-ground pairs of up to 27 tiles plus pipe corners, no contact with other fluids), belt routing (negotiated: shared tiles get dearer until nobody shares; if the last few belts only swap places for 8 iterations, everything near them is routed again at a low price, from iteration `--stall-from` on), entity output, plant, power poles (substation grid plus medium poles to join stray networks), all checks, export |
| `kpi.py` | KPI table from the outputs: footprint, machines, routed and internal belts and pipes, inserters, power estimate, line balancing per recipe, check results |
| `render.py` | Picture of the layout (PNG) |
| `final.txt` | The blueprint as an importable 0eN string. `final.json` is the same content, not in git: `python3 ../tools/blueprint_json.py` writes it |
| `game/` | Scripts that run the factory in the v2 test world ([README](game/README.md)) |
| `final_report.json` | Entity counts and every check result (validate, connect warnings, wires, power coverage, foreign feeds, pairing) |
| `final_routes.json` | Block positions and every routed belt and pipe path (input to `render.py`) |
| `final_kpi.md`, `final_kpi.json` | KPI table |

## Rebuilding

Needs `pip install -e ".[v2,render]"` from the repo root, GCC or Clang (Windows: `pip install ziglang` or MinGW-w64; see `v2/native.py`), and `v2/merged.json` (built by `v2/tools/build_merged.py`). From `v2/assembly/`:

```
python3 assemble.py --out final --channel 10 --side-gap 3 --stall-from 24   # about 13 min (balancer layout); FLUID_CACHE=<dir> reuses the pipe routing
python3 kpi.py --out final
python3 render.py final.json final_routes.json final.png 4
```

If any mandatory check (validate, connect, wires, unpowered, underground pairing, foreign feeds; for stage 2 also extraction and pumps) reports an error, the script prints each failing category, writes the candidate files to `failed/` next to the script, leaves the published `final.*` untouched and exits non-zero. Stage 2 (`v2/stage2/assemble2.py`) does the same for `final_s2.*`.

`FLUID_CACHE` (used by `assemble.py` and `v2/stage2/assemble2.py`) is created at startup if missing. Entries are `.npz` files read without pickle; their name changes when the router code, the grid or the ports change, so stale routes are not reused. Old `.pkl` files are ignored and can be deleted.

The output is deterministic (two runs give byte-identical `final.json` and `final.txt`).

## Settings and what the sweep showed

`--channel` is the free gap between bands, `--side-gap` the gap between blocks in a band. Tried: channel 20 / gap 8 gives 321 x 448 = 143,808 tiles, 12 / 4 gives 126,888, **8 / 4 gives 120,668 (chosen)**, all clean. With gap 2 one fluid net cannot be routed (nitric acid to the advanced processing unit, or ferric chloride to the circuit board); with channel 5 or 3 some belts cannot be separated. Making the band layout smaller than this needs a different placement (2D packing, leaner distributors), which is the optimisation step: the 26 blocks only cover 27,972 tiles and the hand-over modules 3,091, so most of the box is routing space.

## How the checks read

- `tesi.validate`: collisions and entity rules. The `ee-infinity-loader` "has nothing to load" messages are dropped because those loaders make their own hidden chest when built.
- `tesi.connect` (strict, at the line-sheet rates): 0 errors. The warnings (count in `final_kpi.md`) are lane packer inserters that move belt to belt by design, belt tails after the last pickup in packers and blocks, splitter-meets-splitter notes in the balancer distributors, and lane load notes. The lane load is followed belt by belt (`agent/tesi/laneflow.py`: each lane on its own, splitters divide the flow, a full belt backs up). The two notes left are one lane of the copper cable slice at 85%. Until 2026-12-22 two more notes concerned four belts of basic electronic components that carried 119 items/s per lane into a part of their distributor that passes on 100. That was unused surplus, not a limit: those 5 belts (300 /s) fed the advanced board belts, which need 256 /s, so the last machines on them stood idle (43 to 47% busy in balancers run 2). The shortage was in the other groups of the same distributor, which had only 1.0 to 1.7% spare supply and could not use that surplus. `mixed_groups` in [../data/design.json](../data/design.json) now regroups this distributor and three more so that every group has at least 4.5% spare supply ([measured](../measured/regroup/run2/run.md): 1.0007 /s, every gate passed).
- `foreign_feeds`: no routed belt end runs into a belt or block of another net. `pairing_errors`: every underground belt and pipe-to-ground pairs with the partner it was laid with.
- Power: `validate_wires` on the stored copper wires (0 errors, one network), and every electric consumer inside a pole supply area.
