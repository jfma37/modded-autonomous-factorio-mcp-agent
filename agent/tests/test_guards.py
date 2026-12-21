"""Offline tests of the guards around world-changing scripts (issue #3): no game needed."""
import json, os, re, runpy, socket, sys, zipfile
from pathlib import Path

import pytest

from tesi import saves

REPO = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(REPO / "agent" / "tools"), str(REPO / "v2" / "stage2" / "game")]
import testworld  # noqa: E402

V2 = "factorio-testworld-v2"


def make_save(path, member="w/level.dat0"):
    with zipfile.ZipFile(path, "w") as z:
        z.writestr(member, "x")


def test_identity_must_match(tmp_path):
    token = saves.new_identity(V2)
    with pytest.raises(SystemExit):                       # no identity file: nobody served this world from here
        saves.check_identity(token, tmp_path, V2)
    saves.identity_file(tmp_path, V2).write_text(token)
    saves.check_identity(token + "\n", tmp_path, V2)
    for other in ("", saves.new_identity(V2), saves.new_identity("factorio-testworld")):
        with pytest.raises(SystemExit):
            saves.check_identity(other, tmp_path, V2)


def test_verify_save(tmp_path):
    make_save(tmp_path / "ok.zip")
    saves.verify_save(tmp_path / "ok.zip")
    make_save(tmp_path / "other.zip", "readme.txt")
    (tmp_path / "cut.zip").write_bytes(b"PK\x03\x04 cut off")
    for name in ("other.zip", "cut.zip", "missing.zip"):
        with pytest.raises(RuntimeError):
            saves.verify_save(tmp_path / name)


def test_server_refuses_a_busy_port(monkeypatch):
    with socket.socket() as other:
        other.bind(("127.0.0.1", 0))
        other.listen()
        monkeypatch.setattr(testworld, "PORT", other.getsockname()[1])
        monkeypatch.setattr(testworld, "GAME_PORT", testworld.bind_port(socket.SOCK_DGRAM))
        monkeypatch.setattr(testworld.subprocess, "Popen", lambda *a, **k: pytest.fail("a server was started"))
        with pytest.raises(SystemExit, match="already in use"):
            with testworld.server("--start-server", "x"):
                pass


def test_tesi_root_moves_only_the_game_folder(monkeypatch, tmp_path):
    """From a git worktree the game and the password come from the main checkout, code and records from the worktree."""
    import importlib.util
    monkeypatch.setenv("TESI_ROOT", str(tmp_path)); monkeypatch.setenv("S2_OUT", str(tmp_path)); monkeypatch.delenv("TESI_SAVES", raising=False)
    monkeypatch.setattr(sys, "path", list(sys.path))

    def fresh(path):
        spec = importlib.util.spec_from_file_location("fresh", path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module

    serve = fresh(REPO / "agent" / "tools" / "testworld.py")
    assert serve.SAVES == tmp_path.resolve() / "factorio-test" / "saves" and serve.REPO == REPO / "agent"
    common = fresh(REPO / "v2" / "stage2" / "game" / "common.py")
    assert common.SAVES == tmp_path / "factorio-test" / "saves" and Path(common.REPO) == REPO and sys.path[0] == str(REPO / "agent")


def test_isolated_server_has_its_own_ports_and_password(monkeypatch, tmp_path):
    seen = {}

    class Proc:
        returncode = None
        def __init__(self, cmd, **kw): seen["cmd"] = cmd
        def poll(self): return None
        def wait(self, timeout=None): pass
        def kill(self): pass

    class FakeRcon:
        def __init__(self, host, port, password): seen["rcon"] = (port, password)
        def run(self, command): return ""

    monkeypatch.setattr(testworld, "GAME", tmp_path)
    monkeypatch.setattr(testworld, "server_settings", lambda: tmp_path / "s.json")
    monkeypatch.setattr(testworld, "password", lambda: "shared-password")
    monkeypatch.setattr(testworld.subprocess, "Popen", Proc)
    monkeypatch.setattr(testworld, "Rcon", FakeRcon)
    with testworld.server("--start-server", "copy.zip", isolated=True):
        pass
    arg = lambda flag: seen["cmd"][seen["cmd"].index(flag) + 1]
    port, password = seen["rcon"]
    assert port != testworld.PORT and password != "shared-password"
    assert arg("--rcon-bind") == f"127.0.0.1:{port}" and arg("--rcon-password") == password
    assert arg("--bind") != f"127.0.0.1:{testworld.GAME_PORT}"


def run_world(monkeypatch, tmp_path, *argv, water=0, outside=0, backup_ok=True):
    """Run stage 2's world.py against a fake server; returns the Lua commands it sent and the exit reason."""
    monkeypatch.setenv("S2_OUT", str(tmp_path))
    import common
    sent = []
    setup = common.load("final_s2_setup.json")
    area = lambda a: (a[2] - a[0]) * (a[3] - a[1])

    def lua(r, code):
        sent.append(code)
        if "server_save" in code and backup_ok:
            make_save(tmp_path / (re.search(r'server_save\("(.+?)"\)', code)[1] + ".zip"))
        if "cliffs" in code:
            return json.dumps(dict(water=water, cliffs=0, trees=0, resources=0, entities=0))
        if "create_entity" in code:
            a = re.search(r"for x=(\d+),(\d+) do for y=(\d+),(\d+)", code)
            return json.dumps(dict(n=(int(a[2]) - int(a[1]) + 1) * (int(a[4]) - int(a[3]) + 1)) if a else dict(ok=True))
        if "count_tiles_filtered" in code:
            return json.dumps(dict(n=sum(area(w["area"]) for w in setup["water"])))
        return str(outside) if "rcon.print(n)" in code else "{}"

    monkeypatch.setattr(common, "SAVES", tmp_path)
    monkeypatch.setattr(common, "OUT", str(tmp_path))
    monkeypatch.setattr(common, "connect", lambda: None)
    monkeypatch.setattr(common, "lua", lua)
    monkeypatch.setattr(common.time, "sleep", lambda s: None)
    if not backup_ok:
        clock = iter(range(0, 10 ** 6, 100))
        monkeypatch.setattr(common.time, "time", lambda: next(clock))
    monkeypatch.setattr(sys, "argv", ["world.py", *argv])
    try:
        runpy.run_path(str(REPO / "v2" / "stage2" / "game" / "world.py"))
    except (SystemExit, RuntimeError) as why:
        return sent, str(why)
    return sent, None


destructive = lambda code: any(w in code for w in ("destroy", "create_entity", "set_tiles"))


def test_world_clears_only_the_area_and_after_the_backup(monkeypatch, tmp_path):
    sent, why = run_world(monkeypatch, tmp_path)
    assert why is None
    first = next(i for i, c in enumerate(sent) if destructive(c))
    assert any("server_save" in c for c in sent[:first]) and any("cliffs" in c for c in sent[:first])
    assert "local function inside(p) return p.x>=-20 and p.x<580 and p.y>=-20 and p.y<930 end" in sent[first]


def test_world_full_wipe_needs_the_flag(monkeypatch, tmp_path):
    sent, why = run_world(monkeypatch, tmp_path, "--wipe-surface", outside=5)
    assert why is None and any("local function inside(p) return true end" in c for c in sent)


@pytest.mark.parametrize("kw", [dict(water=40), dict(outside=5), dict(backup_ok=False)])
def test_world_destroys_nothing_when_a_check_fails(monkeypatch, tmp_path, kw):
    sent, why = run_world(monkeypatch, tmp_path, **kw)
    assert why and not any(destructive(c) for c in sent)


def test_crude_topup_stays_in_the_area(monkeypatch):
    import common, topup_crude
    sent = []
    monkeypatch.setattr(topup_crude, "lua", lambda r, code: sent.append(code) or "0")
    topup_crude.topup(None)
    topup_crude.topup(None, area=None)
    assert "area={{-20,-20},{580,930}}" in sent[0] and "area=" not in sent[1]
