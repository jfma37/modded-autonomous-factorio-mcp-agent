# Factorio thesis: Bob's robot brain 4

Secondary modded Factorio 2.1.x playthrough. An AI agent designs and validates blueprints offline, then builds and measures them in a headless test world over RCON. Target: Bob's `bob-robot-brain-4` at 1/s (current working step: one module at 0.2/s).

| Folder | What is in it |
|---|---|
| `blueprints/components/` | Component blueprint book |
| `blueprints/intermediates/` | Smelting and chemicals blueprint books |
| `data/` | `all-items.json` (recipe/item registry dump), its index, the factory planner export |
| `analysis/` | Reports, e.g. `upstream-analysis.md` |
| `agent/` | Code: `tesi-bridge` mod, MCP server, offline validator, tools, tests, `docs/` |

## Play (on a machine that has the local `factorio-test/` copy)

From `agent/tools/`: `start-server.cmd`, then `play.cmd`; `stop-server.cmd` saves and quits.
