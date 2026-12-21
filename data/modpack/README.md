# Pinned mod stack

Factorio **2.1.25** (no Space Age) with the 75 mods listed with version and SHA-1 in `manifest.json`, plus this repo's `agent/mod/tesi-bridge`.

| File | What it is |
|---|---|
| `manifest.json` | mod names, versions, SHA-1 (compare with the mod portal's release list) |
| `mod-list.json` | the game's enabled-mod list |
| `mod-settings.dat` | the game's mod settings; the startup ones change the prototypes |

To set up a game copy: download the listed versions from the mod portal into `factorio-test/mods/`, copy `mod-list.json`, `mod-settings.dat` and `agent/mod/tesi-bridge` there, then run `python agent/tools/modpack.py check`. After changing mods on purpose, run `python agent/tools/modpack.py write` and commit this folder.
