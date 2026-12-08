# Workflow

Design offline, verify in a headless Factorio 2.1 test world. Full write-up with diagram: see the project doc "Robot brain 4 agent workflow".

## Layout of this repo
| Path | Role |
|---|---|
| `mod/tesi-bridge/` | Factorio mod. Remote interface `tesi` (clear, place sources, import blueprint, measure, status). Copy into the game's `mods/` folder |
| `mcp_server/` | MCP server + RCON client. 9 tools, no movement/mining/crafting |
| `tesi/` | `blueprint.py` encode/decode, `validate.py` offline checker (sizes from the registry only) |
| `tests/` | `python -m pytest tests` |

## One-time setup (on your PC)
1. Mods: same set as `mod-list.json` in the project files, plus Editor Extensions and `tesi-bridge`. Check Editor Extensions supports 2.1 first.
2. Create the test world (lab tiles, no enemies, cheat mode), save as `tesi-base.zip`. Never overwrite it.
3. Per run: copy it to `saves/tesi-run.zip`, then start headless:
   `factorio --start-server saves/tesi-run.zip --rcon-port 27015 --rcon-password <secret>`
4. Env for the MCP server: `FACTORIO_RCON_PASSWORD`, `TESI_REGISTRY=<path to registry-bob-robot-brain-4.json>`; run `python -m mcp_server.server`.
5. Register it in Claude Code (`claude mcp add tesi -- python -m mcp_server.server`) or let a Remote Control session do it.

## Loop
1. Offline: balance, lay out, `validate_blueprint`, export `0e...`.
2. In game: `clear_area` -> `place_source` per boundary item -> `import_blueprint` -> `set_speed` up -> warm-up -> `start_measure` -> poll `measure_result` -> `get_status`.
3. Below 1.0/s: use the status histogram to find the starved group, go back to step 1.

## Known gaps (verify on first run)
- Written against the 2.0 API from memory; 2.1 changes are untested. Likely spots: `build_blueprint` build modes, infinity container/pipe filter calls, `storage` vs `global`.
- Validator does not yet check belt/pipe connectivity or pole coverage.
- Infinity entities and Editor Extensions availability on 2.1 unconfirmed.
- Stage 2 (ore patches + drills) tools are not written yet.
