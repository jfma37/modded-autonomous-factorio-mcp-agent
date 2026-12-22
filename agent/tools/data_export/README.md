# Data export: the game's prototypes to `data/`

| Script | Makes |
|---|---|
| `dump_bobs.py` | `data/all-items.json` and `data/all-items-index.json`: every prototype the pinned mods add or change, plus unchanged vanilla ones |
| `diff_data.py` | a comparison of two exports: what changed among the entities, recipes and items the two blueprints use |
| `extract_registry.py` | a small registry for one target item (recipes, machines, boundary flows) |

Both use only the Python standard library. Versions they are used with: Factorio 2.1.25 and the mods in [`data/modpack/`](../../../data/modpack/README.md).

Close Factorio and check the mod folder first, then dump from the isolated game copy (run from the repo root; on Linux the binary is `factorio-test/bin/x64/factorio`):

```
python agent/tools/modpack.py check
python agent/tools/data_export/dump_bobs.py --factorio factorio-test/bin/x64/factorio.exe --mods factorio-test/mods --script-output factorio-test/script-output --include-vanilla --out data/all-items.json
```

`--script-output` must be the folder the copy writes to (its `config-path.cfg` decides; it may be `factorio-test/client-data/script-output`). Space Age is switched off in a temporary copy of the mod folder.

## The committed export

`data/all-items.json` was dumped on 2026-12-22 with the mods and startup settings pinned in `data/modpack/`. The one before it had used the mods' default settings. `diff_data.py` compared the two: 4,864 prototypes before, 4,856 after, and among everything the two blueprints use (109 entities and recipes, 157 items and fluids) one machine differs.

| Used prototype | Default settings | Pinned settings | Setting (Flare Stack mod) |
|---|---|---|---|
| `electric-incinerator`, crafting speed | 2 | **1** | `flare-stack-item-rate` = 1 |
| `electric-incinerator`, its item and recipe | visible | hidden | `flare-stack-disable-incinerators` = true |

What that changes:

- **Stage 2 incinerators.** The 21 incinerators for surplus sodium hydroxide burn 73.5 /s together, not the 147 /s written in the design of 2026-12-18. The game runs had already shown it: 54.5 /s with 73% of them working is 3.5 /s each. That is still enough, because 54.5 /s is the highest minute measured with every electrolyser running. `assemble2.py` now takes the speed from this export and the amount from `item_overflow` in `v2/data/design.json`; the result is again 21.
- **Hidden** means that the incinerator does not appear in the crafting menus with these settings. The import scripts build it anyway; to craft one by hand, switch `flare-stack-disable-incinerators` off.
- **Everything else.** The line sheet, port budget, recipe plan, slice generators, hand-overs and Stage 2 blocks come out identical with either export, and so do all checks of both blueprints.

```
python agent/tools/data_export/extract_registry.py --dump data-raw-dump.json --target bob-robot-brain-4 --rate 1.0 --out registry.json
```

`data-raw-dump.json` is what `factorio --dump-data` writes into `script-output/`. `--help` lists the options (boundary items, allowed machines, fluid expansion).
