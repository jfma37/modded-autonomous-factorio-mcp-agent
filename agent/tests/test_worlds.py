import importlib, os, subprocess, sys
from pathlib import Path

AGENT = Path(__file__).resolve().parents[1]

def probe(world=None, extra=None):
    env = {k: v for k, v in os.environ.items() if not k.startswith("TESI_")}
    if world: env["TESI_WORLD"] = world
    env.update(extra or {})
    code = "from tesi import saves as s; print(s.WORLD, s.MILESTONES, s.MARKER, s.RCON_PORT, s.GAME_PORT)"
    r = subprocess.run([sys.executable, "-c", code], cwd=AGENT, env=env, capture_output=True, text=True)
    return r

def test_default_world_unchanged():
    assert probe().stdout.split() == ["factorio-testworld", "milestones", ".serving", "27015", "34197"]

def test_v2_world_is_fully_separate():
    assert probe("factorio-testworld-v2").stdout.split() == ["factorio-testworld-v2", "milestones-v2", ".serving-v2", "27016", "34198"]

def test_unrelated_world_name_refused():
    r = probe("something-else")
    assert r.returncode != 0 and "TESI_WORLD must be" in (r.stderr + r.stdout)

def test_snapshot_names_follow_world(tmp_path):
    code = "from pathlib import Path; from tesi.saves import snapshot_name; print(snapshot_name('x y', Path(r'%s')))" % tmp_path
    env = {k: v for k, v in os.environ.items() if not k.startswith("TESI_")}; env["TESI_WORLD"] = "factorio-testworld-v2"
    r = subprocess.run([sys.executable, "-c", code], cwd=AGENT, env=env, capture_output=True, text=True)
    assert r.stdout.strip() == "factorio-testworld-v2-x y"
