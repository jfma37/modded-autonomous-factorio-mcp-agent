"""export/build_export.py: the committed export is current, and figures of another blueprint are refused."""
import json, shutil, sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "export"))

import build_export as be


def test_committed_export_and_readme_figures_are_current():
    assert be.main(["--check"]) == 0


def test_a_blueprint_that_was_not_measured_is_refused(tmp_path, monkeypatch):
    d = be.DELIVERABLES["factory"]
    for rel in [d["base"] + s for s in be.SUFFIXES] + [d["run"]]:
        (tmp_path / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(ROOT / rel, tmp_path / rel)
    monkeypatch.setattr(be, "ROOT", str(tmp_path))
    be.collect("factory", d)
    run = json.loads((tmp_path / d["run"]).read_text())
    run["provenance"]["blueprint_sha256"] = "0" * 64
    (tmp_path / d["run"]).write_text(json.dumps(run))
    with pytest.raises(be.Stale, match="not been measured"):
        be.collect("factory", d)
    del run["provenance"]
    (tmp_path / d["run"]).write_text(json.dumps(run))
    with pytest.raises(be.Stale):
        be.collect("factory", d)


def test_a_changed_readme_figure_is_reported(monkeypatch):
    real = be.read
    figure = "%s entities" % format(json.loads(real("v2/stage2/final_s2_kpi.json"))["entities"], ",")
    assert figure in real("README.md")
    monkeypatch.setattr(be, "read", lambda rel: real(rel).replace(figure, "134,019 entities") if rel == "README.md" else real(rel))
    outputs, _ = be.render()
    assert figure in outputs["README.md"]


def test_repeats_of_another_blueprint_are_not_shown(monkeypatch):
    real = be.load; digest = real("export/MANIFEST.json")["factory"]["measured"]["blueprint_sha256"]
    shown = be.repeated("factory", digest); runs = real(be.REPEATS[0])["factory"]["summary"]["brains_s"]
    assert shown["runs"] == runs["n"] and shown["mean_per_s"] == round(runs["mean"], 4)
    assert be.repeated("factory", "0" * 64) is None
    monkeypatch.setattr(be, "repeated", lambda name, digest: None)
    outputs, manifest = be.render()
    assert "not repeated for this build" in outputs["export/KPI.md"] and manifest["factory"]["repeated"] is None


def test_an_incomplete_run_is_refused(tmp_path, monkeypatch):
    d = be.DELIVERABLES["factory"]
    for rel in [d["base"] + s for s in be.SUFFIXES] + [d["run"]]:
        (tmp_path / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(ROOT / rel, tmp_path / rel)
    monkeypatch.setattr(be, "ROOT", str(tmp_path))
    full = json.loads((tmp_path / d["run"]).read_text())
    for change in ({"windows": full["windows"][:119]}, {"windows": []}, {"stopped_early": "interrupted"}):
        (tmp_path / d["run"]).write_text(json.dumps({**full, **change}))
        with pytest.raises(be.Stale, match="not a complete run"):
            be.collect("factory", d)
