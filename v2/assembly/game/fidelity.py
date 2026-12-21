"""Step 3: compare every entity in the world with final.txt. The stage 2 script does it, with this folder's common.py (blueprint, result folder)."""
import os, runpy

import common

runpy.run_path(os.path.join(common.STAGE2_GAME, "fidelity.py"), run_name="__main__")
