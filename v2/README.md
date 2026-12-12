# v2: a new test world designed from scratch for 1.0 robot brain 4/s
<!-- The v2 section of the main README.md is generated from this file: after editing it run `python v2/tools/sync_readme.py` from the repo root. -->

The first world (milestones 1 to 93) copies the project owner's blueprints and reaches 0.22/s for one module. v2 asks a different question: what is the best layout for 1.0/s when the factory is designed from the recipe table, with plates, wafer inputs and fluids supplied at a boundary wall, and judged on footprint, belt and pipe length, power and idle machines? It runs in its own world, `factorio-testworld-v2`, which never touches the first one. Everything is designed and validated offline first; nothing has been imported into the game yet.

Step table and decisions: [plan/new-testworld-foundation.md](plan/new-testworld-foundation.md). Current layout and numbers: [plan/floorplan-reconciled-v3.md](plan/floorplan-reconciled-v3.md).

## Where it stands

| Step | State |
|---|---|
| Chain at 1.0/s from the registry | 1,237 machines (913 electronics machine 3, 156 assembling machine 6, 110 mixing furnaces, 58 chemical plants), 6,568 machine tiles, 464 MW machine power, 19 boundary items. [data/](data/) |
| Line sheet and port budget | Done: machines per recipe, belts and inserters per port. [data/linesheet-v2.md](data/linesheet-v2.md), [data/budget-v2.md](data/budget-v2.md) |
| Connectivity validator | Done: [agent/tesi/connect.py](../agent/tesi/connect.py), [docs](../agent/docs/connect-validator.md) |
| In-game measurements (inserters, loaders, power plant, pipes) | Done on the PC, factual results in [measured/](measured/) |
| Floorplan and boundary wall | Done offline: 18 blocks in 3 columns, wall in an inner gap, about 61,000 tiles (range 57,800 to 82,100 depending on how much space the unbuilt blocks need). Wall: 35 item belts and 12 fluid lines. [floorplan/](floorplan/), [gen/wall_v3.txt](gen/wall_v3.txt) |
| Build slices, generated and validated (0 errors) | 1a tinned copper cable, 1b plain and gilded cable, 2 solder, 3 silicon powder and wafers (**tested in the game: 615 wafers /s, [results](measured/slice3/results.md)**), 4 resin, synthetic wood, plastic, glass, silicon nitride, carbon (155 machines with pipes). [gen/](gen/) |
| Build slices still to do | 5 components (310); 6 boards (353); 7 circuits and units (89); 8 robot brain and module case (8) |
| New world, import, 2 game hour run, optimisation, export | Started: the v2 world exists and slice 3 was imported and measured next to the real power plant; the full import, 2 game hour run, optimisation and export are not started |

## Folders

| Folder | What is in it |
|---|---|
| `data/` | Registry, line sheet and port budget for the chain (JSON and readable tables) |
| `tools/` | `build_merged.py` (item export to the prototype table the generators read), `linesheet.py`, `budget.py`, `add_wires.py` (adds the copper pole wires to a finished blueprint; a script import does not connect poles) |
| `plan/` | Step table, floorplan write-ups (v3 is current, `floorplan-blocks-v2.md` is the first estimate, `floorplan-and-wall-v2.md` is the strip floorplan from the measuring session), token plan |
| `floorplan/` | Block floorplan search (`floorplan.py`), strip construction (`strips.py`), block areas (`areas.py`), pictures and tables |
| `gen/` | Blueprint generators and their outputs: build slices (`gen_*_slice*.py`), boundary wall (`gen_wall.py`), power plant feed (`gen_plant.py`), each with a `.txt` importable string, `.json`, validation report and KPI file |
| `measured/` | Measurements taken in the game (inserter and loader rates, power plant, pipe tests), the scripts that took them, and the strip floorplan of the measuring session |
| `token-tools/` | Small tools and rules to keep the cost of long sessions down |

## Rebuilding

From the repo root, with Python 3 and the repo's `data/all-items.json`:

```
python v2/tools/build_merged.py data/all-items.json v2/merged.json      # not committed
cd v2/tools
python linesheet.py ../data/registry-v2.json ../merged.json --out ../data/linesheet-v2
python budget.py ../data/linesheet-v2.json ../data/registry-v2.json ../merged.json --out ../data/budget-v2
cd ../gen
python gen_wafer_slice.py --all-items ../../data/all-items.json --merged ../merged.json --tesi-path ../../agent --out wafer_slice
```

The other generators take the same arguments (their usage line is at the top of each file). The floorplan rebuild commands are in [plan/floorplan-reconciled-v3.md](plan/floorplan-reconciled-v3.md). All generated files in `data/`, `floorplan/` and `gen/` were rebuilt from this layout and came out identical (the `params` field of the data files records the command line; `flows.py` now sorts its items so repeated runs agree).

Notes: `floorplan/floorplan-v2-explained.html` is a frozen picture of the first estimate; `render_explained.py --tag v3` produces the current one and writes the PNG through Playwright. `measured/scripts/` write their scratch files next to themselves and read the RCON password from the repo root, which is not committed.
