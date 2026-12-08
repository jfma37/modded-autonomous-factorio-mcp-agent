> **OUTDATED, kept for reference only.** This branch is the first scaffold of the project. The current, maintained version lives on [`main`](../../tree/main) (code under `agent/`), which has newer versions of every file here plus `tesi/saves.py` and the `tools/` scripts. Do not merge this branch.

# modded-autonomous-factorio-mcp-agent

Secondary modded 2.1.x factorio playthrough, aiming to automate Bob's "Robot brain 4" to 1/s.

An AI agent designs and validates blueprints offline, then builds and measures them in a headless Editor-Extensions test world over RCON (godmode: no walking, mining or crafting). See [docs/workflow.md](docs/workflow.md).

```
pip install -r requirements.txt
python -m pytest tests
```
