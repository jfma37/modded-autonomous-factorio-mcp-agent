"""A completed blueprint: check it works, Save as, record it in milestones/, commit (and push on request).

Never runs by itself. It is called only after a blueprint has been built in factorio-testworld.
"""
import collections, json, math, subprocess, time
from pathlib import Path

from .blueprint import decode
from .saves import WORLD, log_snapshot, snapshot_name
from .validate import load_sizes, validate

BRANCH = "main"
SCAFFOLD = ("ee-", "infinity-")  # power and test sources: not part of the layout's footprint


class Refused(Exception):
    """A gate failed: nothing was saved, written or committed."""


def serving(saves: Path) -> str:
    """Name of the save the running server loaded (written by testworld.py serve)."""
    marker = saves / ".serving"
    return marker.read_text(encoding="utf-8").strip() if marker.exists() else ""


def missing_entries(saves: Path, repo: Path) -> list[str]:
    """Snapshots without a milestone entry (made by hand, or a milestone that stopped half way)."""
    timeline = repo / "milestones" / "TIMELINE.md"
    text = timeline.read_text(encoding="utf-8") if timeline.exists() else ""
    return [p.stem for p in sorted(saves.glob(f"{WORLD}-*.zip")) if f"`{p.stem}`" not in text]


def _call(rcon, fn, *args) -> dict:
    reply = rcon.call(fn, *args)
    try:
        return json.loads(reply)
    except ValueError:
        raise Refused(f"game error in {fn}: {reply.strip()[:300]}")


def measure(rcon, area, targets: dict, warmup_s: float, window_s: float, speed: float = 10) -> dict:
    """Output per game-second of the machines inside the area, from their finished crafts."""
    def snap(item):
        return _call(rcon, "output_count", *area, item)

    def wait_until(tick, item):
        deadline = time.time() + 900
        while snap(item)["tick"] < tick:
            if time.time() > deadline:
                raise Refused("the game is not advancing (paused?)")
            time.sleep(0.5)

    _call(rcon, "set_speed", speed)
    try:
        first = next(iter(targets))
        wait_until(snap(first)["tick"] + warmup_s * 60, first)
        before = {item: snap(item) for item in targets}
        wait_until(before[first]["tick"] + window_s * 60, first)
        after = {item: snap(item) for item in targets}
    finally:
        _call(rcon, "set_speed", 1)
    return {item: (after[item]["count"] - before[item]["count"]) / ((after[item]["tick"] - before[item]["tick"]) / 60)
            for item in targets}


def layout_kpis(bp: dict, sizes: dict) -> dict:
    ents = [e for e in bp["blueprint"]["entities"] if not e["name"].startswith(SCAFFOLD)]
    xs, ys = [], []
    for e in ents:
        w, h = sizes.get(e["name"], (1, 1))
        if e.get("direction", 0) in (4, 12):
            w, h = h, w
        xs += [e["position"]["x"] - w / 2, e["position"]["x"] + w / 2]
        ys += [e["position"]["y"] - h / 2, e["position"]["y"] + h / 2]
    count = collections.Counter(e["name"] for e in ents)
    group = lambda *words: sum(n for name, n in count.items() if any(w in name for w in words))
    width, height = (math.ceil(max(xs) - min(xs)), math.ceil(max(ys) - min(ys))) if ents else (0, 0)
    return {"entities": dict(count.most_common()), "width": width, "height": height,
            "footprint_tiles2": width * height, "belts": group("belt", "splitter"),
            "pipes": group("pipe", "pump"), "inserters": group("inserter")}


def _git(repo: Path, *args, check=True):
    p = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True)
    if check and p.returncode:
        raise RuntimeError(f"git {args[0]} failed: {p.stderr.strip()}")
    return p


def push(repo: Path) -> str:
    """Push BRANCH only, never forced. Rebases the new commits first if the remote is ahead."""
    current = _git(repo, "branch", "--show-current").stdout.strip()
    if current != BRANCH:
        return f"not pushed: the repo is on {current!r}, not {BRANCH}"
    error = ""
    for attempt in range(5):
        p = _git(repo, "push", "origin", BRANCH, check=False)
        if p.returncode == 0:
            return "pushed"
        error = p.stderr.strip()
        if "rejected" in error or "fetch first" in error:
            _git(repo, "fetch", "origin", BRANCH)
            if _git(repo, "rebase", "--autostash", f"origin/{BRANCH}", check=False).returncode:
                _git(repo, "rebase", "--abort", check=False)
                return "not pushed: rebasing onto the remote's commits conflicts"
        else:
            time.sleep(2 ** attempt)
    return f"not pushed: {error.splitlines()[-1] if error else 'unknown error'}"


def complete(rcon, name: str, targets: dict, area, *, repo: Path, saves: Path, items_json: Path,
             warmup_s: float = 120, window_s: float = 60, do_push: bool = False, test: bool = False) -> str:
    """targets = {item or fluid: required per second}; area = (x1, y1, x2, y2) of the layout."""
    if not targets:
        raise Refused("give at least one item=rate target")
    if not test and serving(saves) != WORLD:
        raise Refused(f"the running server is not on {WORLD}")

    area = tuple(area)
    exported = _call(rcon, "read_area", *area)["bp"]
    bp = decode(exported)
    if not bp.get("blueprint", {}).get("entities"):
        raise Refused("nothing is built in that area")
    sizes = load_sizes(items_json)
    errors = validate(bp, sizes)
    if errors:
        raise Refused(f"validator: {len(errors)} errors, e.g. {errors[:3]}")
    power = _call(rcon, "check_power", *area)
    if not power["ok"]:
        raise Refused(f"power: {power['unpowered']} unpowered, {power['substation_networks']} networks")
    measured = measure(rcon, area, targets, warmup_s, window_s)
    short = {k: v for k, v in targets.items() if measured[k] < v * 0.995}  # one craft of rounding
    if short:
        raise Refused("below target: " + ", ".join(f"{k} {measured[k]:.2f}/s of {v}/s" for k, v in short.items()))

    save = snapshot_name(name, saves)
    if not _call(rcon, "save_as", save).get("ok"):
        raise Refused("Save as failed")
    for _ in range(120):
        if (saves / f"{save}.zip").exists():
            break
        time.sleep(1)
    else:
        raise Refused(f"{save}.zip did not appear")
    log_snapshot(saves, save)

    root = repo / "milestones"
    root.mkdir(exist_ok=True)
    number = 1 + max([int(p.name.split("-")[0]) for p in root.iterdir() if p.is_dir()], default=0)
    slug = save[len(WORLD) + 1:].replace(" ", "-")
    folder = root / f"{number:02d}-{slug}"
    folder.mkdir()
    game = _call(rcon, "area_info", *area)
    stamp = time.strftime("%Y-%m-%d %H:%M:%S")
    kpi = {"milestone": number, "name": name, "timestamp": stamp, "save": f"{save}.zip",
           "game_version": game["version"], "area": area,
           "output": {k: {"measured_per_s": round(measured[k], 3), "target_per_s": v} for k, v in targets.items()},
           "measurement": {"warmup_game_s": warmup_s, "window_game_s": window_s},
           "machines": game["machines"], "rated_max_power_kw": round(game["max_power_w"] / 1000, 1),
           "validator_errors": 0, "unpowered": 0, **layout_kpis(bp, sizes)}
    (folder / "blueprint.txt").write_text(exported, encoding="utf-8")
    (folder / "blueprint.json").write_text(json.dumps(bp, indent=1), encoding="utf-8")
    (folder / "kpi.json").write_text(json.dumps(kpi, indent=2), encoding="utf-8")
    rates = ", ".join(f"{k} {measured[k]:.2f}/s (target {v})" for k, v in targets.items())
    rows = [("Output", rates), ("Machines", ", ".join(f"{n} x {m}" for m, n in game["machines"].items())),
            ("Footprint", f"{kpi['width']} x {kpi['height']} = {kpi['footprint_tiles2']} tiles2"),
            ("Belts / pipes / inserters", f"{kpi['belts']} / {kpi['pipes']} / {kpi['inserters']}"),
            ("Rated max power", f"{kpi['rated_max_power_kw']} kW"), ("Save", f"`{save}`"),
            ("Game", game["version"]), ("Completed", stamp)]
    (folder / "kpi.md").write_text(f"# Milestone {number:02d}: {name}\n\n| KPI | Value |\n|---|---|\n"
                                   + "".join(f"| {k} | {v} |\n" for k, v in rows), encoding="utf-8")
    timeline = root / "TIMELINE.md"
    if not timeline.exists():
        timeline.write_text("# Milestones\n\n", encoding="utf-8")
    with timeline.open("a", encoding="utf-8") as f:
        print(f"- {number:02d} | {stamp} | {name} | {rates} | `{save}`", file=f)

    first = next(iter(targets))
    _git(repo, "add", "--", "milestones")
    _git(repo, "commit", "-m", f"Milestone {number:02d}: {name}: {measured[first]:.2f}/s {first}\n\n"
                               "Co-Authored-By: Claude <noreply@anthropic.com>", "--", "milestones")
    result = push(repo) if do_push else "committed locally, not pushed"
    return f"Milestone {number:02d} {name}: {rates}; save {save}; {result}"


def record_placement(rcon, name: str, blueprints: list, *, repo: Path, saves: Path, items_json: Path,
                     step: str = "", save_name: str = "", do_push: bool = False) -> str:
    """A component blueprint was PLACED (not routed, so nothing to measure): Save as, then one milestone
    entry per blueprint. blueprints = [(label, (x1, y1, x2, y2), expected_entities)]. Several blueprints
    can share one Save as when they were placed together; commits only milestones/."""
    if serving(saves) != WORLD:
        raise Refused(f"the running server is not on {WORLD}")
    sizes = load_sizes(items_json)
    save = snapshot_name(save_name or name, saves)
    if not _call(rcon, "save_as", save).get("ok"):
        raise Refused("Save as failed")
    for _ in range(120):
        if (saves / f"{save}.zip").exists():
            break
        time.sleep(1)
    else:
        raise Refused(f"{save}.zip did not appear")
    log_snapshot(saves, save)
    root = repo / "milestones"
    timeline = root / "TIMELINE.md"
    lines = []
    for i, (label, area, expected) in enumerate(blueprints, 1):
        exported = _call(rcon, "read_area", *area)["bp"]
        bp = decode(exported)
        ents = [e for e in bp["blueprint"]["entities"] if e["name"] != "assembler-lamp"]
        game = _call(rcon, "area_info", *area)
        kpi = {"milestone": f"{step}.{i:02d}", "name": label, "kind": "placement (not routed, not measured)",
               "save": f"{save}.zip", "game_version": game["version"], "area": area,
               "placed_entities": len(ents), "expected_entities": expected,
               "machines": game["machines"], "rated_max_power_kw": round(game["max_power_w"] / 1000, 1),
               **layout_kpis(bp, sizes)}
        folder = root / f"{step}.{i:02d}-{label.replace(' ', '-')}"
        folder.mkdir()
        (folder / "blueprint.txt").write_text(exported, encoding="utf-8")
        (folder / "blueprint.json").write_text(json.dumps(bp, indent=1), encoding="utf-8")
        (folder / "kpi.json").write_text(json.dumps(kpi, indent=2), encoding="utf-8")
        rows = [("Kind", "placed only: no routing, no measurement"),
                ("Entities", f"{len(ents)} placed (blueprint has {expected}; lamps added by the game not counted)"),
                ("Area", f"x {area[0]}..{area[2]}, y {area[1]}..{area[3]}"),
                ("Machines", ", ".join(f"{n} x {m}" for m, n in game["machines"].items())),
                ("Footprint", f"{kpi['width']} x {kpi['height']} = {kpi['footprint_tiles2']} tiles2"),
                ("Belts / pipes / inserters", f"{kpi['belts']} / {kpi['pipes']} / {kpi['inserters']}"),
                ("Rated max power", f"{kpi['rated_max_power_kw']} kW"), ("Save", f"`{save}`")]
        (folder / "kpi.md").write_text(f"# Milestone {step}.{i:02d}: {label}\n\n| KPI | Value |\n|---|---|\n"
                                       + "".join(f"| {k} | {v} |\n" for k, v in rows), encoding="utf-8")
        stamp = time.strftime("%Y-%m-%d %H:%M")
        lines.append(f"- {step}.{i:02d} | {stamp} | {label} placed, {len(ents)}/{expected} entities, not routed | `{save}`")
    with timeline.open("a", encoding="utf-8") as f:
        print("\n".join(lines), file=f)
    _git(repo, "add", "--", "milestones")
    _git(repo, "commit", "-m", f"Milestone {step}: placed {', '.join(b[0] for b in blueprints)}\n\n"
                               "Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>", "--", "milestones")
    return f"{', '.join(b[0] for b in blueprints)}; save {save}; " + (push(repo) if do_push else "committed locally, not pushed")


def record_routes(rcon, name: str, step: str, entities: list, facts: dict, *, repo: Path, saves: Path,
                  save_name: str = "") -> str:
    """Routing step (belts, undergrounds, splitters, substations) placed and checked in game: Save as,
    milestones/<step>-<name>/ (routes.json, kpi.json, kpi.md), TIMELINE line, commit of milestones/ only."""
    if serving(saves) != WORLD:
        raise Refused(f"the running server is not on {WORLD}")
    save = snapshot_name(save_name or name, saves)
    if not _call(rcon, "save_as", save).get("ok"):
        raise Refused("Save as failed")
    for _ in range(120):
        if (saves / f"{save}.zip").exists():
            break
        time.sleep(1)
    else:
        raise Refused(f"{save}.zip did not appear")
    log_snapshot(saves, save)
    count = collections.Counter(e["name"] for e in entities)
    folder = repo / "milestones" / f"{step}-{name.replace(' ', '-')}"
    folder.mkdir()
    (folder / "routes.json").write_text(json.dumps(entities), encoding="utf-8")
    kpi = {"milestone": step, "name": name, "kind": "routing (checked in game)", "save": f"{save}.zip",
           "entities": dict(count), "facts": facts}
    (folder / "kpi.json").write_text(json.dumps(kpi, indent=2), encoding="utf-8")
    rows = [("Kind", "routing, items checked arriving in game"), ("Entities", ", ".join(f"{n} x {m}" for m, n in count.items()))]
    rows += [(k, str(v)) for k, v in facts.items()] + [("Save", f"`{save}`")]
    (folder / "kpi.md").write_text(f"# Milestone {step}: {name}\n\n| KPI | Value |\n|---|---|\n"
                                   + "".join(f"| {k} | {v} |\n" for k, v in rows), encoding="utf-8")
    stamp = time.strftime("%Y-%m-%d %H:%M")
    with (repo / "milestones" / "TIMELINE.md").open("a", encoding="utf-8") as f:
        print(f"- {step} | {stamp} | {name} | {sum(count.values())} entities | `{save}`", file=f)
    _git(repo, "add", "--", "milestones")
    _git(repo, "commit", "-m", f"Milestone {step}: {name}\n\nCo-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>",
         "--", "milestones")
    return f"{name}; save {save}; committed locally"
