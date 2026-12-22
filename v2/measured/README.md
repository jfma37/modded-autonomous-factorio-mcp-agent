# Measured runs: records only

Each folder keeps what one game run measured and the scripts as they were then. Do not run those scripts again: they do not check which world the server holds, they read blueprints that have since changed, and they record no origin, so `export/build_export.py` refuses their results. Every old `setup.py` now stops at once, because it cleared all of Nauvis.

For a new run use the maintained scripts:

- factory only: [../assembly/game/](../assembly/game/README.md)
- whole network: `../stage2/game/` (steps in [../plan/stage2-setup.md](../plan/stage2-setup.md))

[repeats/](repeats/README.md) holds the repeated runs of the two exported blueprints with their mean and spread. The table is rebuilt from the run files with `python v2/tools/repeats.py`.
