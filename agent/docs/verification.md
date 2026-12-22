# What has been tried on the real game and on Windows

Offline tests use stand-ins for the game, so this page records which parts have run for real. Game: Factorio 2.1.25 headless on Windows with the mods and settings pinned in [`data/modpack/`](../../data/modpack/README.md). Every game check ran on a copy of the v2 test world; the live save was put back afterwards and its SHA-256 compared.

## Round 1, 2026-12-22, commit 9d3f062

| Checked | Result |
|---|---|
| `python -m pytest agent/tests` on Windows | 134 passed, 1 skipped (`test_native.py`, no compiler on the PC) |
| File lock on Windows (`msvcrt`) | a second process is kept out |
| `agent/tools/modpack.py check` | passes; the game's `mod-settings.dat` equals the pinned one |
| `testworld.py smoke`: every bridge tool on a throwaway copy | passed |
| Stage 2 `world.py --wipe-surface`, `import_bp.py`, `fidelity.py`, `bootstrap.py` | passed: 134,589 of 134,589 entities built, no unexpected difference |
| Stage 2 `smoke.py` | failed one of six gates: "every fluid network filled" counted void pumps behind an overflow valve, which are empty by design |
| Stage 2 `run.py 3` | 1.0056 /s, 1,738 MW peak, blueprint and mods recorded, and correctly **not accepted** (3 of 120 windows) |
| `testworld.py complete-milestone` | hung on a paused game |

Found and fixed after it (commit eac8bd4):

- A run left the game paused and the milestone tool waited 15 minutes for it. `run.py` now lets the game run on, and the milestone tool refuses after 30 s without a tick and says how to resume.
- With `TESI_ROOT` set, scripts in a git worktree imported the main checkout's older code. It now moves only the game folder and the password.
- `world.py` only warned about entities outside the stage 2 area, and `fidelity.py` failed on them later. It now stops before anything is cleared.
- The smoke test no longer counts idle overflow pumps as dry inputs.
- `v2/native.py` also finds a compiler installed with `pip install ziglang`.

## Round 2, 2026-12-22, commit eac8bd4

| Checked | Result |
|---|---|
| `python v2/native.py` on Windows 11 with `ziglang` | both DLLs built. Windows blocked the first load of the new, unsigned file (error 4551); the second start worked. The script now explains this |
| `python -m pytest tests` on Windows 11, Python 3.14.8 | **165 passed**, none skipped, 37 s |
| Stage 2 `world.py` with 584 entities outside the area | stopped, nothing cleared |
| Stage 2 `world.py --wipe-surface`, `import_bp.py`, `fidelity.py`, `bootstrap.py`, `smoke.py` | passed, all six smoke gates yes: 1,075 fluid inputs, none dry, 6 idle overflow pumps |
| Stage 2 `run.py 3` | not accepted, as it should be; afterwards the game runs on and the void chests empty themselves again |
| `complete-milestone` on a paused game | refused after 31 s, nothing written |
| `complete-milestone` on a small gear cell | recorded 1.01 /s against a 0.9 /s target: save, four files, timeline line and a local commit of exactly those files (removed again after the check) |
| `v2/assembly/game/`: `world.py --wipe-surface --replace-water`, `import_bp.py`, `fidelity.py`, `ends.py`, `smoke.py` | first run in the game, all passed: 52,319 entities built, no unexpected difference, 545 belt nets, all six smoke gates yes |
| `v2/assembly/game/run.py 3` | 1.0 /s, 515 MW, correctly **not accepted** (3 of 120 windows) |

## Full benchmark, 2026-12-22, commit 2399058

The rebuilt Stage 2 blueprint, cold start, 120 windows of 60 game seconds, with the scripts above: 134,956 entities built, fidelity passed, all six smoke gates yes, no window lost, 0.9957 /s mean and 1,738 MW. The mean and power gates passed, the 10-window block gate (0.930, needs 0.98) and the every-recipe gate failed. [Results](../../v2/measured/stage2/rebuild/run.md).

`ends.py` needs `v2/merged.json`, which is not committed: build it first (`python v2/tools/build_merged.py data/all-items.json v2/merged.json`).

## First full factory run with the maintained scripts, 2026-12-22, commit 887e4ba

`v2/tools/run_series.py factory` did the whole sequence in one call: copy the save, serve it, `world.py`, `import_bp.py`, `fidelity.py`, `ends.py`, `smoke.py`, the 120-window `run.py`, keep the world under its own name, stop. 52,395 entities built, no unexpected difference, no window lost, all gates passed ([regroup run 1](../../v2/measured/regroup/run1/run.md)). `python -m pytest tests` on the PC: 161 passed, 2 skipped (`test_native.py`, 26 tests, needs a compiler and is skipped as one file there).

## Not tried yet

- A milestone with `--push`.
