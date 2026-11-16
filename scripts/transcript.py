"""Clean Arabic transcript (تفريغ) of a lecture, built from its auto-captions.

    python -m scripts.transcript brief <run> --block N   # what the transcriber reads for block N
    python -m scripts.transcript check <run> [--block N] # fidelity + marker check

A transcriber (templates/lecture-transcriber.md) writes work/transcript/block_NNN.txt: the
block's speech with spelling, hamzas, punctuation and paragraphs restored and caption
mishearings fixed; nothing summarised, nothing added. Qur'an is never typed: the marker
<!--quran s=S a=A0-A1 w=W0-W1--> pulls the exact Uthmani words from the dataset (w optional =
the whole ayat). `check` compares each block's letter skeleton with the captions, so dropped
or invented speech is caught. A whole-run check with no problems writes output/<slug>.ar.md
(the transcript) and output/transcript-changes.md (every word that differs from the captions).
"""
import argparse
import bisect
import difflib
import json
import pathlib
import re
import sys

from retrieval.normalize import fix_kfgqpc_spaces
from retrieval.quran_index import _match_key
from retrieval.refs import format_quran_ref_ar
from subs.srt_io import mmss

QURAN_MARKER = re.compile(r"<!--quran s=(\d+) a=(\d+)-(\d+)(?: w=(\d+)-(\d+))?-->")
_COMMENT = re.compile(r"<!--.*?-->", re.S)
# What the skeleton check skips: the verse refs expand() adds and the two doubt marks. Any
# other bracketed word ([الأعمال]) is compared with the captions like speech, so it shows.
_EDITOR = re.compile(r"\[(?:[^\]\d٠-٩]+: [٠-٩]+(?:-[٠-٩]+)?|؟|غير واضح)\]")
_QURAN_REF = re.compile(r"(\d+):(\d+)(?:\s*[-–]\s*(\d+))?")
_HADITH_REF = re.compile(r"([a-z]+)\s+(\d+)")
_YOUTUBE = re.compile(r"(?:v=|youtu\.be/)([\w-]{11})")
_TERMINAL = ".؟?!…"
_FOREIGN = re.compile(r"[A-Za-z<>]|\]\(")       # Latin, HTML, markdown links
MAX_NOTE_WORDS = 3                                # [؟] / [غير واضح] / [الأعمال]
CONTEXT_SEGS = 3

# Skeleton similarity with the captions, per block. Calibrated on the riyad-01 pilot.
MIN_RATIO = 0.80     # below: speech was dropped or invented -> problem
WARN_RATIO = 0.90    # below: listed for a human look
LONG_RUN = 8         # words dropped/added in one place -> listed as a warning


def _block_path(run, n):
    return pathlib.Path(run) / "work" / "transcript" / ("block_%03d.txt" % n)


def _blocks(run):
    return json.loads((pathlib.Path(run) / "work" / "blocks.json").read_text(encoding="utf-8"))


def _key(text):
    """Letter skeleton: no markers, no editor's brackets, no hamza/alef/diacritics."""
    t = _EDITOR.sub(" ", _COMMENT.sub(" ", text)).replace("ﷺ", " صلى الله عليه وسلم ")
    return _match_key(t)


def _ayat_words(quran_index, s, a0, a1):
    """[(word, ayah)] for ayat a0..a1 of surah s, or None if any is missing."""
    out = []
    for a in range(a0, a1 + 1):
        v = quran_index.get_verse(s, a)
        if v is None:
            return None
        # ۞ (hizb quarter) and ۩ (prostration) are mushaf layout signs, never words of their own.
        text = fix_kfgqpc_spaces(v["arabic"]).replace("۞", "").replace("۩", "")
        out += [(w, a) for w in text.split()]
    return out


def expand(text, quran_index):
    """Quran markers -> ﴿exact words﴾ [سورة: آية]. Returns (text, problems, verse_texts)."""
    problems, verses = [], []

    def sub(m):
        s, a0, a1 = int(m[1]), int(m[2]), int(m[3])
        words = _ayat_words(quran_index, s, a0, a1) if a0 <= a1 else None
        if not words:
            problems.append("no such ayat %d:%d-%d" % (s, a0, a1))
            return m[0]
        w0, w1 = (int(m[4]), int(m[5])) if m[4] else (1, len(words))
        if not 1 <= w0 <= w1 <= len(words):
            problems.append("w=%d-%d is outside %d:%d-%d (%d words)" % (w0, w1, s, a0, a1, len(words)))
            return m[0]
        picked = words[w0 - 1:w1]
        verses.append(" ".join(w for w, _ in picked))
        return "﴿%s﴾ %s" % (verses[-1], format_quran_ref_ar(s, picked[0][1], picked[-1][1]))

    out = QURAN_MARKER.sub(sub, text)
    problems += ["malformed marker %s" % c for c in _COMMENT.findall(out) if not QURAN_MARKER.fullmatch(c)]
    return out, problems, verses


def _paragraphs(text):
    return [" ".join(p.split()) for p in re.split(r"\n\s*\n", text) if p.strip()]


def check_block(run, n, quran_index, data=None):
    """One block against its captions: (problems, warnings, result). result is None on a
    hard failure; otherwise {paras: [(t0, text)], ratio, changes: [(t0, raw, clean)]}."""
    data = data or _blocks(run)
    block = data["blocks"][n]
    segs = data["segments"][block["s0"]:block["s1"] + 1]
    path = _block_path(run, n)
    if not path.exists() or not path.read_text(encoding="utf-8").strip():
        return ["block %d: no transcript (%s)" % (n, path)], [], None
    source = path.read_text(encoding="utf-8")
    text, problems, verses = expand(source, quran_index)
    # The skeleton check skips brackets and markers, so keep them from hiding speech or markup.
    bare = QURAN_MARKER.sub(" ", source)
    problems += ["[%s] is too long for an editor's note (at most %d words)" % (b, MAX_NOTE_WORDS)
                 for b in re.findall(r"\[([^\]]*)\]", bare) if len(b.split()) > MAX_NOTE_WORDS]
    if _FOREIGN.search(bare):
        problems.append("non-Arabic text or markup: %r" % _FOREIGN.search(bare)[0])
    problems = ["block %d: %s" % (n, p) for p in problems]
    paras = _paragraphs(text)

    # Character skeletons (spaces dropped: caption word breaks are often wrong) + where each
    # caption segment / transcript paragraph starts in them.
    raw_keys = [_key(s["text"]).replace(" ", "") for s in segs]
    raw_starts = [sum(len(k) for k in raw_keys[:i]) for i in range(len(raw_keys))]
    para_keys = [_key(p).replace(" ", "") for p in paras]
    raw, clean = "".join(raw_keys), "".join(para_keys)
    sm = difflib.SequenceMatcher(None, clean, raw, autojunk=False)
    ratio = sm.ratio()
    if ratio < MIN_RATIO:
        problems.append("block %d: only %.0f%% of the letters match the captions — speech "
                        "dropped, invented or misplaced" % (n, ratio * 100))
    warnings = []
    if MIN_RATIO <= ratio < WARN_RATIO:
        warnings.append("block %d: %.0f%% letter match with the captions" % (n, ratio * 100))
    for v in verses:
        vk = _key(v).replace(" ", "")
        heard = sum(b.size for b in difflib.SequenceMatcher(None, vk, raw, autojunk=False)
                    .get_matching_blocks() if b.size >= 4)
        if vk and heard / len(vk) < 0.6:
            warnings.append("block %d: verse «%s…» is barely in the captions — wrong ayah or "
                            "word range?" % (n, " ".join(v.split()[:4])))

    # Paragraph start -> caption time, through the letter alignment.
    matches = [b for b in sm.get_matching_blocks() if b.size]
    out_paras, pos = [], 0
    for p, k in zip(paras, para_keys):
        j = next((b.b + max(0, pos - b.a) for b in matches if b.a + b.size > pos), 0)
        seg = max(0, bisect.bisect_right(raw_starts, j) - 1)
        out_paras.append((segs[seg]["t0"], p))
        pos += len(k)

    # Word-level differences for the human change list.
    raw_words = " ".join(s["text"] for s in segs).split()
    seg_word_starts = [sum(len(s["text"].split()) for s in segs[:i]) for i in range(len(segs))]
    clean_words = _EDITOR.sub(" ", " ".join(paras)).split()
    rk, ck = [_key(w) for w in raw_words], [_key(w) for w in clean_words]
    changes = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, rk, ck, autojunk=False).get_opcodes():
        if op == "equal":
            continue
        before, after = " ".join(raw_words[i1:i2]), " ".join(clean_words[j1:j2])
        if before.replace(" ", "") and _key(before).replace(" ", "") == _key(after).replace(" ", ""):
            continue  # only the word breaks moved
        seg = max(0, bisect.bisect_right(seg_word_starts, i1) - 1)
        changes.append((segs[seg]["t0"], before, after))
        if max(i2 - i1, j2 - j1) >= LONG_RUN and (i2 - i1 == 0 or j2 - j1 == 0 or
                                                   abs((i2 - i1) - (j2 - j1)) >= LONG_RUN):
            warnings.append("block %d: %d words %s in one place: «%s»" % (
                n, max(i2 - i1, j2 - j1), "dropped" if i2 - i1 > j2 - j1 else "added",
                " ".join((before if i2 - i1 > j2 - j1 else after).split()[:8])))
    head, tail = _edge_verses(source, quran_index)
    return problems, warnings, {"paras": out_paras, "ratio": ratio, "changes": changes,
                                "head": head, "tail": tail}


def _edge_verses(source, quran_index):
    """The verse marker a block opens / closes with, as (s, a0, a1, w0, w1), or None."""
    src = source.strip()

    def span(m):
        words = _ayat_words(quran_index, int(m[1]), int(m[2]), int(m[3])) or []
        w0, w1 = (int(m[4]), int(m[5])) if m[4] else (1, len(words))
        return int(m[1]), int(m[2]), int(m[3]), w0, w1

    marks = list(QURAN_MARKER.finditer(src))
    head = span(marks[0]) if marks and marks[0].start() == 0 else None
    tail = span(marks[-1]) if marks and marks[-1].end() == len(src) else None
    return head, tail


def lecture_title(run):
    """(title, video URL) from data/series/<series>-playlist.tsv (episode number, video id,
    title), else the video title ingest recorded, else the caption file's name, else the slug."""
    run = pathlib.Path(run)
    timeline = json.loads((run / "work" / "timeline.json").read_text(encoding="utf-8"))
    source = timeline.get("source", "")
    series, _, nn = run.name.partition("-")
    tsv = pathlib.Path("data/series") / ("%s-playlist.tsv" % series)
    if tsv.exists() and nn.isdigit():
        for line in tsv.read_text(encoding="utf-8").splitlines():
            cols = re.split(r"\t|\\t", line)   # yt-dlp --print writes a literal \t
            if len(cols) >= 3 and cols[0].isdigit() and int(cols[0]) == int(nn):
                return (" | ".join(cols[2].split(" | ")[:2]).strip(),
                        "https://www.youtube.com/watch?v=%s" % cols[1])
    m = _YOUTUBE.search(source)
    for tsv in sorted(pathlib.Path("data/series").glob("*.tsv")) if m else ():
        for line in tsv.read_text(encoding="utf-8").splitlines():
            cols = re.split(r"\t|\\t", line)
            if len(cols) >= 3 and cols[1] == m[1]:
                return cols[2].split(" | ")[0].strip(), source
    if m:
        # "Title | Speaker" from YouTube: the title part is enough.
        return (timeline.get("title") or run.name).split(" | ")[0].strip(), source
    name = pathlib.Path(source).stem.split(" [")[0].strip()
    return (name or run.name), ""


def _stamp(t, source):
    m = _YOUTUBE.search(source or "")
    label = mmss(t)
    if not m:
        return "[%s]" % label
    return "[%s](https://www.youtube.com/watch?v=%s&t=%ds)" % (label, m[1], int(t))


_VERSE_END = re.compile(r"﴾ (\[[^\]]+\])$")


def _join(prev, nxt, verse_continues=False):
    """Join text across a block edge, closing the seam in a quotation (»+«) or in a verse
    the edge cut in two. A verse is joined only when the second marker picks up at the very
    next word (verse_continues): a gap means words were not recited, and must stay visible."""
    if prev.endswith("»") and nxt.startswith("«"):
        return prev[:-1] + " " + nxt[1:]
    m = _VERSE_END.search(prev)
    if verse_continues and m and nxt.startswith("﴿"):
        rest = nxt[1:].split("﴾ " + m[1], 1)
        if len(rest) == 2 and "﴾" not in rest[0]:
            return prev[:m.start()] + " " + rest[0] + "﴾ " + m[1] + rest[1]
    return prev + " " + nxt


def render(run, results):
    """Write output/<slug>.ar.md and output/transcript-changes.md from per-block results."""
    run = pathlib.Path(run)
    title, source = lecture_title(run)
    paras, tail = [], None
    for res in results:
        head = res.get("head")
        continues = bool(tail and head and tail[:3] == head[:3] and tail[4] + 1 == head[3])
        for i, (t, p) in enumerate(res["paras"]):
            # A block can end mid-sentence: carry on into the next block's first paragraph.
            if i == 0 and paras and not paras[-1][1].rstrip("»\"”)").endswith(tuple(_TERMINAL)):
                paras[-1] = (paras[-1][0], _join(paras[-1][1], p, continues))
            else:
                paras.append((t, p))
        tail = res.get("tail")
    head = ["<div dir=\"rtl\">", "", "# %s" % title, ""]
    if source.startswith("http"):
        head += ["[رابط المحاضرة](%s)" % source, ""]
    head += ["> تفريغٌ منقَّح من الترجمة النصية التلقائية للمقطع، لم يُراجَع بشريًّا بعد. الآيات "
             "منقولة بنصّها بالرسم العثماني (رواية حفص)، وما بين [ ] من إضافة المفرِّغ. "
             "التوقيت في أول كل فقرة يفتح المقطع عندها.", ""]
    body = ["%s %s" % (_stamp(t, source), p) for t, p in paras]
    out = run / "output" / ("%s.ar.md" % run.name)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(head) + "\n" + "\n\n".join(body) + "\n\n</div>\n", encoding="utf-8")

    lines = ["# Transcript changes — %s" % run.name, "",
             "Every place the clean transcript differs from the YouTube auto-captions, beyond "
             "spelling, hamzas and punctuation. Left: captions. Right: transcript.", ""]
    for res in results:
        for t, before, after in res["changes"]:
            lines.append("- %s <span dir=\"rtl\">%s</span> → <span dir=\"rtl\">%s</span>" % (
                _stamp(t, source), before or "∅", after or "∅"))
    (run / "output" / "transcript-changes.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return out


def check_run(run, quran_index, write=True):
    """Every block; renders the outputs when nothing failed. Returns (problems, warnings)."""
    data = _blocks(run)
    problems, warnings, results, missing = [], [], [], []
    for n in range(len(data["blocks"])):
        p, w, res = check_block(run, n, quran_index, data)
        if res is None and p and "no transcript" in p[0]:
            missing.append(n)
            continue
        problems += p
        warnings += w
        results.append(res)
    if missing:
        problems.insert(0, "no transcript for blocks %s: run the transcriber "
                           "(templates/lecture-transcriber.md)" % missing)
    if not problems and write:
        render(run, results)
    return problems, warnings


def brief(run, n, quran_index, hadith_index):
    data = _blocks(run)
    block = data["blocks"][n]
    segs = data["segments"]
    s0, s1 = block["s0"], block["s1"]
    title, _ = lecture_title(run)
    out = ["# Transcript brief — %s · block %d of %d · %s–%s" % (
        title, n, len(data["blocks"]) - 1, mmss(segs[s0]["t0"]), mmss(segs[s1]["t1"])), ""]
    before = " ".join(s["text"] for s in segs[max(0, s0 - CONTEXT_SEGS):s0])
    after = " ".join(s["text"] for s in segs[s1 + 1:s1 + 1 + CONTEXT_SEGS])
    if before:
        out += ["## Before this block (context only — the previous block transcribes it)", before, ""]
    out += ["## Captions to transcribe (all of it, in order)", ""]
    out += [s["text"] for s in segs[s0:s1 + 1]]
    out.append("")
    if after:
        out += ["## After this block (context only — the next block transcribes it)", after, ""]

    tr = pathlib.Path(run) / "work" / "translated" / ("block_%03d.json" % n)
    sentences = json.loads(tr.read_text(encoding="utf-8"))["sentences"] if tr.exists() else []
    quran, hadith = [], []
    for s in sentences:
        ref = s.get("ref") or ""
        if s.get("type") == "quran":
            for m in _QURAN_REF.finditer(ref):
                key = (int(m[1]), int(m[2]), int(m[3] or m[2]))
                if key not in quran:
                    quran.append(key)
        elif s.get("type") == "hadith":
            for m in _HADITH_REF.finditer(ref.lower().replace("ibn majah", "ibnmajah")
                                          .replace("abu dawud", "abudawud")):
                entry = hadith_index.get(m[1], m[2])
                if entry and (m[1], m[2]) not in [h[:2] for h in hadith]:
                    hadith.append((m[1], m[2], entry["arabic"]))
    if quran:
        out += ["## Qur'an the translation found here — use a marker, never type a verse", ""]
        for s, a0, a1 in quran:
            words = _ayat_words(quran_index, s, a0, a1) or []
            out.append("%d:%d-%d  " % (s, a0, a1) + " ".join(
                "[%d]%s" % (i, w) for i, (w, _) in enumerate(words, 1)))
            out.append("")
    if hadith:
        out += ["## Hadith the translation found here — spelling reference only; write what the "
                "speaker said", ""]
        out += ["%s %s: %s" % h for h in hadith]
        out.append("")
    out += ["## Write", "runs/%s/work/transcript/block_%03d.txt, then run:" % (pathlib.Path(run).name, n),
            "python -m scripts.transcript check runs/%s --block %d" % (pathlib.Path(run).name, n)]
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description="see module docstring")
    ap.add_argument("cmd", choices=("brief", "check", "words"))
    ap.add_argument("run", help="runs/<slug>, or for `words` a ref like 4:97 or 2:255-256")
    ap.add_argument("--block", type=int)
    args = ap.parse_args()
    from retrieval.quran_index import QuranIndex
    quran_index = QuranIndex.load()
    if args.cmd == "words":
        m = _QURAN_REF.fullmatch(args.run.strip())
        words = m and _ayat_words(quran_index, int(m[1]), int(m[2]), int(m[3] or m[2]))
        if not words:
            sys.exit("no such ayat: %s" % args.run)
        print(" ".join("[%d]%s" % (i, w) for i, (w, _) in enumerate(words, 1)))
        return
    if args.cmd == "brief":
        from retrieval.hadith_index import HadithIndex
        print(brief(args.run, args.block, quran_index, HadithIndex.load()))
        return
    if args.block is not None:
        problems, warnings, res = check_block(args.run, args.block, quran_index)
        if res:
            print("block %d: %.0f%% letter match, %d paragraphs, %d word changes"
                  % (args.block, res["ratio"] * 100, len(res["paras"]), len(res["changes"])))
    else:
        problems, warnings = check_run(args.run, quran_index)
        if not problems:
            print("wrote runs/%s/output/%s.ar.md" % (pathlib.Path(args.run).name, pathlib.Path(args.run).name))
    for w in warnings:
        print("WARNING: %s" % w)
    for p in problems:
        print("PROBLEM: %s" % p)
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
