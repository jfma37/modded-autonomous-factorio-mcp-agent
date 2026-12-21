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

The committed `data/all-items.json` was made before `dump_bobs.py` copied `mod-settings.dat`, so it was dumped with the mods' default startup settings.

```
python agent/tools/data_export/extract_registry.py --dump data-raw-dump.json --target bob-robot-brain-4 --rate 1.0 --out registry.json
```

`data-raw-dump.json` is what `factorio --dump-data` writes into `script-output/`. `--help` lists the options (boundary items, allowed machines, fluid expansion).
