import json

import scripts.export_library as lib


def _book(runs, slug, title="One"):
    run = runs / slug
    (run / "work").mkdir(parents=True)
    (run / "output").mkdir()
    (run / "work" / "chunks.json").write_text("[]")
    (run / "work" / "glossary.json").write_text(json.dumps(
        {"book": {"title_en": title, "title_ar": "واحد"}}, ensure_ascii=False))
    for ext in (".pdf", ".docx", ".html"):
        (run / "output" / (slug + ext)).write_text("x")
    (run / "source.pdf").write_text("x")


def test_new_finished_runs_go_in_by_themselves_and_unfinished_ones_stay_out(tmp_path):
    runs, library = tmp_path / "runs", tmp_path / "library"
    _book(runs, "b1")
    _book(runs, "bawsala")                          # superseded: in SKIP
    (runs / "riyad-01" / "work").mkdir(parents=True)
    (runs / "riyad-01" / "work" / "blocks.json").write_text("{}")
    (library / "books" / "gone").mkdir(parents=True)

    failed, unfinished = lib.export(library, runs, (lambda r: [], lambda r: ["no transcript"]))

    assert failed == [] and unfinished == ["riyad-01 (not finished yet)"]
    assert sorted(p.name for p in (library / "books").iterdir()) == ["b1"]
    assert sorted(p.name for p in (library / "books" / "b1").iterdir()) == [
        "arabic.pdf", "b1.docx", "b1.html", "b1.pdf"]
    readme = (library / "README.md").read_text(encoding="utf-8")
    assert "*One*" in readme and "riyad-01" not in readme


def test_a_run_that_breaks_keeps_its_last_good_copy_and_says_so(tmp_path):
    runs, library = tmp_path / "runs", tmp_path / "library"
    _book(runs, "b1", title="A | B")
    (library / "books" / "b1").mkdir(parents=True)
    failed, _ = lib.export(library, runs, (lambda r: ["broken"], lambda r: []))
    assert [name for name, _ in failed] == ["b1"]
    readme = (library / "README.md").read_text(encoding="utf-8")
    assert "held back" in readme and "*A / B*" in readme


def test_a_standalone_lecture_gets_the_lectures_section(tmp_path):
    runs, library = tmp_path / "runs", tmp_path / "library"
    run = runs / "khulasat-manhaj"
    (run / "work").mkdir(parents=True)
    (run / "output").mkdir()
    (run / "work" / "blocks.json").write_text("{}")
    (run / "work" / "timeline.json").write_text(json.dumps(
        {"source": "https://www.youtube.com/watch?v=AAAAAAAAAAA", "title": "خلاصة | أحمد السيد"},
        ensure_ascii=False))
    for name in ("khulasat-manhaj.ar.md", "khulasat-manhaj.en.srt", "bilingual.md",
                 "transcript-changes.md"):
        (run / "output" / name).write_text("x")
    lib.export(library, runs, (lambda r: [], lambda r: []))
    assert (library / "lectures" / "other" / "khulasat-manhaj" / "khulasat-manhaj.ar.md").exists()
    readme = (library / "README.md").read_text(encoding="utf-8")
    assert "## Lectures · محاضرات (1)" in readme and "|  | خلاصة |" in readme


def test_the_library_switch(tmp_path, monkeypatch):
    monkeypatch.setenv("TRANSLATIONS_LIBRARY", "")
    assert lib.default_library() is None
    monkeypatch.setenv("TRANSLATIONS_LIBRARY", str(tmp_path))
    assert lib.default_library() == tmp_path


def test_video_scripts_that_pass_their_check_and_share_copies_go_in(tmp_path):
    runs, library = tmp_path / "runs", tmp_path / "library"
    run = runs / "riyad-01"
    (run / "work").mkdir(parents=True)
    (run / "work" / "blocks.json").write_text("{}")
    (run / "work" / "timeline.json").write_text('{"source": "x.srt"}')
    for d in ("video", "output/video", "output/share", "work/transcript"):
        (run / d).mkdir(parents=True)
    block = run / "work" / "transcript" / "block_000.txt"
    block.write_text("x")
    __import__("os").utime(block, (1, 1))           # the share copies below are newer
    for name in ("riyad-01.ar.md", "riyad-01.en.srt", "bilingual.md", "transcript-changes.md"):
        (run / "output" / name).write_text("x")
    (run / "video" / "draft.md").write_text("x")
    (run / "video" / "broken.md").write_text("x")
    (run / "video" / "v1-merged.md").write_text("x")
    (run / "output" / "video" / "V1 merged T.docx").write_text("x")
    (run / "output" / "share" / "Arabic transcript.docx").write_text("x")
    (run / "output" / "share" / ".DS_Store").write_text("x")
    lib.export(library, runs, (lambda r: [], lambda r: []), video_ok=lambda r, n: n != "broken")
    dest = library / "lectures" / "riyad-al-salihin" / "01"
    assert sorted(p.name for p in (dest / "video").iterdir()) == ["V1 merged T.docx", "draft.md", "v1-merged.md"]
    assert [p.name for p in (dest / "share").iterdir()] == ["Arabic transcript.docx"]
    assert "[YouTube script](lectures/riyad-al-salihin/01/video/)" in (library / "README.md").read_text()


def test_stale_or_unchecked_video_and_share_files_stay_out(tmp_path):
    import os
    runs, library = tmp_path / "runs", tmp_path / "library"
    run = runs / "riyad-02"
    for d in ("work/transcript", "video", "output/video", "output/share"):
        (run / d).mkdir(parents=True)
    (run / "work" / "blocks.json").write_text("{}")
    (run / "work" / "timeline.json").write_text('{"source": "x.srt"}')
    for name in ("riyad-02.ar.md", "riyad-02.en.srt", "bilingual.md", "transcript-changes.md"):
        (run / "output" / name).write_text("x")
    old_share = run / "output" / "share" / "old.docx"
    old_share.write_text("x")
    os.utime(old_share, (1, 1))                      # made before the transcript below
    (run / "work" / "transcript" / "block_000.txt").write_text("x")
    (run / "output" / "share" / "notes.exe").write_text("x")
    (run / "video" / "draft.md").write_text("x")
    (run / "video" / "deepdive.md").write_text("x")
    stale = run / "output" / "video" / "initial Claude T.docx"
    stale.write_text("x")
    os.utime(stale, (1, 1))                          # exported before the draft changed
    (run / "output" / "video" / "deepdive T.docx").write_text("x")
    _, left = lib.export(library, runs, (lambda r: [], lambda r: []), video_ok=lambda r, n: n != "deepdive")
    dest = library / "lectures" / "riyad-al-salihin" / "02"
    assert sorted(p.name for p in (dest / "video").iterdir()) == ["draft.md"]
    assert not (dest / "share").exists()
    assert len(left) == 5 and all(item.startswith("riyad-02/") for item in left)
