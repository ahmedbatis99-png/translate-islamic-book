"""Target languages: which dataset translations, glossary and file names a run uses.

English is the default and behaves exactly as before. A run in another language records it
in ``<run>/lang`` (one line, e.g. ``fr``), written by ``scripts.ingest_video --target`` or
``scripts.post init --target``; every later command reads it from there. The lookup CLIs a
translator calls take ``--target`` (or ``$TRANSLATE_TARGET``) instead, since they have no run.

Arabic is never translated by these settings: only the published translation pasted beside
a verse or hadith, and the prose the translator writes, change language.
"""
import os
import pathlib

DEFAULT = "en"

LANGS = {
    "en": {
        "name": "English",
        # Qur'an translations, primary first: {marker `tr` name: dataset edition}
        "quran": {"saheeh": "eng-ummmuhammad", "clear": "eng-mustafakhattaba"},
        "hadith_prefix": "eng",
        "hadith_fixes": "english-fixes.json",
        "glossary": "data/glossary.json",
        "changelog": "data/glossary-changelog.md",
        "srt_suffix": ".en.srt",
        "own_rendering_note": "English is the translator's own rendering.",
        "narrated_by": "Narrated by",
    },
    "fr": {
        "name": "French",
        # Hamidullah, as in the Al Bayyinah editions of al-Sayyid (183 of 231 verses they
        # quote are closest to it); its revised edition is the accepted second reading.
        "quran": {"hamidullah": "fra-muhammadhamidul", "hamidullah_rev": "fra-muhammadhameedu"},
        "hadith_prefix": "fra",
        "hadith_fixes": "french-fixes.json",
        "glossary": "data/glossary.fr.json",
        "changelog": "data/glossary-changelog.fr.md",
        "srt_suffix": ".fr.srt",
        "own_rendering_note": "traduction du traducteur, non tirée d'une traduction publiée.",
        "narrated_by": "Rapporté par",
    },
}


def get(code=None):
    """The settings for a language code (None = $TRANSLATE_TARGET, else English)."""
    code = code or os.environ.get("TRANSLATE_TARGET") or DEFAULT
    if code not in LANGS:
        raise SystemExit("unknown target language %r (known: %s)" % (code, ", ".join(sorted(LANGS))))
    return dict(LANGS[code], code=code)


def of_run(run_dir):
    """The run's target language code: <run>/lang, else English."""
    path = pathlib.Path(run_dir) / "lang"
    if path.exists():
        code = path.read_text(encoding="utf-8").strip()
        if code:
            get(code)   # validate
            return code
    return DEFAULT


def for_run(run_dir):
    return get(of_run(run_dir))


def set_for_run(run_dir, code):
    """Record a run's target language. English writes nothing, so English runs look as before."""
    get(code)
    path = pathlib.Path(run_dir) / "lang"
    if code == DEFAULT:
        if path.exists():
            path.unlink()
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(code + "\n", encoding="utf-8")


def srt_name(run_dir):
    run_dir = pathlib.Path(run_dir)
    return run_dir.name + for_run(run_dir)["srt_suffix"]


def rendering(val):
    """A glossary entry's rendering in whichever language it is written (french/english)."""
    if isinstance(val, str):
        return val
    return val.get("french") or val.get("english") or ""
