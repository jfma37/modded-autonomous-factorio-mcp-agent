"""Small repository checks: the table check writes nothing, gallery links resolve, blueprints load from the committed string."""
import json, re, shutil, subprocess, sys
from pathlib import Path

from tesi import blueprint

ROOT = Path(__file__).resolve().parents[2]


def test_load_takes_the_committed_string_over_a_leftover_json(tmp_path):
    new, old = {"blueprint": {"entities": [1]}}, {"blueprint": {"entities": []}}
    (tmp_path / "a.json").write_text(json.dumps(old))
    assert blueprint.load(tmp_path / "a.json") == old
    (tmp_path / "a.txt").write_text(blueprint.encode(new))
    assert blueprint.load(tmp_path / "a.json") == new


TABLE_FILES = ["v2/tools/calc_tables.py", "v2/tools/build_merged.py", "v2/data/linesheet-v2.json", "v2/extraction/lp.json", "README.md", "v2/plan/calculations.md"]


def test_the_table_check_writes_nothing_and_reports_a_stale_file(tmp_path):
    for rel in TABLE_FILES:  # a copy of what the script reads; merged.json is not committed, so build it here
        (tmp_path / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(ROOT / rel, tmp_path / rel)
    subprocess.run([sys.executable, str(tmp_path / "v2/tools/build_merged.py"), str(ROOT / "data/all-items.json"), str(tmp_path / "v2/merged.json")], check=True, capture_output=True)
    check = lambda: subprocess.run([sys.executable, "-B", str(tmp_path / "v2/tools/calc_tables.py"), "--check"], capture_output=True, text=True)
    files = lambda: {rel: (tmp_path / rel).read_bytes() for rel in TABLE_FILES}
    before = files()
    assert check().returncode == 0 and files() == before
    (tmp_path / "v2/plan/calculations.md").write_text("old")
    before = files()
    r = check()
    assert r.returncode == 1 and "calculations.md" in r.stdout and files() == before


def test_gallery_step_links_resolve():
    pages = sorted((ROOT / "v2" / "gallery" / "steps").glob("*.md"))
    assert pages
    for page in pages:
        for link in re.findall(r"\]\(([^)\s]+)\)", page.read_text(encoding="utf-8")):
            assert (page.parent / link.split("#")[0]).is_file(), (page.name, link)
