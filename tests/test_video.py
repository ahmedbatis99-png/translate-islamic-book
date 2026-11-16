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
    monkeypatch.setattr(V, "to_docx", lambda md, out: None)
    out = V.export(run, ["v1-merged"], _Hadith())
    assert out.name == "V1 merged Reform A Summary.docx"
    assert "[Added example" in (out.with_suffix(".md")).read_text(encoding="utf-8")
    final = V.export(run, ["v2-final"], _Hadith())
    assert final.name == "V2 Final teleprompter Reform A Summary.docx"
    text = final.with_suffix(".md").read_text(encoding="utf-8")
    assert "ours" not in text and "Added example" not in text and "Picture this." in text
