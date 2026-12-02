import json

from scripts import video as V


class _Quran:
    def get_verse(self, s, a):
        return ({"arabic": "بحر نهر", "saheeh": "sea river"} if (s, a) == (1, 1)
                else {"arabic": "جبل", "saheeh": "mountain"} if (s, a) == (1, 2) else None)


class _Hadith:
    def get(self, coll, num):
        return {("bukhari", "1"): {"english": "Narrated Umar: deeds depend on intentions.",
                                   "arabic": "إنما الأعمال بالنيات"}}.get((coll, str(num)))


def _run(tmp_path, sentences):
    run = tmp_path / "runs" / "lec"
    (run / "work" / "translated").mkdir(parents=True)
    (run / "video").mkdir()
    (run / "work" / "translated" / "block_000.json").write_text(
        json.dumps({"block": 0, "sentences": sentences}), encoding="utf-8")
    return run


LECTURE = [
    {"type": "quran", "ref": "1:1-2", "src": "dataset", "en": "sea | river"},
    {"type": "hadith", "ref": "bukhari 1", "src": "dataset", "en": "He said: deeds",
     "quote": "deeds depend on intentions"},
    {"type": "prose", "ref": None, "en": "talk"},
]


def test_scripture_blocks_pass_the_book_check(tmp_path):
    run = _run(tmp_path, LECTURE)
    blocks = V.scripture(run, _Quran(), _Hadith())
    assert blocks[0].startswith("<!--quran s=1 a=1-2 tr=saheeh-->")   # full ayat, one range
    md = "# T\n\n" + "\n\n".join(blocks)
    (run / "video" / "v1-merged.md").write_text(md, encoding="utf-8")
    problems, notes = V.check(run, "v1-merged", _Quran(), _Hadith())
    assert problems == []
    assert not any("does not quote" in n for n in notes)


def test_check_lists_dropped_evidence_and_ours_and_fails_a_bent_verse(tmp_path):
    run = _run(tmp_path, LECTURE)
    md = ('# T\n\n<!--quran s=1 a=1-1 tr=saheeh-->\nبحر نهر [1:1]\n"sea lake" [1:1]\n<!--/quran-->\n\n'
          "<!--ours-->\nPicture a masjid board in Leeds.\n<!--/ours-->\n")
    (run / "video" / "v1-merged.md").write_text(md, encoding="utf-8")
    problems, notes = V.check(run, "v1-merged", _Quran(), _Hadith())
    assert any("English deviates" in p for p in problems)
    assert "the lecture recites 1:2; this file does not quote it" in notes
    assert "the lecture cites bukhari 1; this file does not quote it" in notes
    assert any(n.startswith("ours (not the Sheikh's): Picture a masjid") for n in notes)


def test_unbalanced_ours_marks_fail(tmp_path):
    run = _run(tmp_path, [])
    (run / "video" / "draft.md").write_text("# T\n\n<!--ours-->\nx\n", encoding="utf-8")
    assert any("unbalanced <!--ours-->" in p for p in V.check(run, "draft", _Quran(), _Hadith())[0])


def test_export_names_files_as_the_manual_and_strips_tags_only_in_finals(tmp_path, monkeypatch):
    run = _run(tmp_path, [])
    for name in ("v1-merged", "v2-final"):
        (run / "video" / ("%s.md" % name)).write_text(
            "# Reform: A Summary\n\n<!--ours-->\nPicture this.\n<!--/ours-->\n", encoding="utf-8")
    monkeypatch.setattr(V, "to_docx", lambda md, out, toc: None)
    out = V.export(run, ["v1-merged"], _Hadith())
    assert out.name == "V1 merged Reform A Summary.docx"
    assert "[Added, not from the lecture" in (out.with_suffix(".md")).read_text(encoding="utf-8")
    final = V.export(run, ["v2-final"], _Hadith())
    assert final.name == "V2 Final teleprompter Reform A Summary.docx"
    text = final.with_suffix(".md").read_text(encoding="utf-8")
    assert "ours" not in text and "[Added" not in text and "Picture this." in text


def test_a_transcript_run_lists_its_chunk_scripture_and_a_final_reads_as_teleprompter(tmp_path, monkeypatch):
    run = tmp_path / "runs" / "ep"
    (run / "work" / "translated").mkdir(parents=True)
    (run / "video").mkdir()
    block = ('<!--quran s=1 a=1-1 tr=saheeh-->\nبحر نهر [1:1]\n"sea river" [1:1]\n<!--/quran-->\n\n'
             '<!--hadith coll=bukhari num=1 conf=1.0 src=dataset-->\n«إنما الأعمال بالنيات»\n'
             '"deeds depend on intentions" (Narrated by al-Bukhari)\n<!--/hadith-->\n')
    (run / "work" / "translated" / "chunk_0001.md").write_text("He said:\n\n" + block, encoding="utf-8")
    ayat, hadith = V.cited(run)
    assert ayat == {(1, 1)} and list(hadith) == [("bukhari", "1")]
    assert len(V.scripture(run, _Quran(), _Hadith())) == 2
    (run / "video" / "final.md").write_text(
        "# T\n\n<!--ours-->\nPicture this.\n<!--/ours-->\n\n" + block, encoding="utf-8")
    assert V.check(run, "final", _Quran(), _Hadith())[0] == []
    monkeypatch.setattr(V, "to_docx", lambda md, out, toc: None)
    monkeypatch.setattr(V, "format_quran_ref_en", lambda s, a0, a1: "[The Opening: %d]" % a0)
    final = V.export(run, ["final"], _Hadith())
    text = final.with_suffix(".md").read_text(encoding="utf-8")
    assert final.name == "Final teleprompter T.docx"
    assert '> "sea river" [The Opening: 1]' in text and "بحر" not in text and "ours" not in text
    assert '> "deeds depend on intentions" (Narrated by al-Bukhari)' in text
    marked = V.export(run, ["final"], _Hadith(), marked=True)
    kept = marked.with_suffix(".md").read_text(encoding="utf-8")
    assert marked.name == "Final teleprompter (additions marked) T.docx"
    assert "[Added, not from the lecture" in kept and "بحر" in kept


def test_the_meter_flags_a_script_that_reports_a_lecture(tmp_path):
    run = _run(tmp_path, LECTURE)
    (run / "video" / "script.md").write_text(
        "# T\n\n**SERIES NAME** · Episode 1\n\n*A subtitle.*\n\n## CHAPTER 1 — One\n\n"
        + "The Sheikh says it is so. He adds that it is. " * 8
        + "\n\n<!--ours-->\nPicture a masjid programme.\n<!--/ours-->\n"
        '\n<!--quran s=1 a=1-1 tr=saheeh-->\nبحر نهر [1:1]\n"sea river" [1:1]\n<!--/quran-->\n', encoding="utf-8")
    problems, notes = V.check(run, "script", _Quran(), _Hadith())
    style = "\n".join(n for n in notes if n.startswith("HOUSE STYLE"))
    assert problems == []
    assert "'he says' and the like is 16" in style and "Sheikh named is 8" in style
    assert "contractions per 1000 words is 0.0" in style and "programme" in style
    m = V.meter((run / "video" / "script.md").read_text(encoding="utf-8"))
    assert m["share of ours (%)"] == round(100 * 4 / (8 * 11 + 4))      # scripture and headers are not prose
    assert V.source_words(run) == 2 + 3 + 1
    # a ledger or an audit is not a script: no meter
    (run / "video" / "ledger.md").write_text("# T\n\nHe says it.\n", encoding="utf-8")
    assert not any("HOUSE STYLE" in n for n in V.check(run, "ledger", _Quran(), _Hadith())[1])
