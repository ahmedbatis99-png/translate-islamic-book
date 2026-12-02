"""Copy every finished translation into the team library (a separate, private git repo).

    python -m scripts.export_library [<library-dir>]

It also runs by itself: when `python -m scripts.gate runs/<slug>` passes, the gate exports
into the library (default: ../translations-library beside this repo, or $TRANSLATIONS_LIBRARY;
set it empty to turn this off) and commits there. Nothing is ever pushed.

The library is generated: nobody edits it by hand. Fix a run here, then export again. Every
run folder is a candidate (except SKIP), so a new book or lecture needs no change here: it
goes in once its gate passes. A run that is not finished yet is simply left out; one that
is already in the library and now fails keeps its last good copy, marked, and the export
exits 1. books/<slug>/ gets the English PDF, Word and HTML plus the Arabic source;
lectures/<series>/<NN>/ gets the clean Arabic transcript, the English subtitles, the
bilingual text and the list of transcript changes. README.md is the index.
"""
import argparse
import json
import os
import pathlib
import shutil
import subprocess
import sys

from retrieval.hadith_index import HadithIndex
from retrieval.lang import for_run, srt_name
from retrieval.quran_index import QuranIndex
from scripts.gate import gate_book, gate_lecture
from scripts.transcript import check_run as check_transcript, lecture_title
from scripts.video import LABELS

# Runs that never go in: the July editions the manual runs replaced (bawsala ->
# reformers-compass, ...), al-Minhaj (not redone under the manual), two pilots, and towfan
# (declined in July). qabas-wahhaj is NOT here: it goes in once its new edition is done.
SKIP = {
    "alminhaj", "anwar", "bawsala", "bawsala-ch01-manual-pilot", "bawsala-ch01-revise-trial",
    "bina", "fadail", "ila", "kamil", "mahasin", "mualaja", "naqid", "qabas", "sabighat",
    "shakk", "sunan", "tafaha", "tathbit", "towfan", "usul",
}
# run prefix -> (library folder, Arabic series title, English series title)
SERIES = {
    "riyad": ("riyad-al-salihin", "رياض الصالحين (أنوار السنة المحمدية)",
              "Riyad al-Salihin (The Lights of the Muhammadan Sunnah)"),
    "sirah": ("sirah", "سيرة رسول الله ﷺ", "The Biography of the Messenger of Allah ﷺ"),
    "": ("other", "محاضرات", "Lectures"),       # a standalone lecture (no episode number)
}


def _book_files(run):
    out = run / "output"
    files = {"%s%s" % (run.name, ext): out / ("%s%s" % (run.name, ext))
             for ext in (".pdf", ".docx", ".html")}
    files["arabic.pdf"] = run / "source.pdf"
    return files


SHARE_TYPES = (".docx", ".srt", ".md", ".pdf")


def _plain(f):
    """A regular file, not a link that could pull something else into the library."""
    return f.is_file() and not f.is_symlink()


def _lecture_files(run, video_ok=lambda run, name: True, skipped=None):
    """What a lecture's library folder holds. Anything left out for being unchecked or
    stale is added to `skipped` (shown in the library: line)."""
    skipped = [] if skipped is None else skipped
    out = run / "output"
    files = {name: out / name for name in (
        "%s.ar.md" % run.name, srt_name(run), "bilingual.md", "transcript-changes.md")}
    notes = run / "work" / "transcript" / "notes.md"
    if notes.exists():
        files["transcript-notes.md"] = notes
    # The English YouTube adaptation (skills/adapt-video): drafts that pass scripts.video check.
    drafts = {md.stem: md for md in sorted((run / "video").glob("*.md")) if _plain(md)}
    ok = {name for name in drafts if video_ok(run, name)}
    skipped += ["%s/video/%s.md (fails scripts.video check)" % (run.name, n)
                for n in sorted(set(drafts) - ok)]
    files.update(("video/%s.md" % n, drafts[n]) for n in sorted(ok))
    # A .docx is scripts.video's export of a draft ("<label> <title>.docx"): copied only
    # while that draft still passes and has not changed since the export.
    for f in sorted((out / "video").glob("*.docx")):
        src = next((n for n in drafts if f.name.startswith(LABELS.get(n, n) + " ")), None)
        if _plain(f) and src in ok and f.stat().st_mtime >= drafts[src].stat().st_mtime:
            files["video/" + f.name] = f
        else:
            skipped.append("%s/video/%s (its draft fails, changed since, or is gone)" % (run.name, f.name))
    # share/: Word/subtitle copies for sending, made from the checked transcript and
    # translation. Plain files only, and only if made after the last change to either.
    work = run / "work"
    sources = list((work / "transcript").glob("block_*.txt")) + list((work / "translated").glob("block_*.json"))
    shared = [f for f in sorted((out / "share").glob("*")) if not f.name.startswith(".")]
    if shared and not sources:                       # nothing to date them against: fail closed
        skipped.append("%s/share/ (no transcript or translation to check it against)" % run.name)
        return files
    newest = max((p.stat().st_mtime for p in sources), default=0)
    for f in shared:
        if not _plain(f) or f.suffix.lower() not in SHARE_TYPES:
            skipped.append("%s/share/%s (not a plain document)" % (run.name, f.name))
        elif f.stat().st_mtime < newest:
            skipped.append("%s/share/%s (older than the latest transcript/translation)" % (run.name, f.name))
        else:
            files["share/" + f.name] = f
    return files


def _replace(dest, files):
    """dest/ holds exactly `files` afterwards."""
    if dest.exists():
        shutil.rmtree(dest)
    dest.mkdir(parents=True)
    for name, src in files.items():
        (dest / name).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, dest / name)


def _runs(runs):
    """(kind, run) for every book and lecture run folder not in SKIP, in name order."""
    for run in sorted(p for p in runs.iterdir() if p.is_dir() and p.name not in SKIP):
        if (run / "work" / "chunks.json").exists():
            yield "book", run
        elif (run / "work" / "blocks.json").exists():
            yield "lecture", run


def _series(run):
    """(series key, episode folder): riyad-07 -> ('riyad', '07'); a standalone lecture
    (khulasat-manhaj) -> ('', 'khulasat-manhaj')."""
    key, _, episode = run.name.partition("-")
    return (key, episode) if episode.isdigit() else ("", run.name)


def _series_titles(key):
    return SERIES.get(key, (key, key, key))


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
        "reviewer can check them quickly against the video.",
        "- **YouTube scripts:** where a lecture was adapted into an English video, its `video/` "
        "folder holds the show notes and every draft (each passed the scripture check), and "
        "`share/` holds Word copies of the transcript and translation for sending.", "",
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
    for key in dict.fromkeys(k for k, *_ in lectures):
        folder, title_ar, title_en = _series_titles(key)
        rows = [(run, title, source) for k, run, title, source in lectures if k == key]
        lines += ["", "## %s · %s (%d)" % (title_en, title_ar, len(rows)), "",
                  "| # | المجلس | Video | Files |", "|---|---|---|---|"]
        for run, title, source in rows:
            nn = _series(run)[1]
            base = "lectures/%s/%s/" % (folder, nn)
            label = _cell(title.split(" | ")[-1])
            nn = nn if key else ""
            files = " · ".join([
                "[تفريغ عربي](%s%s.ar.md)" % (base, run.name),
                "[%s subtitles](%s%s)" % (for_run(run)["name"], base, srt_name(run)),
                "[Bilingual](%sbilingual.md)" % base,
                "[Changes](%stranscript-changes.md)" % base]
                + (["[Notes](%stranscript-notes.md)" % base]
                   if (run / "work" / "transcript" / "notes.md").exists() else [])
                + (["[YouTube script](%svideo/)" % base] if (run / "video").is_dir() else [])
                + (["[Word copies](%sshare/)" % base] if (run / "output" / "share").is_dir() else []))
            video = "[YouTube](%s)" % source if source.startswith("http") else ""
            if run.name in held:
                files += HELD
            lines.append("| %s | %s | %s | %s |" % (nn, label, video, files))
    lines += ["", "---", "", "Generated by `scripts/export_library.py` in translate-islamic-book. "
              "Every file passed that tool's gate (verified scripture, lint, finished outputs) "
              "before it was copied here.", ""]
    return "\n".join(lines)


def export(library, runs="runs", gate_fns=None, video_ok=None):
    """Returns (failed, unfinished): runs already in the library that now fail (their last
    good copy is kept and marked), and runs not finished yet (left out)."""
    library, runs = pathlib.Path(library), pathlib.Path(runs)
    if not runs.is_dir():
        raise SystemExit("no runs folder at %s: nothing exported, nothing pruned" % runs)
    if gate_fns is None:
        q, h = QuranIndex.load(), HadithIndex.load()
        by_lang = {"en": (q, h)}

        def indexes(r):
            """The run's target-language indexes (a French lecture checks French text)."""
            code = for_run(r)["code"]
            if code not in by_lang:
                by_lang[code] = (QuranIndex.load(target=code), HadithIndex.load(target=code))
            return by_lang[code]

        # A lecture's transcript is re-rendered from its checked blocks before the gate, so
        # a hand-edited output/<slug>.ar.md can never be what gets exported.
        gate_fns = (lambda r: gate_book(r, r / "work", q, h)[0],
                    lambda r: check_transcript(r, q, write=True)[0]
                    or gate_lecture(r, r / "work", *indexes(r))[0])
        if video_ok is None:
            from scripts.video import check as check_video
            video_ok = lambda run, name: not check_video(run, name, q, h)[0]
    book_gate, lecture_gate = gate_fns
    video_ok = video_ok or (lambda run, name: True)
    found = list(_runs(runs))
    failed, unfinished, skipped, books, lectures = [], [], [], [], []

    for kind, run in found:
        if kind == "book":
            dest, problems = library / "books" / run.name, book_gate(run)
        else:
            dest = library / "lectures" / _series_titles(_series(run)[0])[0] / _series(run)[1]
            problems = lecture_gate(run)
        if problems and not dest.exists():
            unfinished.append("%s (not finished yet)" % run.name)
            continue
        if problems:
            failed.append((run.name, problems))
        else:
            _replace(dest, _book_files(run) if kind == "book" else _lecture_files(run, video_ok, skipped))
        if kind == "book":
            meta = json.loads((run / "work" / "glossary.json").read_text(encoding="utf-8"))["book"]
            gdoc_file = run / "output" / ("%s.gdoc.json" % run.name)
            gdoc = json.loads(gdoc_file.read_text())["url"] if gdoc_file.exists() else ""
            books.append((run.name, meta, gdoc))
        else:
            lectures.append((_series(run)[0],) + (run,) + lecture_title(run))

    # A run that left runs/ (or moved to SKIP) leaves the library. Prune only when runs were
    # found, and lectures only inside a series that still has runs, so a wrong path wipes nothing.
    if found:
        keep = {run.name for kind, run in found if kind == "book"}
        for stale in (library / "books").glob("*"):
            if stale.is_dir() and stale.name not in keep:
                shutil.rmtree(stale)
        for key in {_series(run)[0] for kind, run in found if kind == "lecture"}:
            keep = {_series(run)[1] for kind, run in found if kind == "lecture" and _series(run)[0] == key}
            for stale in (library / "lectures" / _series_titles(key)[0]).glob("*"):
                if stale.is_dir() and stale.name not in keep:
                    shutil.rmtree(stale)
    held = {name for name, _ in failed}
    (library / "README.md").write_text(_readme(books, lectures, held), encoding="utf-8")
    return failed, unfinished + skipped


def default_library():
    """$TRANSLATIONS_LIBRARY (empty = off), else ../translations-library if it is a git repo."""
    env = os.environ.get("TRANSLATIONS_LIBRARY")
    if env is not None:
        return pathlib.Path(env) if env else None
    sibling = pathlib.Path(__file__).resolve().parents[2] / "translations-library"
    return sibling if (sibling / ".git").is_dir() else None


def update(library, reason):
    """Export, then commit in the library when anything changed. Never pushes.
    Returns (one-line summary, failed)."""
    # ponytail: two sessions finishing at once can collide on git's index lock; the loser
    # prints NOT updated and the next gate or export catches the library up.
    failed, unfinished = export(library)
    tail = ("; %d held back" % len(failed) if failed else "") + (
        "; left out: %s" % ", ".join(unfinished) if unfinished else "")
    git = ["git", "-C", str(library)]
    subprocess.run(git + ["add", "-A"], check=True, capture_output=True)
    if subprocess.run(git + ["diff", "--cached", "--quiet"]).returncode == 0:
        return "library: already up to date (%s)%s" % (library, tail), failed
    subprocess.run(git + ["commit", "-q", "-m", "Update: %s" % reason], check=True, capture_output=True)
    sha = subprocess.run(git + ["rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout
    return "library: updated, committed %s in %s (not pushed)%s" % (sha.strip(), library, tail), failed


def main():
    ap = argparse.ArgumentParser(description="see module docstring")
    ap.add_argument("library", nargs="?")
    args = ap.parse_args()
    library = args.library or default_library()
    if library is None:
        sys.exit("no library: pass its folder, or create ../translations-library (a git repo)")
    summary, failed = update(library, "export")
    for name, problems in failed:
        print("HELD BACK %s (its last good copy stays): %s%s" % (
            name, problems[0], " (+%d more)" % (len(problems) - 1) if len(problems) > 1 else ""))
    print(summary)
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
