# Stage 2: the final assembly fed from ore, water and oil

Built and checked offline, then measured in the game. How it got here, run by run: [../plan/stage2-setup.md](../plan/stage2-setup.md) and steps 12 to 15 of the [main README](../../README.md). The run of the exported blueprint is named in [export/KPI.md](../../export/KPI.md).

The tested factory (`v2/assembly/final.txt`, sized for 1.05 robot brains /s) is kept unchanged. Its boundary sources are taken out:

- 64 infinity loaders and 34 infinity pipes at the wall;
- its own infinity-fed steam plant.

Real supply takes their place. Mining drills sit on infinite ore patches and pumpjacks on infinite crude oil. Offshore pumps provide all water. The processing machines are max tier, and three coal-fired steam plants make the power. Everything is in one blueprint.

Picture: [final_s2.png](final_s2.png). KPI table: [final_s2_kpi.md](final_s2_kpi.md). Importable string: [final_s2.txt](final_s2.txt) (`python3 ../tools/blueprint_json.py` writes `final_s2.json`).

## Rules it follows (set by the project owner)

- **Sources:** ore patches, crude oil and water are infinite variants. Ore uses `creative-mod_infinite-*` (Editor Extensions), crude oil uses `crude-oil` at 100% yield, and water comes from offshore pumps on painted water tiles.
- **Drills:** `bob-mining-drill-4`, the max tier electric drill and not an area drill, with all 8 slots holding `ee-super-speed-module`.
- **Pumpjacks:** `bob-pumpjack-3` with all 5 slots holding the same module.
- **Max tier machines:**
  - `bob-electric-chemical-mixing-furnace-2`
  - `bob-chemical-plant-4`
  - `bob-electrolyser-5`
  - `bob-oil-refinery-4`
  - `bob-distillery-5`
  - `bob-air-pump-4`
  - `bob-void-pump` for the fluid byproducts nothing uses
- **Layout:** the ore fields are near the factory but never inside it.

## Layout (north to south)

| Row | What | Size |
|---|---|---|
| Ore fields | 10 fields side by side on the top edge, 102 drills, two per belt. Copper uses 15 belts, coal 11, tin 10, iron, stone and quartz 3 each, gold and bauxite 2 each, silver and rutile 1 each. | 3 high |
| Band 1, smelting | Copper, tin, iron, silver, gold, limestone, carbon, salt, pure water | |
| Band 2, chemistry | Waterworks (9 offshore pumps, one every 2 tiles), brine, electrolysis, HCl, calcium chloride, silicon, titanium, alumina, aluminium, ferric chloride, liquid air, nitrogen, steel | |
| Band 3, oil | Oilfield (5 pumpjacks), advanced oil processing, cracking, sweetening, sulfur, acids, ammonia, nitrogen oxides, peroxide, voids | |
| Factory | The tested v2 assembly, 337 x 394, unchanged | |
| West of the factory | 3 steam plants (90 boilers and 90 turbines each, 4 offshore pumps each), fed with coal by belt from the coal field | 67 x 59 each |

Belts run south, from fields to bands to the factory, in corridors between the blocks. Hand-overs work the same way as inside the factory:

- splitter distributors checked by the splitter simulation;
- lane packers for two-item belts;
- fluid manifolds with a `bob-pump-4` per branch.

Pipe runs longer than 320 tiles get a `bob-pump-4`; the longest segment without one is 320 tiles, the game's limit.

## Numbers and checks

Sizes, counts, headroom per ore, the power estimate and the result of every offline check are in [final_s2_kpi.md](final_s2_kpi.md), written by `kpi2.py` from the blueprint, so they are not repeated here. The recipe plan is a linear program: [../extraction/lp.md](../extraction/lp.md) (38 recipes, no leftover byproduct).

Three overflows keep a standing-still factory from blocking the chemistry: void pumps behind a valve for oxygen, chlorine and hydrogen sulfide, and 21 electric incinerators for sodium hydroxide. Each incinerator burns 3.5 /s, 73.5 /s together; the most the game ever needed was 54.5 /s, with all electrolysers running. The amount to burn is `item_overflow` in [../data/design.json](../data/design.json), the speed comes from the data export.

## World setup before the import

`final_s2_setup.json` lists what must exist in the world first, in blueprint coordinates:

- 10 ore areas (infinite variant, 60,000 per tile (the infinite minimum, 20% yield; 8,000 gave 2.7% and only 6.4 /s per drill in the game), covering each drill's 5 x 5 mining area);
- 5 crude-oil spots;
- 7 water strips (1 waterworks + 6 at the plants).

After the import (the scripts in `game/` do all of this):

1. Put 8 `ee-super-speed-module` into every drill, 5 into every pumpjack and 1 into every electric incinerator. A script import does not fill module requests.
2. **Bootstrap the power.** The drills need power before the coal belts reach the boilers. Put coal into every boiler once, for example 50 each by script.

## Added against shortages in the first hour

A cold start asks more of some parts than the steady plan, because every pipe and belt fills at the same time. Three settings in [../data/design.json](../data/design.json) cover that, each found in a run:

- `extra_machines`: 3 ferric chloride machines (circuit boards waited for it), 3 water electrolysers and 1 pure water machine (oxygen: the nitric acid makers use 119/s instead of 42/s for about 65 minutes);
- `stage2_mixed_groups`: all seven silicon plate belts behind one balancer, so that no wafer machine has less spare supply than another;
- `item_overflow`: the sodium hydroxide incinerators above.

## Coal: 11 belts

The design needs 582.3 coal /s at 1.05 robot brains /s: 486 for the plants (1,807 MW plus an 8% margin) and 96 for the processing blocks. A coal belt brings 58 /s, so 10 belts (580 /s) are 0.4% short and the planner takes 11. In the game the network used about 526 /s at 1,736 MW, which 10 belts also cover: the 11th belt is margin, not a need.

## Rebuilding

From `v2/stage2`, with `../merged.json` built (see `v2/README.md`):

```
python3 gen_stage2.py --all-items ../../data/all-items.json --merged ../merged.json --tesi-path ../../agent   # blocks/ (38 processing blocks)
python3 assemble2.py        # final_s2.* (35 to 55 minutes, 25 with FLUID_CACHE set to a folder of an earlier build)
python3 kpi2.py             # final_s2_kpi.md/.json, final_s2.png
```

## Files

| File | What it does |
|---|---|
| `cells.py` | Generic machine column (side fluid trunks, rate-sized inserters) |
| `gen_stage2.py` | One processing block per recipe of the linear program, with fluid headers |
| `extract.py` | Ore field, waterworks, oilfield, fluid manifold, steam plant with offshore pumps |
| `assemble2.py` | Places the blocks and routes belts and pipes (same router as the factory). It also adds pumps, power and pole wires, prunes idle substations, runs every check and writes the outputs. |
| `kpi2.py` | KPI table and picture |
| `../handover/distlib.py` | Splitter distributor and lane packer code, shared with `gen_handover.py` |
