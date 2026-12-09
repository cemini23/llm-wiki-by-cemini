"""Tests for scripts/wiki_catalog_slice.py."""

import importlib.util
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
MODULE_PATH = REPO / "scripts" / "wiki_catalog_slice.py"

spec = importlib.util.spec_from_file_location("wiki_catalog_slice_under_test", MODULE_PATH)
slice_mod = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = slice_mod
spec.loader.exec_module(slice_mod)

INDEX = """# Index

## Sources

| Page | Summary | Maturity |
|------|---------|----------|
| [coffee spec](sources/coffee.md) | coffee atlas specification | draft |
| [spirits spec](sources/spirits.md) | spirits atlas specification | draft |

- [genealogy note](concepts/genealogy.md) — Italian civil records and Antenati deep links
- [broken note](concepts/missing.md) — this file does not exist
"""


def build(tmp_path: Path) -> Path:
    (tmp_path / "sources").mkdir()
    (tmp_path / "concepts").mkdir()
    for rel in ("sources/coffee.md", "sources/spirits.md", "concepts/genealogy.md"):
        (tmp_path / rel).write_text("page\n", encoding="utf-8")
    index = tmp_path / "index.md"
    index.write_text(INDEX, encoding="utf-8")
    return index


def test_parses_table_and_bullet_forms(tmp_path):
    index = build(tmp_path)
    _, entries = slice_mod.parse_index(index)
    assert len(entries) == 4
    assert entries[0].path == "sources/coffee.md"
    assert entries[2].path == "concepts/genealogy.md"
    assert entries[2].summary.startswith("Italian civil")


def test_emitted_rows_are_verbatim(tmp_path):
    index = build(tmp_path)
    text, entries = slice_mod.parse_index(index)
    rows, _ = slice_mod.select(entries, "coffee atlas", 10)
    source_lines = set(text.splitlines())
    assert rows
    for entry in rows:
        assert entry.raw in source_lines


def test_broken_path_is_excluded_and_reported(tmp_path):
    index = build(tmp_path)
    _, entries = slice_mod.parse_index(index)
    rows, _ = slice_mod.select(entries, "broken note", 10)
    kept, broken = slice_mod.resolve(rows, tmp_path)
    assert all(entry.path != "concepts/missing.md" for entry in kept)
    assert len(broken) == 1
    assert broken[0]["path"] == "concepts/missing.md"
    assert broken[0]["reason"] == "missing_on_disk"


def test_zero_match_returns_fallback(tmp_path):
    index = build(tmp_path)
    _, entries = slice_mod.parse_index(index)
    rows, matched = slice_mod.select(entries, "zzzznotfound", 10)
    assert rows == []
    assert matched == 0


def test_equal_scores_keep_source_order(tmp_path):
    index = build(tmp_path)
    _, entries = slice_mod.parse_index(index)
    rows, _ = slice_mod.select(entries, "atlas specification", 10)
    scored = [entry for entry in rows if entry.score == rows[0].score]
    assert scored[0].line_no < scored[1].line_no


def test_max_rows_caps_output(tmp_path):
    index = build(tmp_path)
    _, entries = slice_mod.parse_index(index)
    rows, matched = slice_mod.select(entries, "atlas", 1)
    assert len(rows) == 1
    assert matched >= 2


def test_json_payload_shape(tmp_path, capsys):
    index = build(tmp_path)
    rc = slice_mod.main(["--json", "--index", str(index), "coffee"])
    assert rc == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["rows"][0]["path"] == "sources/coffee.md"
    assert payload["stats"]["emitted_entries"] == 1
    assert payload["stats"]["verification"]["broken"] == 0
