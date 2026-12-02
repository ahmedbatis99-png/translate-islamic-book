"""High-level Quran retrieval + JSON CLI (called by translation subagents)."""
import argparse
import json

from .quran_index import QuranIndex
from .refs import format_quran_ref_ar, format_quran_ref_en

_INDEX = {}


def _index(target=None):
    from .lang import get
    code = get(target)["code"]
    if code not in _INDEX:
        _INDEX[code] = QuranIndex.load(target=code)
    return _INDEX[code]


def format_quran_ref_fr(s, a0, a1=None):
    """The Al Bayyinah French style: (8 : 62), (2 : 255-256)."""
    return "(%d : %s)" % (s, a0 if a1 is None or a1 == a0 else "%d-%d" % (a0, a1))


def lookup(arabic_query, translation="saheeh", target=None):
    idx = _index(target)
    spans, total = idx.identify_spans(arabic_query)
    if not spans:
        out = {"matched": False}
        near = idx.nearest(arabic_query)
        if near:
            # No verbatim span (usually one misread word): show the closest ayat so
            # the caller can correct its reading instead of retrying blind.
            out["nearest"] = [
                {"surah": s, "ayah": a, "score": sc, "arabic": idx.get_verse(s, a)["arabic"]}
                for s, a, sc in near]
        return out
    s, a0, a1 = spans[0]
    verses = [idx.get_verse(s, a) for a in range(a0, a1 + 1)]
    if "saheeh" not in idx.translations:
        # Another target language: its translations under "<language>_<tr name>", the
        # first being the one to paste (marker tr=<name>).
        from .lang import get
        lang = get(target)
        out = {"matched": True, "surah": s, "ayah_start": a0, "ayah_end": a1,
               "coverage": 1.0, "n_locations": total,
               "locations": [{"surah": s2, "ayah_start": b0, "ayah_end": b1,
                              "ref": format_quran_ref_fr(s2, b0, b1)} for s2, b0, b1 in spans],
               "locations_truncated": total > len(spans),
               "arabic": " ".join(v["arabic"] for v in verses),
               "tr": idx.primary}
        for name in idx.translations:
            out["%s_%s" % (lang["name"].lower(), name)] = " ".join(v[name] for v in verses)
        out["ref"] = format_quran_ref_fr(s, a0, a1)
        out["ref_ar"] = format_quran_ref_ar(s, a0, a1)
        return out
    return {
        "matched": True,
        "surah": s, "ayah_start": a0, "ayah_end": a1, "coverage": 1.0,
        # A repeated (mutashabih) phrase exists at every location below; the FIRST is
        # only a default — the author's citation or the context must pick when n > 1.
        "n_locations": total,
        "locations": [{"surah": s2, "ayah_start": b0, "ayah_end": b1,
                       "ref_en": format_quran_ref_en(s2, b0, b1)}
                      for s2, b0, b1 in spans],
        "locations_truncated": total > len(spans),
        "arabic": " ".join(v["arabic"] for v in verses),
        "english_saheeh": " ".join(v["saheeh"] for v in verses),
        "english_clear": " ".join(v["clear"] for v in verses),
        "ref_en": format_quran_ref_en(s, a0, a1),
        "ref_ar": format_quran_ref_ar(s, a0, a1),
    }


def main(argv=None):
    p = argparse.ArgumentParser(description="Identify + retrieve Quran verse(s) from Arabic.")
    p.add_argument("--match", required=True, help="Arabic quotation to identify")
    p.add_argument("--target", default=None,
                   help="target language of the run: en (default) or fr; also $TRANSLATE_TARGET")
    args = p.parse_args(argv)
    print(json.dumps(lookup(args.match, target=args.target), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
