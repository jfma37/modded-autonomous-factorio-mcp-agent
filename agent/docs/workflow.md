# Workflow

Design offline, verify in a headless Factorio 2.1 test world. Full write-up with diagram: see the project doc "Robot brain 4 agent workflow".

## Layout of this repo
| Path | Role |
|---|---|
| `mod/tesi-bridge/` | Factorio mod. Remote interface `tesi` (clear, place sources, import blueprint, measure, status). Copy into the game's `mods/` folder |
| `mcp_server/` | MCP server + RCON client. 9 tools, no movement/mining/crafting |
| `tesi/` | `blueprint.py` encode/decode, `validate.py` offline checker (sizes from `../data/all-items.json` only) |
| `tools/testworld.py` | Runs the local server on `factorio-testworld` (`serve`, `play`, `stop`, `smoke`) |
| `tests/` | `python -m pytest tests` |

## One-time setup (on your PC)
0. Isolated game copy: copy the Steam `Factorio` folder to `factorio-test/` in the repo root (gitignored; `../factorio-test/` from `agent/`). In the copy only, set `config-path.cfg` to `config-path=__PATH__executable__/../../config` and `use-system-read-write-data-directories=false`, so `%APPDATA%\Factorio` is not used.
1. Mods: the pinned set in `data/modpack/` (see its README) copied into `factorio-test/mods/`, plus `tesi-bridge`; `python agent/tools/modpack.py check` compares them. Editor Extensions 2.7.1 loads on 2.1.25.
2. The only world is `factorio-testworld` (an Editor Extensions Test World scenario saved from the test copy's client). Nothing is built or measured anywhere else.
3. `python tools/testworld.py smoke` tries every bridge action on a throwaway copy of it. The server listens on 127.0.0.1 only and uses the password in `.rcon-password` in the repo root.
4. Env for the MCP server: `FACTORIO_RCON_PASSWORD`, optionally `TESI_REGISTRY` (default `../data/all-items.json`); run `python -m mcp_server.server`.
5. Register it in Claude Code (`claude mcp add tesi -- python -m mcp_server.server`) or let a Remote Control session do it.

## Watch and guide in the game client
1. `tools\start-server.cmd` (keep the window open). Work is kept between sessions; `--fresh` rebuilds from the scenario.
2. `tools\play.cmd` opens the test copy's client and joins `127.0.0.1:34197`. You arrive in the map editor.
3. `tools\stop-server.cmd` saves and quits.

A save counts only once the file is on disk and readable; otherwise the tool says NOT saved, and `stop` leaves the server running. Saving: while the server runs it does a plain Save of `factorio-testworld` every 10 minutes. "Save as" (`testworld.py save-as BLUEPRINT`, or the `save_as` tool; the file is `factorio-testworld-<blueprint name>.zip`) is used only when the owner asks or a blueprint is completed.

Power: only Editor Extensions infinity substations, wired into one network with a single infinity accumulator. Build first, then `place_power` over the area, then `check_power`.

The client's master volume is set to 2% in `factorio-test/config/config-client.ini` (`[sound] master-volume=0.02`).

## Ending a session
`tools/save-now.cmd` saves without stopping; `tools/stop-server.cmd` saves and quits. The server saves by itself every 10 minutes while its window is open, so closing that window or losing power loses at most that much. A "Save game" made inside the connected game client is only a local copy, not the world.

## Milestones (a blueprint is completed and works)
`python tools/testworld.py complete-milestone NAME --target ITEM=RATE --area X1 Y1 X2 Y2 [--push]` (or the `complete_milestone` tool). In order: refuses unless the server is on `factorio-testworld`, the validator has 0 errors, nothing is unpowered and the measured output reaches every target; then Save as `factorio-testworld-NAME`, writes `milestones/NN-NAME/` (blueprint string, JSON, KPIs) and a line in `milestones/TIMELINE.md`, commits only `milestones/`, and pushes only with `--push` (to `main`, never forced). Saves stay out of git. It is not a Claude Code Stop hook on purpose: a Stop hook fires whenever the agent ends a turn, not when a blueprint is completed. Starting the server warns about snapshots that have no milestone entry.

## Loop
1. Offline: balance, lay out, `validate_blueprint`, export `0e...`.
2. In game: `clear_area` -> `place_source` per boundary item -> `import_blueprint` -> `set_speed` up -> warm-up -> `start_measure` -> poll `measure_result` -> `get_status`.
3. Below 1.0/s: use the status histogram to find the starved group, go back to step 1.

## Known gaps
- Validator does not check belt/pipe connectivity; its power check only sees substations in the blueprint.
- What has run in the real game and on Windows, and what has not: [verification.md](verification.md).
