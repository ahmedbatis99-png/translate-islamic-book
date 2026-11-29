import zipfile

import pytest

from out import convert, fixed_terms
from out.assemble import build_indexes
from out.lint import lint_chunks

MANUAL = "docs/translation-manuals/sheikh-ahmad-al-sayyid.md"
BOOK = {"book": {"fixed_terms": MANUAL}}


def _lint(text, glossary=BOOK):
    r = lint_chunks([("chunk_0001.md", text)], glossary=glossary)
    return r["problems"], r["warnings"]


def test_the_manuals_tables_are_the_list():
    forms = fixed_terms.load(MANUAL)
    for english in ("the revelational authority", "central", "a central issue", "the revelation",
                    "The Reformer’s Compass", "Al-Minhaj", "Rabbani", "ethos"):
        assert fixed_terms._key(english) in forms, english
    assert fixed_terms._key("Required English") not in forms
    # Every row with Arabic in the section is read, none dropped by the regex.
    rows = [ln for ln in fixed_terms._SECTION.search(open(MANUAL, encoding="utf-8").read())
            .group(1).splitlines() if ln.startswith("|") and any("؀" <= c <= "ۿ" for c in ln)]
    assert rows
    for row in rows:
        english = row.split("|")[2].split(";")[0].split("(")[0].replace("*", "")
        assert fixed_terms._key(english) in forms, row


@pytest.mark.parametrize("words", [
    "the rising generation", "The Rising Generation", "divine universal law", "a central issue",
    "central issues", "reformative endeavor", "*The Reformer's Compass*", "ethos"])
def test_marks_that_follow_the_grammar_are_fine(words):
    assert _lint("## T\n\nSo [%s]{.mark} it is.\n" % words) == ([], [])


def test_wrong_wording_under_a_mark_is_reported():
    _, warnings = _lint("## T\n\nThe [emerging generation]{.mark} rises.\n")
    assert warnings == ["chunk_0001.md: marked as fixed but not a fixed rendering: "
                        "'emerging generation'"]


def test_unmarked_fixed_rendering_is_counted_once_at_its_longest():
    _, warnings = _lint("## T\n\nThe rising\ngeneration and training for active contribution, "
                        "then the Rising Generation’s needs and [active contribution]{.mark}.\n")
    assert sorted(warnings) == [
        "chunk_0001.md: fixed rendering not marked (x1): 'training for active contribution'",
        "chunk_0001.md: fixed rendering not marked (x2): 'the rising generation'"]


def test_ordinary_words_and_scripture_are_left_alone():
    assert _lint("## T\n\nA central development.\n\n<!--hadith coll=bukhari num=1 conf=1.0 "
                 "src=dataset-->\n«متن»\n\"the rising generation\" (al-Bukhari 1)\n"
                 "<!--/hadith-->\n") == ([], [])


@pytest.mark.parametrize("text", [
    "The [rising generation] {.mark}.", "The [rising generation]{mark}.",
    "The [the [rising] generation]{.mark}."])
def test_a_mark_that_would_print_as_text_is_a_problem(text):
    problems, _ = _lint("## T\n\n%s\n" % text)
    assert any("malformed" in p for p in problems)


def test_a_mark_inside_scripture_is_a_problem():
    problems, _ = _lint("## T\n\n<!--hadith coll=bukhari num=1 conf=1.0 src=dataset-->\n«متن»\n"
                        "\"[the revelation]{.mark}\" (al-Bukhari 1)\n<!--/hadith-->\n")
    assert problems == ["chunk_0001.md: {.mark} inside a scripture block"]


def test_books_without_fixed_terms_are_not_checked_but_may_not_mark():
    assert _lint("## T\n\nThe rising generation.\n", {"book": {}}) == ([], [])
    problems, _ = _lint("## T\n\nThe [rising generation]{.mark}.\n", {"book": {}})
    assert len(problems) == 1 and "no fixed_terms" in problems[0]


@pytest.mark.parametrize("path", [
    "docs/translation-manuals/nope.md", "docs/translation-manuals/../../README.md", "README.md",
    "/etc/hosts", "docs/translation-manuals"])
def test_only_a_manual_in_its_folder_is_read(path):
    problems, _ = _lint("## T\n", {"book": {"fixed_terms": path}})
    assert len(problems) == 1 and "not a readable manual" in problems[0]


def test_a_link_out_of_the_manuals_folder_is_refused(tmp_path, monkeypatch):
    (tmp_path / "manuals").mkdir()
    (tmp_path / "outside.md").write_text("## Fixed terminology\n| الوحي | the revelation |\n")
    (tmp_path / "manuals" / "m.md").symlink_to(tmp_path / "outside.md")
    monkeypatch.setattr(fixed_terms, "_MANUALS", str((tmp_path / "manuals").resolve()))
    with pytest.raises(ValueError):
        fixed_terms.load(str(tmp_path / "manuals" / "m.md"))


def test_marks_in_headings_do_not_reach_the_index_or_hide_a_seam():
    book = ("## For the [Rising Generation]{.mark}\n\n<!--quran s=1 a=1-1 tr=saheeh-->\nx\n"
            "<!--/quran-->\n")
    assert "— *For the Rising Generation*" in build_indexes(book)
    r = lint_chunks([("chunk_0001.md", "## The [Rising Generation]{.mark}\n"),
                     ("chunk_0002.md", "## The Rising Generation\n")])
    assert any("duplicate heading" in w for w in r["warnings"])


def test_yellow_in_word_and_plain_in_html(tmp_path):
    md = tmp_path / "book.md"
    md.write_text("# T\n\n## The [Rising Generation]{.mark}\n\nFor [the rising generation]{.mark}."
                  "^[See [*The Reformer’s Compass*]{.mark}.]\n", encoding="utf-8")
    convert.to_docx(str(md), str(tmp_path / "b.docx"))
    convert.to_html(str(md), str(tmp_path / "b.html"))
    with zipfile.ZipFile(tmp_path / "b.docx") as z:
        yellow = '<w:highlight w:val="yellow" />'
        assert z.read("word/document.xml").decode("utf-8").count(yellow) == 2
        assert z.read("word/footnotes.xml").decode("utf-8").count(yellow) == 1
    html = (tmp_path / "b.html").read_text(encoding="utf-8")
    assert "{.mark}" not in html
    assert "mark{background:none;color:inherit}" in html
