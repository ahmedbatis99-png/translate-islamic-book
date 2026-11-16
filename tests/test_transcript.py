import json

from scripts.transcript import check_run, expand


class _Quran:
    def get_verse(self, s, a):
        return {"arabic": "قُلۡ هُوَ ٱللَّهُ أَحَدٌ"} if (s, a) == (112, 1) else None


CAPTIONS = ["قال الله تعالى قل هو الله احد وهذه السوره", "تعدل ثلث القران كما",
            "قال النبي صلى الله عليه وسلم في الحديث"]


def _run(tmp_path, blocks, captions=None):
    captions = captions or CAPTIONS
    run = tmp_path / "l1"
    (run / "work" / "transcript").mkdir(parents=True)
    segments = [{"i": i, "t0": 10.0 * i, "t1": 10.0 * i + 9, "text": t} for i, t in enumerate(captions)]
    (run / "work" / "blocks.json").write_text(json.dumps({"segments": segments, "blocks": [
        {"n": 0, "s0": 0, "s1": 1, "context": ""}, {"n": 1, "s0": 2, "s1": 2, "context": ""}]}))
    (run / "work" / "timeline.json").write_text('{"source": "x.srt"}')
    for n, text in enumerate(blocks):
        (run / "work" / "transcript" / ("block_%03d.txt" % n)).write_text(text, encoding="utf-8")
    return run


def test_a_marker_pulls_the_exact_words_and_a_bad_one_fails():
    text, problems, _ = expand("<!--quran s=112 a=1-1 w=2-4-->", _Quran())
    assert text == "﴿هُوَ ٱللَّهُ أَحَدٌ﴾ [الإخلاص: ١]" and problems == []
    assert expand("<!--quran s=112 a=1-1 w=2-9-->", _Quran())[1]
    assert expand("<!--quran s=99 a=1-1-->", _Quran())[1]
    assert expand("<!--qurn s=1-->", _Quran())[1]


def test_a_clean_transcript_passes_and_joins_a_sentence_cut_by_a_block(tmp_path):
    run = _run(tmp_path, ["قال الله تعالى: <!--quran s=112 a=1-1--> وهذه السورة تعدل ثلث القرآن، كما",
                          "قال النبي ﷺ في الحديث."])
    problems, _ = check_run(run, _Quran())
    assert problems == []
    md = (run / "output" / "l1.ar.md").read_text(encoding="utf-8")
    assert "﴿قُلۡ هُوَ ٱللَّهُ أَحَدٌ﴾ [الإخلاص: ١]" in md
    assert "[00:00] قال الله" in md and "كما قال النبي ﷺ" in md  # one paragraph across blocks


def test_dropped_speech_and_a_missing_block_fail(tmp_path):
    run = _run(tmp_path, ["قال الله تعالى."])
    problems, _ = check_run(run, _Quran())
    assert any("no transcript for blocks [1]" in p for p in problems)
    assert any("block 0: only" in p for p in problems)
    assert not (run / "output" / "l1.ar.md").exists()


def test_brackets_and_markup_cannot_hide_text_from_the_check(tmp_path):
    run = _run(tmp_path, ["قال الله تعالى [وهذا كلام طويل أضافه المفرغ هنا] <b>x</b>",
                          "قال النبي ﷺ في الحديث."])
    problems, _ = check_run(run, _Quran(), write=False)
    assert any("too long for an editor's note" in p for p in problems)
    assert any("non-Arabic text or markup" in p for p in problems)


def test_a_verse_cut_by_the_block_edge_is_joined_only_when_no_word_is_missing(tmp_path):
    captions = ["قال تعالى", "قل هو", "الله احد ثم قال كلاما"]
    run = _run(tmp_path / "joined", ["قال تعالى: <!--quran s=112 a=1-1 w=1-2-->",
                          "<!--quran s=112 a=1-1 w=3-4--> ثم قال كلامًا."], captions)
    assert check_run(run, _Quran())[0] == []
    md = (run / "output" / "l1.ar.md").read_text(encoding="utf-8")
    assert "﴿قُلۡ هُوَ ٱللَّهُ أَحَدٌ﴾ [الإخلاص: ١] ثم قال" in md
    run = _run(tmp_path / "gap", ["قال تعالى: <!--quran s=112 a=1-1 w=1-1-->",
                          "<!--quran s=112 a=1-1 w=3-4--> ثم قال كلامًا."], captions)
    check_run(run, _Quran())
    md = (run / "output" / "l1.ar.md").read_text(encoding="utf-8")
    assert "﴿قُلۡ﴾ [الإخلاص: ١] ﴿ٱللَّهُ أَحَدٌ﴾" in md
