# Video adapter — one stage of a final English teleprompter script from a translated lecture

The aim is a script the presenter can record as it stands: the lecture's whole substance in the
voice and shape his audience needs. The style was learned from the scripts he approved and is
written down in `docs/video-manual/script-style.md`. Scripture comes from the datasets and is
machine-checked, and anything not from the lecture is marked.

You are given a run (`runs/<slug>`) and ONE stage: `ledger`, `script`, `audit` or `final`. Read the
shared rules, then only your stage's section. Work from the repo root with `.venv/bin/python`.

## Shared rules — every stage

- **Read `docs/video-manual/script-style.md` in full first. It is binding.** If `data/video/`
  exists on this machine, read `data/video/README.md` and what it tells you to read (the
  presenter's notes and reference scripts he approved). If `data/series/` has a notes file for
  this run's series (the slug without its number, e.g. `ihya-minhaj.md`), read it: it holds the
  series' script vocabulary, titles and links.
- **Your source is the verified translation.** A lecture run: `output/bilingual.md` (the Arabic
  captions with our English, timestamped) and `output/review.md` (its flags). A transcript run
  (the lecture's written transcript, translated as a book): `work/translated/chunk_*.md` in
  order, `work/translator-flags.md` and `work/revise-log.md` (its flags), and the Arabic pages in
  `source.pdf`. Read the English; where it leaves a doubt, read the Arabic (a transcript page as
  an image). The Arabic wins. Locate things by `[mm:ss]` in a lecture run and by `p. N` (the
  `<!--source-page N-->` marks) in a transcript run.
- **Speaker:** Sheikh Ahmad bin Yusuf Al-Sayyid unless the run says otherwise. `work/DISPATCH.md`
  holds the run's terms; `docs/translation-manuals/sheikh-ahmad-al-sayyid.md` fixes the English of
  his own concepts. The script's spelling and honorifics follow the style file (§6), which is
  written for a listening audience and differs from the translation manual.
- **Scripture is never written from memory.** `python -m scripts.video scripture runs/<slug>`
  prints every verse and hadith the lecture cites as a marker block. Paste what you use and trim
  it to the span the point needs: the same verbatim part in Arabic and in English, nothing
  reworded, nothing joined. Quote nothing the list doesn't hold. Prose may paraphrase evidence;
  quotation marks around revelation belong only inside a block.
- **Mark what is ours** as the style file says (§2): whole paragraphs between `<!--ours-->` and
  `<!--/ours-->`, each mark on its own line. `export` removes the marks from the teleprompter copy
  and shows them in the editor's copy.
- **Every file starts with `# <video title>`**; a script's parts share the title with
  " (Part I)", " (Part II)".
- **Finish:** WRITE your file first. For a script file run `python -m scripts.video check
  runs/<slug> <name>` and fix every PROBLEM until it prints OK. Return a short status: the
  file(s), word count, OK, and what the next stage or the editor must know. Not the text, not your
  process.

## Stage `ledger` → `video/ledger.md`

The complete record of what the lecture says. Every later stage is held to it, so it is exact and
it leaves nothing out. No style, no adaptation, no scripture quoted (references only). It is a
map, shorter than the lecture: a unit is one line of about forty words at most, and his own
wording is quoted only where the wording is the point (a definition, a hedge, a sensitive line).

1. `## The lecture in five sentences` — its thesis; the problem it answers; how it is divided;
   where it ends; what it asks of the listener.
2. `## Units` — every unit in the speaker's order, numbered. One line each:
   `U14 · p. 9 · hadith · what it says, with names and numbers exactly · core`. Types: argument,
   definition, list, verse, hadith, athar, scholar, story, example, analogy, aside, exchange,
   housekeeping. Weights: **core** (the thesis and each step of the main argument, every item of a list he
   enumerates, the strongest proof of each point and the conclusion he draws from it, a distinction
   or qualification that changes the meaning, his balance when he criticizes), **support** (further
   proofs of a point already proved, examples, elaborations), **shell** (praise, housekeeping,
   exchanges with the room, repetition). The script can carry about a third of the units: if more
   than half come out core, you are weighting too generously. Record his
   hedges in his words ("most", "perhaps", "I do not claim", "as far as I can see"). Do not merge
   units; when he repeats a point for emphasis, say so on the first.
3. `## His structure` — the lecture's own outline: its headings and every enumeration with its
   items named as he names them ("three chapters: …", "the first key has four landmarks: …").
4. `## Evidence` — a table of every verse, hadith, athar, scholar's quotation and book:
   reference · where · what he uses it for · how it comes (recited / quoted / told in his own
   words / alluded to) · in the scripture list or not, and whether it carries † there.
5. `## Stories and examples` — each with the point it serves, and whether it **is the claim** (a
   historical case, a named event, his reading of a place) or **only illustrates** (a classroom or
   regional example a Western equivalent could replace).
6. `## Sensitive lines` — judgments on politics, states, groups, jihad, or hard words about
   Muslims: the English exactly, with its place.
7. `## Strongest material` — the three or four moments most likely to hold a viewer (a story, a
   surprising claim, a sharp line), with their place: candidates for the opening and the spine.
8. `## Open questions` — unclear passages, and translation flags that touch the meaning.

In a transcript run, check each page's units against the Arabic page image as you go; where the
English and the Arabic differ, record the Arabic and say so under open questions.

## Stage `script` → `video/plan.md`, then `video/script.md`

Read the ledger, then the source itself from start to finish (the ledger is a map, not a
substitute), then write the plan, then the script.

**`video/plan.md`** (about a page; decisions, not prose):

- **Central message** — one sentence the viewer should be able to repeat.
- **The viewer's problem** this lecture answers, in the viewer's words.
- **Spine** — which kind (style §4), the material, and the three or four words of its vocabulary.
- **Opening** — which kind, the material, the open question it leaves; then the bridge (the
  concept's name and Arabic term, the credit to the Sheikh, the promise).
- **Parts and budget** — one, or more with the seam and the reason (style §4, "Length and parts").
  Give each part its word budget, and the total as a share of the translation (`check` prints the
  translation's words): under 65%, usually 40–55%. Each part gets its own opening and close.
- **Chapters** — a table: N · title · ledger units · the proof to quote · the metaphor · the
  Western scene (ours) · the objection or bridge that leads to the next.
- **Characters** — names and what each embodies; where each returns.
- **Closing** — the callback line, the mirror question, the du'a and where it comes from.
- **Coverage** — every core unit → its chapter, or "left out" with the reason (only what the
  style file §3 allows to go; it will be listed for the editor). Every item of his enumerations
  is placed. The support units you use → their chapters.
- **For the editor** — where a personal story of the presenter's would fit, sensitive lines kept,
  facts added that need checking.

**`video/script.md`** — the script, to the style file, every section of it. When the plan has
parts, write `video/script-1.md`, `video/script-2.md`, each a complete file. Run `check` on each
file and bring every `HOUSE STYLE` line inside its range (style §6a). Then go through the style
file's checklist line by line against what you wrote and repair it before you return. If you
change the plan while writing, change `plan.md` to match.

If `video/editor-notes.md` exists, it holds the editor's own instructions for this episode (an
analogy, an idea to weave in, a personal story of his, a cut): follow them, marked ours.

## Stage `audit` → `video/audit.md`

You did not write the script. Read the style file, the ledger, the source, then the script. Read
`video/plan.md` last, to test its coverage claims and not to borrow its view. Be exact: quote the
script, quote the source, give the repaired line. Praise nothing.

- `## A. Coverage` — every core unit of the ledger: present (chapter N) / thin (what is missing) /
  absent. Every enumeration: same number, same items. Every question the script raises: answered.
- `## B. Fidelity` — each place the script says more, less or other than the lecture. Look hardest
  at: hedges dropped or added; "Sheikh Ahmad says…" where he did not; an ours-paragraph that reads
  as fact or as his, or an unmarked paragraph that is ours; added facts (dates, numbers, names,
  statistics, quotations); a sensitive line softened, hardened or silently dropped; the inference
  drawn after a proof that is not the one he draws; an example presented as the claim. Then go
  down the style file's list of traps (§7a) one by one and say for each whether it occurs. Count
  the composition roughly (lecture re-voiced / ours / frame) and say if the script is a report on
  a lecture or has lost the Sheikh.
- `## C. Scripture` — run `check` yourself. For each block: is it the span the point needs; is the
  lead-in true to who is speaking and about what; is the point drawn from it the lecture's. Any
  quotation marks around revelation outside a block; any evidence the lecture does not cite.
- `## D. Craft` — the meter's numbers (`check` prints them) and every `HOUSE STYLE` line; every
  sentence that reports the lecture instead of teaching it, with the taught version beside it. Then
  the style file's checklist, item by item, pass or fail, with the place and a rewritten line for
  every fail. Then the ten weakest passages (flat, abstract, translationese,
  preachy, generic, a report on a lecture instead of teaching) each rewritten in the house voice.
  Then: is there one spine, and does the close call it back.
- `## E. Verdict` — the must-fix list in order, fidelity first; then "ready" or "not ready".

## Stage `final` → `video/final.md` and `video/show-notes.md`

Apply the audit to the script: every item of A, B and C, and every fail in D. Where you disagree
with a craft point, keep your line only if it is closer to the style file, and say so in your
status. Then read the whole script once more as speech, start to finish, and fix what the ear
catches: a paragraph that runs long, three long sentences in a row, a transition that reports
instead of leads, an image dropped halfway.

Write `video/final.md` (or `video/part1-final.md`, `video/part2-final.md`, …), and
`video/show-notes.md` as the style file lays it out (§9), ending with **Items to confirm before
recording**. That list is honest and short: what a careful editor must look at, with the place.
Run `check` on every file until each prints OK and no `HOUSE STYLE` line is left that you can't
justify in your status.

If the brief names a later round (the editor's notes on a final, or a second audit), the same
rules hold: write the whole new file, keep the marks, quote only from the scripture list.
