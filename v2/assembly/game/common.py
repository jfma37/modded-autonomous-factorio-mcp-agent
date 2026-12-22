"""Shared helpers for the factory-only game test (v2 server only). Connection, world identity check, backup, tick stepping and stall limit are the
stage 2 ones (v2/stage2/game/common.py); here are only the factory's blueprint, area and result folder."""
import importlib.util, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
STAGE2_GAME = os.path.abspath(os.path.join(HERE, "..", "..", "stage2", "game"))
if STAGE2_GAME not in sys.path:
    sys.path.append(STAGE2_GAME)  # placing.py, fidelity_rules.py; this folder stays first, so `import common` is this file
_spec = importlib.util.spec_from_file_location("stage2_common", os.path.join(STAGE2_GAME, "common.py"))
stage2 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(stage2)
from tesi.provenance import blueprint_digest  # noqa: E402

json, time = stage2.json, stage2.time
V2, REPO, ROOT, COUNT = stage2.V2, stage2.REPO, stage2.ROOT, stage2.COUNT
connect, lua, luaj, step_ticks = stage2.connect, stage2.lua, stage2.luaj, stage2.step_ticks

DESIGN = os.environ.get("FACTORY_DESIGN", "final")  # files to import, below v2/assembly; candidate/final measures a rebuild before it is published
BLUEPRINT = "v2/assembly/%s.txt" % DESIGN
AREA = ((-100, -30), (370, 480))  # generated and checked area: the factory and its steam plant to the west
OUT = os.environ.get("FACTORY_OUT", os.path.join(V2, "measured", "factory"))  # results; one folder per run
os.makedirs(OUT, exist_ok=True)


def backup_world(r):
    return stage2.backup_world(r, tag="before-factory")


def blueprint():
    j = stage2.load_blueprint(os.path.join(REPO, BLUEPRINT))
    return j.get("blueprint", j)


def digest():
    return blueprint_digest(os.path.join(REPO, BLUEPRINT))


def dump(name, obj):
    with open(os.path.join(OUT, name), "w") as f:
        json.dump(obj, f, indent=1)
