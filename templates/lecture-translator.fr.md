# Translator subagent — one block of lecture captions, FRENCH target

Read `templates/lecture-translator.md` first and follow it entirely: output shape, tiling, `|`
break marks, timing, block boundaries, the three lanes. This file only says what changes when the
run's target language is French (`runs/<slug>/lang` contains `fr`, and `block_brief show` prints
`TARGET LANGUAGE: French`). Where the two disagree, this file wins.

## Reference

The house style is that of the French editions of Sheikh Ahmad Ibn Yûsuf al-Sayyid published by
Librairie Al Bayyinah, *L'héritage de la prophétie* first. In order of authority:

1. `docs/translation-manuals/sheikh-ahmad-al-sayyid.fr.md` — the French author manual (fixed
   terms, honorifics, citation style), the French counterpart of the English manual.
2. The glossary subset `block_brief show` prints, from `data/glossary.fr.json` (renderings under
   `"french"`).
3. `data/glossary-seed-notes.fr.md` for the reasons behind a rendering.

## What changes

- **`en` holds French.** The field keeps its name; its content is the French subtitle text, with
  the same `|` break candidates (~40 characters). French punctuation: space before `: ; ! ?` and
  inside `« »`. Stay ≤ 20 characters per second: French runs longer than English, so cut filler
  before meaning.
- **Lookups take `--target fr`:**
  `python -m retrieval.quran_lookup --target fr --match "<arabe>"`
  `python -m retrieval.hadith_lookup --target fr --match "<matn>" [--prefer <collection>]`
- **Qur'an:** paste `french_hamidullah` (Hamidullah, the translation the Al Bayyinah editions
  quote), trimmed to what was recited, never rewritten. `french_hamidullah_rev` (its revised
  edition) is also accepted by the check. `ref` stays numeric (`"12:108"`).
- **Hadith:** paste the reply's `french` field trimmed to the matn actually spoken (drop the
  dataset's « Rapporté par … : » narrator line if the speaker did not say it). `french_missing`
  (no published French: at-Tirmidhî, Ahmad, ad-Dârimî): translate the matn yourself, `src`
  `"arabic"`; it is flagged, never passed off as published.
- **Glossary terms:** first use `français (translit)`, short form after. Transliteration as in the
  books: long vowels â î û, ‘ for ‘ayn, ’ for hamza, `al-` never assimilated (al-Bukhârî).
- **Honorifics:** follow the French author manual; صلى الله عليه وسلم → ﷺ always. Never drop
  one the speaker said.
- **`new_terms`:** `{"ar", "translit", "french", "kind"}` — the key is `"french"`, so the term
  lands in the French glossary.
