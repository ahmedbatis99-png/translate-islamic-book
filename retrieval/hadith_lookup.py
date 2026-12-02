"""High-level hadith retrieval + JSON CLI (called by translation subagents)."""
import argparse
import json

from .hadith_index import HadithIndex

_INDEX = {}


def _index(target=None):
    from .lang import get
    code = get(target)["code"]
    if code not in _INDEX:
        _INDEX[code] = HadithIndex.load(target=code)
    return _INDEX[code]


def match(arabic_query, min_conf=0.6, prefer=None, target=None):
    """matched:true + the entry, or matched:false — with `nearest` (the best
    sub-threshold candidate) when one exists, so a subagent can correct its
    reading of the page instead of retrying blind."""
    from .lang import get
    lang = get(target)
    r = _index(target).match(arabic_query, min_conf=0.0, prefer=prefer)
    if r is None:
        return {"matched": False}
    if r["confidence"] < min_conf:
        return {"matched": False,
                "nearest": {"collection": r["collection"], "number": r["number"],
                            "confidence": r["confidence"],
                            "arabic": r["arabic"][:200]}}
    out = dict(r, matched=True)
    if lang["code"] != "en":
        # Name the field for what it holds: the published translation in the run's language.
        name = lang["name"].lower()
        out[name] = out.pop("english")
        if not out[name].strip():
            out["%s_missing" % name] = (
                "no published %s translation in the dataset for this hadith — render the "
                "matn yourself and mark the block src=arabic" % lang["name"])
        return out
    if not r["english"].strip():
        out["english_missing"] = ("no published English in the dataset for this hadith — "
                                  "render the matn yourself and mark the block src=arabic")
    elif "�" in r["english"]:
        out["english_warning"] = ("dataset English contains U+FFFD replacement "
                                  "characters — paste verbatim and flag for review")
    return out


def main(argv=None):
    p = argparse.ArgumentParser(description="Match an Arabic hadith matn to the dataset.")
    p.add_argument("--match", required=True)
    p.add_argument("--min-conf", type=float, default=0.6)
    p.add_argument("--prefer", default=None, metavar="COLLECTION",
                   help="the collection the AUTHOR cites (takhrij) — wins ties; "
                        "an unbundled collection is a harmless no-op")
    p.add_argument("--target", default=None,
                   help="target language of the run: en (default) or fr; also $TRANSLATE_TARGET")
    args = p.parse_args(argv)
    print(json.dumps(match(args.match, args.min_conf, prefer=args.prefer, target=args.target),
                     ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
