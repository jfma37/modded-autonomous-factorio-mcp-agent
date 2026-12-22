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
