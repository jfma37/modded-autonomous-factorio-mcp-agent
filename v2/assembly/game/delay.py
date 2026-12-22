"""Start delay for the repeated runs; the stage 2 script does it, with this folder's common.py (result folder)."""
import os, runpy

import common

runpy.run_path(os.path.join(common.STAGE2_GAME, "delay.py"), run_name="__main__")
