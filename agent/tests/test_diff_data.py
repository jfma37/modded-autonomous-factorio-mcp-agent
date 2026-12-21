"""Comparison of two data exports: only what the blueprints use fails it."""
import copy, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "agent" / "tools" / "data_export"))
import diff_data


def test_same_file_and_changes(tmp_path, capsys):
    old = ROOT / "data" / "all-items.json"
    data = json.loads(old.read_text(encoding="utf-8")); new = tmp_path / "new.json"

    def result(edit):
        d = copy.deepcopy(data); edit(d); new.write_text(json.dumps(d)); return diff_data.main([str(old), str(new), "--out", str(tmp_path / "r.json")])

    assert diff_data.main([str(old), str(old)]) == 0
    assert result(lambda d: d["added"]["radar"].popitem()) == 0                                     # not in the blueprints
    assert result(lambda d: d["added"]["recipe"]["bob-robot-brain-4"].update(energy_required=10)) == 1
    assert json.loads((tmp_path / "r.json").read_text())["used"] == {"recipe/bob-robot-brain-4": [dict(field="energy_required", old=20, new=10)]}


def test_empty_list_and_empty_table_are_equal():
    assert diff_data.fields(dict(a=[]), dict(a={})) == [] and diff_data.fields(dict(a=[1]), dict(a=[2])) == [("a[0]", 1, 2)]
