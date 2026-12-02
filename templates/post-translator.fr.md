# Translator — one social post, FRENCH target

Read `templates/post-translator.md` first and follow it entirely. This file only says what
changes when the run's target language is French (`runs/<slug>/lang` contains `fr`, written by
`python -m scripts.post init runs/<slug> --target fr ...`). Where the two disagree, this file wins.

Reference, in order: `docs/translation-manuals/sheikh-ahmad-al-sayyid.fr.md`, the glossary subset
`init` printed (from `data/glossary.fr.json`), then `data/glossary-seed-notes.fr.md` — all built
on the Librairie Al Bayyinah editions of Sheikh Ahmad Ibn Yûsuf al-Sayyid.

## What changes

- **Write French** in `work/post.md`, French typography (space before `: ; ! ?`, « »).
- **Qur'an** — `python -m retrieval.quran_lookup --target fr --match "<arabe>"`, then:
  ```
  <!--quran s=<surah> a=<a0>-<a1> tr=hamidullah-->
  ARABIC [REF_AR]
  ( FRENCH_HAMIDULLAH ) (<surah> : <a0>)
  <!--/quran-->
  ```
  Paste `french_hamidullah` verbatim (trimming is fine, rewriting is not), or
  `french_hamidullah_rev` with `tr=hamidullah_rev`.
- **Hadith** — `python -m retrieval.hadith_lookup --target fr --match "<matn>"`, then:
  ```
  <!--hadith coll=<coll> num=<num> conf=<confidence> src=dataset-->
  «ARABIC»
  « FRENCH » (Rapporté par <collection> n° <numéro>)
  <!--/hadith-->
  ```
  Collections as in the books: al-Bukhârî, Muslim, Abû Dâwud, al-Tirmidhî, al-Nasâ’î, Ibn Mâjah,
  Mâlik. `french_missing`: render the matn yourself, `src=arabic`; it is marked † with the note
  « traduction du traducteur, non tirée d'une traduction publiée ».
- **New terms** in `work/new_terms.json` with the key `"french"`.
