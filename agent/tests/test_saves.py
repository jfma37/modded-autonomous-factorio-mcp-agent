"""Offline tests of save confirmation and snapshot naming (issue #4): a fake game writes the files."""
import sys, threading, time, zipfile
from pathlib import Path

import pytest

from tesi import saves

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import testworld  # noqa: E402


def make_save(path):
    with zipfile.ZipFile(path, "w") as z:
        z.writestr("w/level.dat0", "x")


@pytest.fixture(autouse=True)
def fast_clock(monkeypatch):
    real = time.sleep
    monkeypatch.setattr(saves.time, "sleep", lambda s: real(0.001))


def test_plain_save_needs_a_new_readable_file(tmp_path):
    world = tmp_path / "world.zip"
    make_save(world)
    with pytest.raises(saves.SaveError):                  # the old file is still there, nothing was written
        saves.confirmed_save(lambda: None, world, timeout=0.05)
    with pytest.raises(saves.SaveError):                  # cut off half way
        saves.confirmed_save(lambda: world.write_bytes(b"PK\x03\x04"), world, timeout=0.05)
    saves.confirmed_save(lambda: make_save(world), world, timeout=5)


def test_stops_waiting_when_the_server_is_gone(tmp_path):
    started = time.time()
    with pytest.raises(saves.SaveError):
        saves.confirmed_save(lambda: None, tmp_path / "w.zip", timeout=60, alive=lambda: False)
    assert time.time() - started < 5


def test_refused_save_as_frees_the_name(tmp_path):
    with pytest.raises(saves.SaveError, match="refused"):
        saves.save_snapshot("x", tmp_path, lambda n: False)
    assert saves.snapshot_name("x", tmp_path).endswith("-x") and not (tmp_path / "timeline.log").exists()


def test_unconfirmed_save_as_is_not_logged_and_its_name_is_not_reused(tmp_path):
    with pytest.raises(saves.SaveError):
        saves.save_snapshot("x", tmp_path, lambda n: True, timeout=0.05)
    assert not (tmp_path / "timeline.log").exists()
    assert saves.snapshot_name("x", tmp_path).endswith("-x-2")


def test_concurrent_save_as_never_shares_a_name(tmp_path):
    asked, names = [], []

    def game(name):                                        # writes the file a moment after the request, like server_save
        asked.append(name)
        threading.Timer(0.05, make_save, [tmp_path / f"{name}.zip"]).start()
        return True

    threads = [threading.Thread(target=lambda: names.append(saves.save_snapshot("x", tmp_path, game))) for _ in range(5)]
    for t in threads: t.start()
    for t in threads: t.join(30)
    assert len(set(names)) == 5 == len(set(asked)) and not list(tmp_path.glob("*.reserved"))


def test_stop_does_not_quit_when_the_save_fails(monkeypatch):
    sent = []

    class FakeRcon:
        def __init__(self, *a): pass
        def run(self, command): sent.append(command)

    def fail(r, world=None): raise saves.SaveError("disk full")

    monkeypatch.setattr(testworld, "Rcon", FakeRcon)
    monkeypatch.setattr(testworld, "password", lambda: "p")
    monkeypatch.setattr(testworld, "save_world", fail)
    with pytest.raises(SystemExit, match="NOT saved"):
        testworld.stop()
    assert "/quit" not in sent


@pytest.mark.parametrize("returncode, confirmed, age, ok", [
    (0, False, 0, True),        # clean quit that wrote the world
    (1, True, 0, True),         # our own save was confirmed, the crash came later
    (1, False, 0, False),       # crash
    (0, False, 3600, False),    # quit, but the world was last written an hour ago
])
def test_stop_report(monkeypatch, tmp_path, capsys, returncode, confirmed, age, ok):
    world = tmp_path / "world.zip"
    make_save(world)
    monkeypatch.setattr(testworld, "WORLD_SAVE", world)
    if ok:
        testworld.report_stop(returncode, confirmed, time.time() + age)
        assert "work saved" in capsys.readouterr().out
    else:
        with pytest.raises(SystemExit, match="NOT CONFIRMED"):
            testworld.report_stop(returncode, confirmed, time.time() + age)
