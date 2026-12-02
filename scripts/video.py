"""A translated lecture → an English YouTube teleprompter script (skills/adapt-video).

    python -m scripts.video scripture runs/<slug>
    python -m scripts.video check     runs/<slug> <name>
    python -m scripts.video export    runs/<slug> <name> [<name> ...] [--marked]

The files live in runs/<slug>/video/<name>.md (ledger, script, audit, final, or part1-final,
part2-final … when an episode is split; the earlier nine-step names still work). Each starts
with `# <video title>`.

`scripture` prints every Qur'an and hadith the lecture cites as a paste-ready marker block
(full ayat, Saheeh International; the lecture's verified hadith English), so a writer never
writes one from memory. `check` holds a file to the book bar (out.verify) and lists the
lecture's evidence the file dropped and the passages marked <!--ours--> … <!--/ours-->
(what we added, not the Sheikh's); for a script it also measures the voice against the
presenter's approved scripts (script-style.md §6a) and prints HOUSE STYLE for what falls outside
their range. `export` writes output/video/<Label> <title>.docx. A
*final* file is the teleprompter copy: the added passages read as plain script and each verse
or hadith shows its English alone with its reference. `--marked` exports the same file as the
editor's copy instead: additions tagged, scripture with its Arabic.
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
from out.verify import _HADITH, _LATIN, _QURAN, _attrs, english_of, parse_markers, verify
from retrieval.hadith_index import HadithIndex
from retrieval.quran_index import QuranIndex
from retrieval.refs import format_quran_ref_en

LABELS = {"draft": "initial Claude", "deepdive": "deepdive", "v1-merged": "V1 merged",
          "v2-merged": "V2 merged", "critique-1": "Critique 1", "v1-final": "V1 Final teleprompter",
          "critique-2": "Critique 2", "v2-final": "V2 Final teleprompter",
          "ledger": "Ledger", "script": "Draft script", "audit": "Audit",
          "final": "Final teleprompter"}
_PART = re.compile(r"^part(\d+)-final$")
_SCRIPT = re.compile(r"^(script(-\d+)?|(part\d+-)?final)$")
# The range of the presenter's approved scripts, docs/video-manual/script-style.md §6a.
_HOUSE = {"share of ours (%)": (35, 55), "Sheikh named": (2, 6), "'he says' and the like": (0, 6),
          "contractions per 1000 words": (8, 30), "mean sentence (words)": (10.5, 16),
          "sentences of 6 words or fewer (%)": (14, 34),
          "sentences of 25 words or more (%)": (7, 20), "questions per 1000 words": (4, 14),
          "mean paragraph (words)": (24, 50), "words spoken": (2300, 4900)}
_SHEIKH = re.compile(r"\bSh(?:ei|ay)kh\b")
_REPORTS = re.compile(r"\b(?:he|the sh(?:ei|ay)kh|sh(?:ei|ay)kh ahmad)\s+(?:also |then |even |himself )?"
                      r"(?:says|said|adds|notes|stresses|concludes|reminds|insists|argues|explains|"
                      r"observes|warns|points|asks|answers|calls|presses|states|reads|raises)\b", re.I)
_CONTRACTION = re.compile(r"\b(?:\w+n't|(?:it|that|there|here|what|he|she|who|let|how|where)'s|"
                          r"(?:i|you|we|they)'(?:m|re|ve|ll|d)|(?:it|he|she)'ll)\b", re.I)
_BRITISH = re.compile(r"\b(?:programmes?|(?:organ|real|recogn|apolog|emphas)is(?:e|ed|es|er|ers|ing|ation|ations)|"
                      r"(?:colou|favou|behaviou|honou|neighbou)rs?|centred?|centres|travell(?:ed|er|ers|ing)|"
                      r"labelled|car parks?|lay-bys?|whilst|defence|practise[ds]?)\b", re.I)
_QREF = re.compile(r"\b(\d{1,3}):(\d{1,3})(?:\s*[-–]\s*(\d{1,3}))?")
_HREF = re.compile(r"\b([a-z]+)\s+(\d+[a-z]?)\b")
_OURS = re.compile(r"<!--(/?)ours-->")
_OURS_BLOCK = re.compile(r"<!--ours-->\s*(.*?)\s*<!--/ours-->", re.S)
_H1 = re.compile(r"^#\s+(.+?)\s*$", re.M)
_UNSAFE = re.compile(r"[\\/:*?\"<>|]")


def _sentences(run):
    translated = pathlib.Path(run) / "work" / "translated"
    for path in sorted(glob.glob(str(translated / "block_*.json"))):
        for s in json.loads(pathlib.Path(path).read_text(encoding="utf-8"))["sentences"]:
            if s.get("type") in ("quran", "hadith") and s.get("ref"):
                yield s
    # A lecture translated from its written transcript (a book-type run) keeps its scripture
    # in the chunks' markers.
    for path in sorted(glob.glob(str(translated / "chunk_*.md"))):
        md = pathlib.Path(path).read_text(encoding="utf-8")
        for raw, _ in _QURAN.findall(md):
            q = _attrs(raw)
            if q.get("s", "0") != "0":
                yield {"type": "quran", "ref": "%s:%s" % (q["s"], q.get("a", "0-0"))}
        for raw, body in _HADITH.findall(md):
            h = _attrs(raw)
            yield {"type": "hadith", "ref": "%s %s" % (h.get("coll"), h.get("num")),
                   "src": h.get("src"), "en": english_of(body)}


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
        if entry is None or s.get("src") not in ("dataset", "arabic"):
            blocks.append("<!-- %s: the lecture's own rendering (not in the datasets) — use it "
                          "with src=fallback conf=0; it will carry † -->\n%s" % (where, english))
            continue
        blocks.append("<!-- %s: trim the Arabic to the matn the speaker quoted (a verbatim span) -->\n"
                      '<!--hadith coll=%s num=%s conf=1.0 src=%s-->\n«%s»\n"%s" (Narrated by %s)\n'
                      "<!--/hadith-->" % (where, coll, num, s["src"], entry["arabic"].strip(),
                                          english, _COLL_NAMES.get(coll, coll)))
    return list(dict.fromkeys(blocks))      # a hadith quoted twice is listed once


def _path(run, name):
    return pathlib.Path(run) / "video" / ("%s.md" % name)


def _words(text):
    return len(re.findall(r"[A-Za-zÀ-ɏḀ-ỿʿʾ'’]+", text))


def source_words(run):
    """English words of the lecture's translation, scripture included."""
    translated, n = pathlib.Path(run) / "work" / "translated", 0
    for path in glob.glob(str(translated / "block_*.json")):
        n += sum(_words(s.get("en", "")) for s in
                 json.loads(pathlib.Path(path).read_text(encoding="utf-8"))["sentences"])
    for path in glob.glob(str(translated / "chunk_*.md")):
        n += _words(re.sub(r"<!--.*?-->", "", pathlib.Path(path).read_text(encoding="utf-8"), flags=re.S))
    return n


def meter(md):
    """{measure: value} of a script's voice: its own prose, headings and scripture left out."""
    spoken = re.sub(r"(?m)^#.*$", "", _teleprompter(md))
    # the two header lines under the title (series line, subtitle) are not spoken
    spoken = re.sub(r"(?m)^(?:\*\*[A-Z][A-Z ’'-]+\*\*.*|\*[^*\n]+\*)$", "", spoken, count=2)
    total = _words(re.sub(r"<!--.*?-->", "", spoken))
    ours = _words(re.sub(r"(?m)^>.*$", "", " \n".join(_OURS_BLOCK.findall(spoken))))
    prose = re.sub(r"<!--.*?-->|(?m:^>.*$)|\[pause\]", "", spoken).replace("’", "'")
    paragraphs = [_words(p) for p in re.split(r"\n\s*\n", prose) if _words(p)]
    prose = re.sub(r"[*_]", "", prose)
    n = max(_words(prose), 1)
    lengths = [_words(x) for x in re.split(r"(?<=[.!?…])[\"”'’)\]]*\s+", prose) if _words(x)] or [0]
    share = lambda test: round(100 * sum(map(test, lengths)) / len(lengths))
    return {"words spoken": total, "share of ours (%)": round(100 * ours / n),
            "Sheikh named": len(_SHEIKH.findall(prose)),
            "'he says' and the like": len(_REPORTS.findall(prose)),
            "contractions per 1000 words": round(1000 * len(_CONTRACTION.findall(prose)) / n, 1),
            "mean sentence (words)": round(sum(lengths) / len(lengths), 1),
            "sentences of 6 words or fewer (%)": share(lambda x: x <= 6),
            "sentences of 25 words or more (%)": share(lambda x: x >= 25),
            "questions per 1000 words": round(1000 * prose.count("?") / n, 1),
            "mean paragraph (words)": round(sum(paragraphs) / max(len(paragraphs), 1))}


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
    if _SCRIPT.match(name):
        measured = meter(md)
        notes.append("meter: " + "; ".join("%s %s" % kv for kv in measured.items()))
        notes.append("meter: %d%% of the translation's %d words"
                     % (100 * measured["words spoken"] / max(source_words(run), 1), source_words(run)))
        notes += ["HOUSE STYLE: %s is %s, the approved scripts run %s–%s" % (k, v, *_HOUSE[k])
                  for k, v in measured.items() if not _HOUSE[k][0] <= v <= _HOUSE[k][1]]
        british = sorted({w.lower() for w in _BRITISH.findall(_HADITH.sub("", _QURAN.sub("", md)))})
        if british:
            notes.append("HOUSE STYLE: American spelling and idiom, not: %s" % ", ".join(british))
    return problems, notes


def _label(name):
    part = _PART.match(name)
    return "Final teleprompter Part %s" % part.group(1) if part else LABELS.get(name, name)


def _spoken(body, ref=None):
    """A scripture block as the presenter reads it: its English lines alone, set off."""
    english = " ".join(ln.strip() for ln in body.split("\n") if _LATIN.search(ln))
    if ref:
        english = re.sub(r"\s*\[[^\]]*\]\s*$", "", english) + " " + ref
    return "\n> %s\n" % english


def _teleprompter(md):
    def quran(m):
        q = _attrs(m.group(1))
        a0, _, a1 = q.get("a", "0-0").partition("-")
        try:
            ref = format_quran_ref_en(int(q["s"]), int(a0), int(a1 or a0))
        except (KeyError, ValueError):
            ref = None                      # a fallback block keeps the reference it carries
        return _spoken(m.group(2), ref)
    return _HADITH.sub(lambda m: _spoken(m.group(2)), _QURAN.sub(quran, md))


def export(run, names, hadith_index, marked=False):
    """One .docx of the named files, in order. A *final* file is the teleprompter copy;
    with `marked` it is the editor's copy (additions tagged, scripture with its Arabic)."""
    parts = []
    for i, name in enumerate(names):
        md = _path(run, name).read_text(encoding="utf-8")
        parts.append(md if i == 0 else _H1.sub("", md, count=1))
    md, _ = mark_own_renderings("\n\n".join(parts), hadith_index)
    title = _H1.search(md).group(1)
    label = _label(names[0])
    if names[0].endswith("final") and not marked:
        md = _teleprompter(_OURS.sub("", md))
    else:
        md = md.replace("<!--ours-->", "**[Added, not from the lecture:]**")
        md = md.replace("<!--/ours-->", "**[End of addition]**")
        if marked:
            label += " (additions marked)"
    out_dir = pathlib.Path(run) / "output" / "video"
    out_dir.mkdir(parents=True, exist_ok=True)
    stem = _UNSAFE.sub("", "%s %s" % (label, title)).strip()
    tmp = out_dir / ("%s.md" % stem)
    tmp.write_text(md, encoding="utf-8")
    out = out_dir / ("%s.docx" % stem)
    to_docx(str(tmp), str(out), toc=False)
    return out


def main():
    ap = argparse.ArgumentParser(description="see module docstring")
    ap.add_argument("command", choices=["scripture", "check", "export"])
    ap.add_argument("run")
    ap.add_argument("names", nargs="*", help="video/<name>.md file(s), without .md")
    ap.add_argument("--marked", action="store_true",
                    help="export: the editor's copy of a final (additions tagged, Arabic kept)")
    args = ap.parse_args()
    if args.command != "scripture" and not args.names:
        sys.exit("name the video/<name>.md file, e.g. final")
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
        print("output: %s" % export(args.run, args.names, hadith_index, marked=args.marked))


if __name__ == "__main__":
    main()
