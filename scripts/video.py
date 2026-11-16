"""A translated lecture → an English YouTube teleprompter script (skills/adapt-video).

    python -m scripts.video scripture runs/<slug>
    python -m scripts.video check     runs/<slug> <name>
    python -m scripts.video export    runs/<slug> <name> [<name> ...]

The drafts live in runs/<slug>/video/<name>.md (draft, deepdive, v1-merged, v2-merged,
critique-1, v1-final, critique-2, v2-final). Each starts with `# <video title>`.

`scripture` prints every Qur'an and hadith the lecture cites as a paste-ready marker block
(full ayat, Saheeh International; the lecture's verified hadith English), so a drafter never
writes one from memory. `check` holds a draft to the book bar (out.verify) and lists the
lecture's evidence the draft dropped and the passages marked <!--ours--> … <!--/ours-->
(scenarios we added, not the Sheikh's). `export` writes output/video/<Label> <title>.docx,
named as in docs/video-manual/: an added passage is tagged for the editor, except in a
*final* file, where the presenter reads it as plain script.
"""
import argparse
import glob
import json
import pathlib
import re
import sys

from out.assemble import _COLL_NAMES, mark_own_renderings
from out.convert import to_docx
from out.lint import _chunk_findings
from out.verify import parse_markers, verify
from retrieval.hadith_index import HadithIndex
from retrieval.quran_index import QuranIndex

LABELS = {"draft": "initial Claude", "deepdive": "deepdive", "v1-merged": "V1 merged",
          "v2-merged": "V2 merged", "critique-1": "Critique 1", "v1-final": "V1 Final teleprompter",
          "critique-2": "Critique 2", "v2-final": "V2 Final teleprompter"}
_QREF = re.compile(r"\b(\d{1,3}):(\d{1,3})(?:\s*[-–]\s*(\d{1,3}))?")
_HREF = re.compile(r"\b([a-z]+)\s+(\d+[a-z]?)\b")
_OURS = re.compile(r"<!--(/?)ours-->")
_OURS_BLOCK = re.compile(r"<!--ours-->\s*(.*?)\s*<!--/ours-->", re.S)
_H1 = re.compile(r"^#\s+(.+?)\s*$", re.M)
_UNSAFE = re.compile(r"[\\/:*?\"<>|]")


def _sentences(run):
    for path in sorted(glob.glob(str(pathlib.Path(run) / "work" / "translated" / "block_*.json"))):
        for s in json.loads(pathlib.Path(path).read_text(encoding="utf-8"))["sentences"]:
            if s.get("type") in ("quran", "hadith") and s.get("ref"):
                yield s


def cited(run):
    """({(s, a)} every ayah the lecture recites, {(coll, num): [sentence, ...]} its hadith)."""
    ayat, hadith = set(), {}
    for s in _sentences(run):
        if s["type"] == "quran":
            for su, a0, a1 in _QREF.findall(s["ref"]):
                ayat.update((int(su), a) for a in range(int(a0), int(a1 or a0) + 1))
        else:
            for coll, num in _HREF.findall(s["ref"]):
                hadith.setdefault((coll, num), []).append(s)
    return ayat, hadith


def _runs(pairs):
    """[(s, a), ...] → [(s, a0, a1)] contiguous ranges."""
    out = []
    for s, a in sorted(pairs):
        if out and out[-1][0] == s and out[-1][2] == a - 1:
            out[-1] = (s, out[-1][1], a)
        else:
            out.append((s, a, a))
    return out


def scripture(run, quran_index, hadith_index):
    ayat, hadith = cited(run)
    blocks = []
    for s, a0, a1 in _runs(ayat):
        verses = [quran_index.get_verse(s, a) for a in range(a0, a1 + 1)]
        ref = "%d:%d" % (s, a0) if a0 == a1 else "%d:%d–%d" % (s, a0, a1)
        blocks.append('<!--quran s=%d a=%d-%d tr=saheeh-->\n%s [%s]\n"%s" [%s]\n<!--/quran-->'
                      % (s, a0, a1, " ".join(v["arabic"] for v in verses), ref,
                         " ".join(v["saheeh"] for v in verses), ref))
    for (coll, num), s in ((k, s) for k, v in sorted(hadith.items()) for s in v):
        entry = hadith_index.get(coll, num)
        english = " ".join((s.get("quote") or s["en"]).replace("|", " ").split())
        where = "%s %s" % (_COLL_NAMES.get(coll, coll), num)
        if entry is None or s.get("src") != "dataset":
            blocks.append("<!-- %s: the lecture's own rendering (not in the datasets) — use it "
                          "with src=fallback conf=0; it will carry † -->\n%s" % (where, english))
            continue
        blocks.append("<!-- %s: trim the Arabic to the matn the speaker quoted (a verbatim span) -->\n"
                      '<!--hadith coll=%s num=%s conf=1.0 src=dataset-->\n«%s»\n"%s" (Narrated by %s)\n'
                      "<!--/hadith-->" % (where, coll, num, entry["arabic"].strip(), english,
                                          _COLL_NAMES.get(coll, coll)))
    return blocks


def _path(run, name):
    return pathlib.Path(run) / "video" / ("%s.md" % name)


def check(run, name, quran_index, hadith_index):
    """(problems, notes) for runs/<slug>/video/<name>.md."""
    path = _path(run, name)
    if not path.exists():
        return ["no %s" % path], []
    md = path.read_text(encoding="utf-8")
    report = verify(md, quran_index=quran_index, hadith_index=hadith_index)
    problems = list(report["problems"])
    lint_problems, warnings = _chunk_findings(path.name, md)
    problems += lint_problems + [w for w in warnings if "Arabic outside markers" in w]
    if not _H1.search(md):
        problems.append("%s: no '# <video title>' line" % path.name)
    tags = [m.group(1) for m in _OURS.finditer(md)]
    if tags != ["", "/"] * (len(tags) // 2):
        problems.append("%s: unbalanced <!--ours--> markers" % path.name)
    notes = ["quran %d, hadith %s" % (report["n_quran"], report.get("hadith_sources"))]
    notes += report["flagged"]
    markers = parse_markers(md)
    have_q = set()
    for q in markers["quran"]:
        a0, _, a1 = q.get("a", "0-0").partition("-")
        have_q.update((int(q.get("s", 0)), a) for a in range(int(a0), int(a1 or a0) + 1))
    have_h = {(h.get("coll"), h.get("num")) for h in markers["hadith"]}
    ayat, hadith = cited(run)
    for s, a0, a1 in _runs(ayat - have_q):
        notes.append("the lecture recites %d:%d%s; this file does not quote it"
                     % (s, a0, "" if a0 == a1 else "-%d" % a1))
    for coll, num in sorted(set(hadith) - have_h):
        notes.append("the lecture cites %s %s; this file does not quote it" % (coll, num))
    for m in _OURS_BLOCK.finditer(md):
        notes.append("ours (not the Sheikh's): %s…" % " ".join(m.group(1).split()[:12]))
    return problems, notes


def export(run, names, hadith_index):
    """One .docx of the named files, in order, under the manual's file name."""
    parts = []
    for i, name in enumerate(names):
        md = _path(run, name).read_text(encoding="utf-8")
        parts.append(md if i == 0 else _H1.sub("", md, count=1))
    md, _ = mark_own_renderings("\n\n".join(parts), hadith_index)
    title = _H1.search(md).group(1)
    if names[-1].endswith("final"):
        md = _OURS.sub("", md)
    else:
        md = md.replace("<!--ours-->", "**[Added example, not from the lecture:]**")
        md = md.replace("<!--/ours-->", "**[End of added example]**")
    label = LABELS.get(names[0], names[0])
    out_dir = pathlib.Path(run) / "output" / "video"
    out_dir.mkdir(parents=True, exist_ok=True)
    stem = _UNSAFE.sub("", "%s %s" % (label, title)).strip()
    tmp = out_dir / ("%s.md" % stem)
    tmp.write_text(md, encoding="utf-8")
    out = out_dir / ("%s.docx" % stem)
    to_docx(str(tmp), str(out))
    return out


def main():
    ap = argparse.ArgumentParser(description="see module docstring")
    ap.add_argument("command", choices=["scripture", "check", "export"])
    ap.add_argument("run")
    ap.add_argument("names", nargs="*", help="video/<name>.md file(s), without .md")
    args = ap.parse_args()
    if args.command != "scripture" and not args.names:
        sys.exit("name the video/<name>.md file, e.g. v1-merged")
    hadith_index = HadithIndex.load()
    if args.command == "scripture":
        print("\n\n".join(scripture(args.run, QuranIndex.load(), hadith_index)))
    elif args.command == "check":
        problems, notes = check(args.run, args.names[0], QuranIndex.load(), hadith_index)
        for note in notes:
            print(note)
        for problem in problems:
            print("PROBLEM: %s" % problem)
        print("FAIL" if problems else "OK")
        sys.exit(1 if problems else 0)
    else:
        quran_index = QuranIndex.load()
        problems = [p for name in args.names
                    for p in check(args.run, name, quran_index, hadith_index)[0]]
        for problem in problems:
            print("PROBLEM: %s" % problem)
        if problems:
            sys.exit(1)
        print("output: %s" % export(args.run, args.names, hadith_index))


if __name__ == "__main__":
    main()
