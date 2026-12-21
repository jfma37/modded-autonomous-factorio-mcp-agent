# Stage 2: the final assembly fed from ore, water and oil

Offline result, 2026-12-13, revised 2026-12-14 after the first game test (see `../plan/stage2-setup.md`): ore amount 60,000 instead of 8,000, offshore pumps one per 2 tiles (the pump is 1.2 wide), the locked sulfur and sulfuric-acid recipes enabled by script, coal belts pre-filled at the start.

The tested factory (`v2/assembly/final.json`, built for 1.05 robot brains /s, the build that made 1.000 /s in the fifth run) is kept unchanged. Its boundary sources are taken out:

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
| Ore fields | 10 fields side by side on the top edge, 78 drills. Copper uses 12 belts, tin and coal 8 each, iron, stone, quartz and gold 2 each, silver, bauxite and rutile 1 each. | 553 x 3 |
| Band 1, smelting | Copper, tin, iron, silver, gold, limestone, carbon, salt, pure water | |
| Band 2, chemistry | Waterworks (9 offshore pumps, one every 2 tiles), brine, electrolysis, HCl, calcium chloride, silicon, titanium, alumina, aluminium, ferric chloride, liquid air, nitrogen, steel | |
| Band 3, oil | Oilfield (5 pumpjacks), advanced oil processing, cracking, sweetening, sulfur, acids, ammonia, nitrogen oxides, peroxide, voids | |
| Factory | The tested v2 assembly, 337 x 443, unchanged | |
| West of the factory | 3 steam plants (90 boilers and 90 turbines each, 4 offshore pumps each), fed with coal by belt from the coal field | 67 x 59 each |

Belts run south, from fields to bands to the factory, in corridors between the blocks. Hand-overs work the same way as inside the factory:

- splitter distributors checked by the splitter simulation;
- lane packers for two-item belts;
- fluid manifolds with a `bob-pump-4` per branch.

Pipe runs longer than 320 tiles get a `bob-pump-4`. There are 24 in routed pipes, and the longest segment is 319 tiles.

## Numbers

These come from `final_s2_kpi.md`.

| | |
|---|---|
| Footprint | 553 x 900 = 497,700 tiles (the factory alone is 150,855) |
| Entities | 64,961 (34,776 outside the factory) |
| Stage 2 machines | 1,993 processing machines, 78 drills, 5 pumpjacks, 21 offshore pumps |
| Routed between blocks | 283 belts (6,879 tiles) and 93 pipes (2,824 pieces) |
| Power, estimate | About 1,870 MW. The factory takes 525 MW (measured in the fifth run) and stage 2 about 1,345 MW. Capacity is 3 x 810 MW, so each plant runs at about 623 MW. |
| Recipe plan | Linear program: [../extraction/lp.md](../extraction/lp.md) (38 recipes, no leftover byproduct) |

## Checks (all pass)

- Collisions: 0.
- Connections (`connect.py`, strict, with rates): 0 errors and 524 warnings. The warnings are the same kinds as in the factory, plus packers and dead-end belt stubs.
- Routed belts fed only by their own net: 0 errors.
- Underground pairing: 0 errors.
- Pole wires: 0 errors.
- Unpowered consumers: 0.
- Extraction:
  - every drill drops onto a belt;
  - every pumpjack and offshore pump outputs into a pipe.

## World setup before the import

`final_s2_setup.json` lists what must exist in the world first, in blueprint coordinates:

- 10 ore areas (infinite variant, 60,000 per tile (the infinite minimum, 20% yield; 8,000 gave 2.7% and only 6.4 /s per drill in the game), covering each drill's 5 x 5 mining area);
- 5 crude-oil spots;
- 7 water strips (1 waterworks + 6 at the plants).

After the import:

1. Put 8 `ee-super-speed-module` into every drill and 5 into every pumpjack. A script import does not fill module requests.
2. **Bootstrap the power.** The drills need power before the coal belts reach the boilers. Put coal into every boiler once, for example 50 each by script.

## Open points for the game test

1. **Drill output.** Measured since: the two drills of a belt deliver 58 /s together (`v2/data/design.json`), not the 75 /s belt limit, because the drop onto the belt is the limit.
2. **Coal to the plants.** About 202 coal /s per plant at full load. They need about 613 MW each, so less in practice.
3. **Long pipe runs.** Flow at the far end of each fluid branch, compared with the need.

## Rebuilding

From `v2/stage2`, with `../merged.json` built (see `v2/README.md`):

```
python3 gen_stage2.py --all-items ../../data/all-items.json --merged ../merged.json --tesi-path ../../agent   # blocks/ (38 processing blocks)
python3 assemble2.py        # final_s2.* (about 1 minute; compiles the router and splitter simulation on first use)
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
