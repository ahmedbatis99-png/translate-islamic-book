import json

import scripts.export_library as lib


def test_only_gated_runs_reach_the_library_and_the_index(tmp_path, monkeypatch):
    runs = tmp_path / "runs"
    book = runs / "b1"
    (book / "work").mkdir(parents=True)
    (book / "output").mkdir()
    (book / "work" / "glossary.json").write_text(json.dumps(
        {"book": {"title_en": "One", "title_ar": "واحد"}}, ensure_ascii=False))
    for ext in (".pdf", ".docx", ".html"):
        (book / "output" / ("b1" + ext)).write_text("x")
    (book / "source.pdf").write_text("x")
    (runs / "riyad-01" / "work").mkdir(parents=True)
    (tmp_path / "library" / "books" / "old").mkdir(parents=True)
    monkeypatch.setattr(lib, "BOOKS", ["b1"])

    failed = lib.export(tmp_path / "library", runs, (lambda r: [], lambda r: ["no transcript"]))

    assert [name for name, _ in failed] == ["riyad-01"]
    assert sorted(p.name for p in (tmp_path / "library" / "books" / "b1").iterdir()) == [
        "arabic.pdf", "b1.docx", "b1.html", "b1.pdf"]
    assert not (tmp_path / "library" / "books" / "old").exists()
    assert not (tmp_path / "library" / "lectures").exists()
    readme = (tmp_path / "library" / "README.md").read_text(encoding="utf-8")
    assert "*One*" in readme and "riyad-01" not in readme
