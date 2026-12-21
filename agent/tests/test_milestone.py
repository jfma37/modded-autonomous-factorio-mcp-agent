"""Offline tests of milestone recording (issue #9): a fake game and a throwaway git repository."""
import json, subprocess, time, zipfile
from pathlib import Path

import pytest

from tesi import milestone, saves
from tesi.blueprint import encode

ITEMS = Path(__file__).resolve().parents[2] / "data" / "all-items.json"
BP = encode({"blueprint": {"entities": [{"entity_number": 1, "name": "medium-electric-pole", "position": {"x": 0.5, "y": 0.5}}]}})
AREA = (0, 0, 2, 2)


class Game:
    def __init__(self, saves_dir):
        self.saves, self.calls, self.tick = saves_dir, [], 0

    def call(self, fn, *args):
        self.calls.append(fn)
        if fn == "save_as":
            with zipfile.ZipFile(self.saves / f"{args[0]}.zip", "w") as z:
                z.writestr("w/level.dat0", "x")
        self.tick += 6000
        return json.dumps({"read_area": {"bp": BP}, "check_power": {"ok": True}, "save_as": {"ok": True},
                           "output_count": {"tick": self.tick, "count": self.tick},
                           "area_info": {"version": "2.1", "machines": {}, "max_power_w": 0}}.get(fn, {}))


def git(repo, *args):
    return subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, check=True).stdout


@pytest.fixture
def world(tmp_path, monkeypatch):
    real = time.sleep
    monkeypatch.setattr(saves.time, "sleep", lambda s: real(0.001))
    repo, saved = tmp_path / "repo", tmp_path / "saves"
    for d in (repo / "milestones" / "41-old", repo / "milestones" / "43.01-copper-wires", repo / "milestones" / "notes", saved):
        d.mkdir(parents=True)
    git(repo, "init", "-q")
    git(repo, "config", "user.email", "t@example.com")
    git(repo, "config", "user.name", "t")
    (saved / saves.MARKER).write_text(saves.WORLD)
    (repo / "milestones" / "41-old" / "scratch.txt").write_text("not mine")
    (repo / "staged.txt").write_text("not mine either")
    git(repo, "add", "staged.txt")
    return dict(repo=repo, saves=saved, items_json=ITEMS), Game(saved)


def committed(repo):
    return set(git(repo, "show", "--name-only", "--format=", "HEAD").split())


def test_complete_numbers_after_decimal_folders_and_commits_only_its_files(world):
    kw, game = world
    milestone.complete(game, "iron [2] 0.5/s", {"iron-plate": 1.0}, AREA, warmup_s=0, window_s=1, **kw)
    folder = "milestones/44-iron--2--0-5-s"  # the save name turns each odd character into "-"
    assert committed(kw["repo"]) == {f"{folder}/{n}" for n in ("blueprint.txt", "blueprint.json", "kpi.json", "kpi.md")} | {"milestones/TIMELINE.md"}
    assert "staged.txt" in git(kw["repo"], "diff", "--cached", "--name-only")


@pytest.mark.parametrize("rate", [0, -1, float("nan"), float("inf")])
def test_bad_targets_are_refused_before_the_game_is_touched(world, rate):
    kw, game = world
    with pytest.raises(milestone.Refused, match="finite and above 0"):
        milestone.complete(game, "x", {"iron-plate": rate}, AREA, **kw)
    assert not game.calls


def test_a_paused_game_is_refused_after_the_stall_limit(world, monkeypatch):
    kw, game = world
    call = game.call
    game.call = lambda fn, *a: json.dumps({"tick": 7, "count": 0}) if fn == "output_count" else call(fn, *a)
    now = iter(range(0, 10 ** 6, 10))  # 10 s per look
    monkeypatch.setattr(milestone.time, "monotonic", lambda: next(now))
    with pytest.raises(milestone.Refused, match="paused: no tick for 30 s"):
        milestone.complete(game, "x", {"iron-plate": 1.0}, AREA, warmup_s=1, window_s=1, **kw)
    assert game.calls.count("set_speed") == 2 and "save_as" not in game.calls  # speed put back, nothing saved


def test_names_cannot_leave_the_milestone_folder(world):
    kw, game = world
    milestone.record_placement(game, "wires", [("../../etc/a:b [x]", AREA, 1)], step="", **kw)
    made = [p.name for p in (kw["repo"] / "milestones").iterdir() if p.name.startswith("44")]
    assert made == ["44.01-etc-a-b-[x]"] and all(f.startswith("milestones/") for f in committed(kw["repo"]))
    milestone.record_routes(game, "a/../b", "45", [{"name": "pipe"}], {}, repo=kw["repo"], saves=kw["saves"])
    assert (kw["repo"] / "milestones" / "45-a-b" / "routes.json").exists()


@pytest.mark.parametrize("call", [
    lambda g, kw: milestone.record_placement(g, "x", [("a", AREA, 1)], step="../9", **kw),
    lambda g, kw: milestone.record_placement(g, "x", [("..", AREA, 1)], **kw),
    lambda g, kw: milestone.record_routes(g, "x", "4/5", [], {}, repo=kw["repo"], saves=kw["saves"]),
    lambda g, kw: milestone.record_routes(g, "copper wires", "43.01", [], {}, repo=kw["repo"], saves=kw["saves"]),
])
def test_bad_step_name_or_taken_folder_is_refused_before_saving(world, call):
    kw, game = world
    with pytest.raises(milestone.Refused):
        call(game, kw)
    assert not game.calls
