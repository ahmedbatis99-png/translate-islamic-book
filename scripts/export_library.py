"""Copy every finished translation into the team library (a separate, private git repo).

    python -m scripts.export_library <library-dir>

The library is generated: nobody edits it by hand. Fix a run here, then export again. Only
runs whose gate passes are copied; a failing run keeps its previous copy and the export
exits 1. books/<slug>/ gets the English PDF, Word and HTML plus the Arabic source;
lectures/<series>/<NN>/ gets the clean Arabic transcript, the English subtitles, the
bilingual text and the list of transcript changes. README.md is the index.
"""
import argparse
import json
import pathlib
import shutil
import sys

from retrieval.hadith_index import HadithIndex
from retrieval.quran_index import QuranIndex
from scripts.gate import gate_book, gate_lecture
from scripts.transcript import check_run as check_transcript, lecture_title

# The editions made under the author's manual. The July runs they replaced (bawsala,
# sunan, ...) stay in runs/ but are superseded; qabas-wahhaj is paused for a new edition.
BOOKS = [
    "reformers-compass", "sunan-ilahiyya", "anwar-anbiya", "muslihat", "tathbit-sunna",
    "afi-sunna-shakk", "tafkir-naqid", "usul-khata", "ila-jil", "mualajat-quran",
    "mahasin-islam", "muqawamat-tafaha", "binaa-aqadi", "fadail-sham", "kamil-sura",
    "sabighat-doubts",
]
# run prefix -> (library folder, Arabic series title, English series title)
SERIES = {
    "riyad": ("riyad-al-salihin", "رياض الصالحين (أنوار السنة المحمدية)",
              "Riyad al-Salihin (The Lights of the Muhammadan Sunnah)"),
    "sirah": ("sirah", "سيرة رسول الله ﷺ", "The Biography of the Messenger of Allah ﷺ"),
}


def _book_files(run):
    out = run / "output"
    files = {"%s%s" % (run.name, ext): out / ("%s%s" % (run.name, ext))
             for ext in (".pdf", ".docx", ".html")}
    files["arabic.pdf"] = run / "source.pdf"
    return files


def _lecture_files(run):
    out = run / "output"
    files = {name: out / name for name in (
        "%s.ar.md" % run.name, "%s.en.srt" % run.name, "bilingual.md", "transcript-changes.md")}
    notes = run / "work" / "transcript" / "notes.md"
    if notes.exists():
        files["transcript-notes.md"] = notes
    return files


def _replace(dest, files):
    """dest/ holds exactly `files` afterwards."""
    if dest.exists():
        shutil.rmtree(dest)
    dest.mkdir(parents=True)
    for name, src in files.items():
        shutil.copyfile(src, dest / name)


def _lectures(runs):
    for prefix in SERIES:
        for run in sorted(runs.glob("%s-[0-9]*" % prefix)):
            yield prefix, run


def _cell(text):
    """Text safe inside a markdown table cell."""
    return " ".join(str(text).split()).replace("|", "/")


HELD = " ⚠ *held back: this is the last copy that passed; the newer run failed its check*"


def _readme(books, lectures, held=()):
    lines = [
        "# Translations library", "",
        "Sheikh Ahmad bin Yusuf al-Sayyid's books and lectures in English, with the Arabic "
        "sources and clean Arabic transcripts of the lectures.", "",
        "**Private. Do not make this repository public or re-post its files.** The books quote "
        "copyrighted English translations of the Qur'an (Saheeh International) and of hadith "
        "(the sunnah.com collections), used here for the team's own work.", "",
        "## How to use it", "",
        "- **Read:** open a book's PDF, or a lecture's Arabic transcript, straight from the table. "
        "GitHub shows both in the browser. The HTML edition has to be downloaded and opened.",
        "- **Report a mistake:** open an Issue with the book or lecture, the page or timestamp, "
        "and the correction, or comment in the book's Google Doc (ask for access if it does "
        "not open). Do not change the files here: they are regenerated from the translation "
        "runs, and a direct edit would be overwritten.",
        "- **What † means:** a hadith whose English is ours, not a published translation. Each "
        "book's copyright page gives the count.",
        "- **Lecture transcripts** are cleaned from YouTube's automatic captions and have not "
        "been reviewed by a person yet. `[؟]` marks a word the transcriber was not sure of. "
        "Each lecture's `transcript-notes.md` lists those and the other doubtful places, and "
        "`transcript-changes.md` lists every word that differs from the captions, so a "
        "reviewer can check them quickly against the video.", "",
        "## Books (%d)" % len(books), "",
        "| | العنوان | Title | Files |", "|---|---|---|---|",
    ]
    for i, (slug, meta, gdoc) in enumerate(sorted(books, key=lambda b: b[1]["title_en"]), 1):
        title_ar = "**%s**" % _cell(meta["title_ar"]) + ("<br>%s" % _cell(meta["subtitle_ar"]) if meta.get("subtitle_ar") else "")
        title_en = "*%s*" % _cell(meta["title_en"]) + ("<br>%s" % _cell(meta["subtitle_en"]) if meta.get("subtitle_en") else "")
        files = " · ".join(["[PDF](books/{0}/{0}.pdf)", "[Word](books/{0}/{0}.docx)",
                            "[HTML](books/{0}/{0}.html)", "[Arabic](books/{0}/arabic.pdf)"]).format(slug)
        if gdoc:
            files += " · [Google Doc](%s)" % gdoc
        if slug in held:
            files += HELD
        lines.append("| %d | %s | %s | %s |" % (i, title_ar, title_en, files))
    for prefix, (folder, title_ar, title_en) in SERIES.items():
        rows = [(run, title, source) for p, run, title, source in lectures if p == prefix]
        if not rows:
            continue
        lines += ["", "## %s · %s (%d)" % (title_en, title_ar, len(rows)), "",
                  "| # | المجلس | Video | Files |", "|---|---|---|---|"]
        for run, title, source in rows:
            nn = run.name.split("-", 1)[1]
            base = "lectures/%s/%s/" % (folder, nn)
            files = " · ".join([
                "[تفريغ عربي](%s%s.ar.md)" % (base, run.name),
                "[English subtitles](%s%s.en.srt)" % (base, run.name),
                "[Bilingual](%sbilingual.md)" % base,
                "[Changes](%stranscript-changes.md)" % base]
                + (["[Notes](%stranscript-notes.md)" % base]
                   if (run / "work" / "transcript" / "notes.md").exists() else []))
            video = "[YouTube](%s)" % source if source.startswith("http") else ""
            if run.name in held:
                files += HELD
            lines.append("| %s | %s | %s | %s |" % (nn, _cell(title.split(" | ")[-1]), video, files))
    lines += ["", "---", "", "Generated by `scripts/export_library.py` in translate-islamic-book. "
              "Every file passed that tool's gate (verified scripture, lint, finished outputs) "
              "before it was copied here.", ""]
    return "\n".join(lines)


def export(library, runs="runs", gate_fns=None):
    """Returns the names of runs that failed their gate (their old copies are kept)."""
    library, runs = pathlib.Path(library), pathlib.Path(runs)
    if not runs.is_dir():
        raise SystemExit("no runs folder at %s: nothing exported, nothing pruned" % runs)
    if gate_fns is None:
        q, h = QuranIndex.load(), HadithIndex.load()
        # A lecture's transcript is re-rendered from its checked blocks before the gate, so
        # a hand-edited output/<slug>.ar.md can never be what gets exported.
        gate_fns = (lambda r: gate_book(r, r / "work", q, h)[0],
                    lambda r: check_transcript(r, q, write=True)[0] or gate_lecture(r, r / "work", q, h)[0])
    book_gate, lecture_gate = gate_fns
    failed, books, lectures = [], [], []

    for slug in BOOKS:
        run = runs / slug
        problems = book_gate(run)
        if problems:
            failed.append((slug, problems))
            if not (library / "books" / slug).exists():
                continue
        else:
            _replace(library / "books" / slug, _book_files(run))
        meta = json.loads((run / "work" / "glossary.json").read_text(encoding="utf-8"))["book"]
        gdoc_file = run / "output" / ("%s.gdoc.json" % slug)
        gdoc = json.loads(gdoc_file.read_text())["url"] if gdoc_file.exists() else ""
        books.append((slug, meta, gdoc))

    for prefix, run in _lectures(runs):
        problems = lecture_gate(run)
        dest = library / "lectures" / SERIES[prefix][0] / run.name.split("-", 1)[1]
        if problems:
            failed.append((run.name, problems))
            if not dest.exists():
                continue
        else:
            _replace(dest, _lecture_files(run))
        lectures.append((prefix, run) + lecture_title(run))

    # Anything no longer listed (a book removed from BOOKS, a lecture run gone) leaves.
    for stale in (library / "books").glob("*"):
        if stale.name not in BOOKS:
            shutil.rmtree(stale)
    # Prune only inside a series that still has runs, so a wrong runs/ path wipes nothing.
    found = list(_lectures(runs))
    for prefix, (folder, _, _) in SERIES.items():
        kept = {r.name.split("-", 1)[1] for p, r in found if p == prefix}
        if kept:
            for stale in (library / "lectures" / folder).glob("*"):
                if stale.is_dir() and stale.name not in kept:
                    shutil.rmtree(stale)
    held = {name for name, _ in failed}
    (library / "README.md").write_text(_readme(books, lectures, held), encoding="utf-8")
    return failed


def main():
    ap = argparse.ArgumentParser(description="see module docstring")
    ap.add_argument("library")
    args = ap.parse_args()
    failed = export(args.library)
    for name, problems in failed:
        print("NOT EXPORTED %s: %s%s" % (name, problems[0],
                                         " (+%d more)" % (len(problems) - 1) if len(problems) > 1 else ""))
    print("library: %s · %d runs held back" % (args.library, len(failed)))
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
