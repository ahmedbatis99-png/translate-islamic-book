"""The fixed renderings a translation manual requires, and the marks that colour them.

A translator wraps each fixed rendering as `[the rising generation]{.mark}`. pandoc turns that into
a yellow highlight in the .docx (and so in the Google Doc), which tells an editor the wording is
fixed across the books; the HTML and PDF show it as plain text.

The list is the manual's "## Fixed terminology" tables, so a row added there is fixed for every
later book. A run opts in with `"fixed_terms": "<manual path>"` in its glossary's `book` block;
books made before this have no such field and are not checked.
"""
import os
import re

_REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_MANUALS = os.path.realpath(os.path.join(_REPO_ROOT, "docs", "translation-manuals"))
MARK = re.compile(r"\[([^\[\]]*)\]\{\.mark\}")
_BROKEN_MARK = re.compile(r"\{\s*\.?\s*mark\w*\s*\}")
_SECTION = re.compile(r"^## Fixed terminology\s*$(.*?)(?=^## |\Z)", re.M | re.S)
_ROW = re.compile(r"^\|\s*[^|]*[؀-ۿ][^|]*\|([^|]+)\|\s*$", re.M)   # Arabic | English
_ARTICLE = re.compile(r"^(?:the|an?) ")


def unmark(text):
    return MARK.sub(r"\1", text)


def _stem(word):
    if word.endswith("ies"):
        return word[:-3] + "y"
    return word[:-1] if word.endswith("s") and not word.endswith("ss") else word


def _norm(text):
    """Case, plural, possessive, hyphen and apostrophe differences folded away."""
    text = re.sub(r"['’]s\b", "", text.casefold())
    return " ".join(_stem(w) for w in re.findall(r"\w+", re.sub(r"['’‘ʿʾ]", "", text)))


def _key(text):
    return _ARTICLE.sub("", _norm(text))


def load(path):
    """{normalized form: form as the manual writes it}. A `;` separates alternatives, a
    parenthesis is a usage note, and a title may be cited by the part before its colon.
    Only a file in docs/translation-manuals is read (OSError or ValueError otherwise)."""
    full = os.path.realpath(os.path.join(_REPO_ROOT, path))
    if os.path.dirname(full) != _MANUALS:
        raise ValueError("not in docs/translation-manuals")
    with open(full, encoding="utf-8") as f:
        section = _SECTION.search(f.read())
    forms = {}
    for cell in _ROW.findall(section.group(1) if section else ""):
        for form in re.sub(r"\([^)]*\)|\*", "", cell).split(";"):
            for f in (form, form.split(":")[0]):
                if _key(f):
                    forms.setdefault(_key(f), f.strip())
    return forms


def check(name, text, prose, forms):
    """(problems, warnings) for one chunk. `prose` is `text` without its scripture blocks."""
    problems, warnings = [], []
    if _BROKEN_MARK.search(MARK.sub("", text)):
        problems.append("%s: malformed {.mark} (the form is [words]{.mark}, no space, no brackets "
                        "inside)" % name)
    if len(MARK.findall(text)) != len(MARK.findall(prose)):
        problems.append("%s: {.mark} inside a scripture block" % name)
    marked = MARK.findall(prose)
    if not forms:
        if marked:
            problems.append("%s: {.mark} used but the glossary's book block sets no fixed_terms"
                            % name)
        return problems, warnings
    for words in sorted(set(marked)):
        if _key(words) not in forms:
            warnings.append("%s: marked as fixed but not a fixed rendering: '%s'" % (name, words))
    # ponytail: only renderings of two words or more can be found unmarked; "central" or
    # "development" are ordinary English too, so those rest on the translator and reviser.
    rest = " %s " % _norm(MARK.sub(" 0 ", prose))      # 0: keeps its two sides apart
    for key in sorted((k for k in forms if " " in k), key=len, reverse=True):
        n = rest.count(" %s " % key)
        if n:
            rest = rest.replace(" %s " % key, " 0 ")
            warnings.append("%s: fixed rendering not marked (x%d): '%s'" % (name, n, forms[key]))
    return problems, warnings
