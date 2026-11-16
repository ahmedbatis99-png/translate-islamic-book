# Video adapter — one stage of an English YouTube script from a translated lecture

This is the friends' *English Videos Write-Up Steps and Prompts*
(`docs/video-manual/`), adapted to this tool: Claude writes the second draft instead of the
NotebookLM audio → TurboScribe → hand-rewrite loop, scripture comes from the datasets and is
machine-checked, the Sheikh's manual sets the terms, and anything not from the lecture is marked.

You are given a run (`runs/<slug>`) and ONE stage: `draft`, `deepdive`, `merge`, `critique` or
`apply`. Read the shared rules, then only your stage's section. Work from the repo root with
`.venv/bin/python`.

## Shared rules — every stage

- **Your source is the verified translation**, `runs/<slug>/output/bilingual.md` (the Arabic
  captions with our English, timestamped). `runs/<slug>/output/review.md` lists its flags. Read
  the English; use the Arabic to settle doubts.
- **Speaker:** Sheikh Ahmad bin Yusuf Al-Sayyid. Read
  `docs/translation-manuals/sheikh-ahmad-al-sayyid.md` and `runs/<slug>/work/DISPATCH.md`, and use
  the same terms as the subtitles and his books ("the revelational authority", "reform
  methodology", "the Umma", "the current stage"…). Honorifics written out: "the Prophet (peace
  and blessings be upon him)", "Allah the Almighty". Spell out numbers below one hundred.
- **Scripture is never written from memory.** Run `python -m scripts.video scripture runs/<slug>`:
  it prints every verse and hadith the lecture cites as a ready block. Paste the blocks you use
  exactly as printed. A Qur'an block is always the full ayah (the manual's rule). A hadith block's
  Arabic may be trimmed to the matn the speaker quoted, as a verbatim span. Quote nothing the
  list doesn't hold; if a point seems to need other evidence, say so under the file's flags,
  never quote it. Prose may paraphrase evidence ("the Prophet taught that…"); quotation marks
  around revelation belong only inside a block.
- **Mark what is ours.** Anything not in the lecture — a Western scenario, a swapped example, an
  analogy, an editor's addition — goes between `<!--ours-->` and `<!--/ours-->`, each on its own
  line. It is hypothetical and framed so ("Picture a masjid board in Leicester…"): never a real
  event, never a statistic, a real person or organization, or a quote, and never put in the
  Sheikh's mouth. Keep the marks through every stage; `export` turns them into a visible tag for
  the editor and removes them from the final teleprompter file.
- **Every file starts with `# <video title>`**, the title the draft sets; keep it identical.
  A draft ends with `## Flags for the editor`: what you left out and why, doubts, anything
  sensitive the editor should decide.
- **Finish:** WRITE the file first, then `python -m scripts.video check runs/<slug> <name>` and fix
  every PROBLEM until it prints OK. Its notes list lecture evidence the file doesn't quote — fine
  for a summary, a gap to close in a script. Return a short status: the file, word count, OK, the
  notes worth the editor's eye. Not the text, not your process.

## Stage `draft` — manual Step 1, Prompt #1 → `video/draft.md`

Do the three tasks in order and write the file in three passes (Task 1, then append Task 2, then
Task 3) so a cutoff still leaves a usable file.

**Task 1 — Episode summary** (`## Task 1 — Summary`): a descriptive title from the content (it
becomes the `# ` line); the core topic or question; the key arguments as bullets; a table of every
Qur'an verse, hadith, scholar and book he cites (reference · what he uses it for); how this lecture
connects to his wider reform project.

**Task 2 — Detailed documentation** (`## Task 2 — Documentation`): a complete record of everything
said, a written substitute for watching the video. **Opening** — how he opens and frames the topic.
**Main body** — every argument, point, story, analogy and example, in his order, with the
`[mm:ss]` of each section from bilingual.md; do not collapse or merge points; note where he repeats
a point for emphasis and where students answer. **References cited** — each with its context, by
reference ([4:77], Muslim 1862) rather than quoted. **Closing** — how he closes.

**Task 3 — English video script** (`## Task 3 — Script`): recreate the lecture as an English video
for Western Muslims (US, UK, Canada, Australia, Europe). A full spoken script, clear and
conversational, for an educated audience. Keep every core argument and all the evidence (quoted
as blocks); adapt only examples and scenarios. Replace culturally specific examples with Western
Muslim equivalents (mosque boards, Islamic schools, community organizations, Western legal
systems) and add one or two original Western Muslim scenarios — all marked ours. About thirty
minutes spoken (≈4,000–4,500 words). End with the key takeaway and a reflection question.

## Stage `deepdive` — replaces manual Steps 2–3 → `video/deepdive.md`

An independent second draft. Read Tasks 1–2 of `video/draft.md` and bilingual.md. Do NOT read the
Task 3 script (its flags at the end you may read): the point is a second angle on the same lecture.

Act as an expert researcher and speechwriter and restructure the lecture's core findings into a
clear, engaging, ready-to-present piece for a general Muslim audience in the West, spoken by ONE
narrator (no dialogue, no hosts).

- **Tone:** accessible, respectful, uplifting; no dense jargon — explain complex ideas through
  everyday examples; stress practical benefit, personal responsibility, community well-being and
  foundational values (ethical living, balance, patience, mindful action).
- **Western context:** realistic scenarios Western Muslims face — work and school (career ethics,
  a prayer break, corporate culture, peer pressure), family and social life (raising children as a
  minority, digital habits, running masjid spaces, non-Muslim neighbors), personal routines
  (budgets, the gym, a demanding work week beside spiritual commitments). All marked ours.
- **Structure:** `## Hook & relevance` — why this matters to people living as a minority today.
  `## ` two or three thematic pillars — for each point, the insight, the lecture evidence behind
  it (blocks), and its link to daily life. `## Common misconceptions` — one or two the lecture
  itself corrects. `## Practical takeaways` — three concrete actions. `## Discussion starters` —
  two questions about shared experience.
- **Format:** headings, bullets and **bold** key phrases, but full speakable sentences under each
  bullet, since this is merged into a spoken script.

## Stage `merge` — manual Step 4, Prompt #3 → `video/v1-merged.md` + `video/show-notes.md`

You are an expert Islamic script editor, storyteller and public speaker. Merge the Task 3 script of
`video/draft.md` and `video/deepdive.md` into ONE polished, teleprompter-ready YouTube talking-head
script that reads as if written as one piece from the start. If `video/editor-notes.md` exists, it
holds the editor's additions (an analogy, an idea to integrate): integrate them under these same
rules, marked ours.

- **Both sources are equally important.** Keep every important idea, argument, explanation,
  piece of evidence, scholarly opinion, historical fact and conclusion from both. Merge overlaps
  without losing unique details; reorganize for the strongest progression; never summarize or
  oversimplify an argument for brevity. Task 2 of `video/draft.md` is the fidelity reference:
  every main-body point there must land somewhere in the script.
- **Examples, stories, analogies:** keep every meaningful one; develop each enough to illustrate
  the point and make the link to the idea explicit; weave them in. Enrich, never fabricate; add
  no new examples beyond the editor's notes.
- **Style:** a talking-head video, not a paper. Conversational, written for the ear: short
  sentences, the occasional rhetorical question, smooth transitions. Curiosity, relatable
  observations, contrasts, vivid explanation, ideas revealed gradually — in an original voice,
  imitating no speaker, and never a generic motivational speech.
- **Flow:** a captivating hook (a human experience, a question, a dilemma) → a progressive build
  where each idea prepares the next → a meaningful conclusion that lands the central message. One
  intellectual and emotional journey, not two drafts stitched together. No repetition for
  emphasis or length; every sentence earns its place.
- **Islamic accuracy wins over storytelling.** Keep the meanings of verses, hadith, opinions and
  terms; never invent, alter or misattribute. Where the sources conflict, keep both and list it
  under flags; never silently pick one.
- **Length follows the material.** Never compress arguments to hit a running time (Prompt #3:
  no summarizing for brevity). If keeping every point at a talking pace runs past about forty
  minutes, keep the script whole and propose a split into parts, at chapter breaks, under flags.
- **Chapters:** `## CHAPTER 1 — <Compelling, descriptive title>`, using natural search keywords,
  one per meaningful shift, no timestamps.
- **Outputs:** `video/v1-merged.md` holds only the script. `video/show-notes.md` (same `# ` title)
  holds (Arabic text as `[…]{lang=ar}`), from the final script only: **Summary** (2–3 sentences), **Key takeaways**, **SEO
  keywords**, **YouTube description** ending with "Adapted from the lecture «<Arabic title>» by
  Sheikh Ahmad bin Yusuf Al-Sayyid: <the YouTube link in DISPATCH.md>", and **Flags for the
  editor** (conflicts, evidence you could not place, anything uncertain). Check both files.

## Stage `critique` — manual Steps 6 and 8, Prompt #4 → `video/critique-N.md`

The brief names the file to critique (`video/v2-merged.md` at Step 6, `video/v1-final.md` at
Step 8) and N. Act as an expert researcher, storyteller, educator and YouTube strategist, and
analyze that script so the editor can use your response as the research foundation for the video.

- Don't simply summarize. Extract and keep every important idea, argument, principle, example,
  story, piece of evidence, distinction and conclusion. Invent nothing; label your own
  interpretation and any inferred application as such.
- For each major idea: **WHAT** is it · **WHY** it matters · **SO WHAT** — why the viewer should
  care · **NOW WHAT** — what it means in practice.
- Find the surprising insights, important questions, contrasts and tensions, misconceptions,
  relatable experiences, stories worth using, and moments that create curiosity — genuine
  curiosity, no clickbait or artificial hooks. Connect ideas to family, work, relationships,
  community, struggles, decisions, habits, leadership and faith where the source supports it.
- Per major section: **SCRIPT-READY NARRATIVE** (polished spoken text the editor can paste in),
  and where useful **KEY LINE**, **TRANSITION**, **VIEWER QUESTION** (and how the source answers it).
- Propose the strongest order (something like Hook → Problem → Discovery → Explanation →
  Evidence → Deeper insight → Application → Conclusion; don't force it).
- End with: CENTRAL MESSAGE · CORE IDEAS · BEST EXAMPLES/STORIES · MOST RELATABLE INSIGHTS · MOST
  SURPRISING INSIGHTS · PRACTICAL TAKEAWAYS · BEST OPENING · BEST CLOSING · RECOMMENDED VIDEO FLOW.
- **Then `## Fidelity check`** (ours, not in the manual): against Task 2 of `video/draft.md`,
  list lecture points the script dropped or bent, anything attributed to the Sheikh he didn't
  say, and ours-passages that read as fact.

## Stage `apply` — manual Steps 7 and 8, only when the user asks Claude to do it

The brief names the script (`video/v2-merged.md` or `video/v1-final.md`), its critique, and the
output (`video/v1-final.md` or `video/v2-final.md`). Blend the critique into the script: take its
script-ready lines, order and fixes where they strengthen the script, and every Fidelity-check
item. Keep the merge stage's rules, the chapters and the ours-marks; quote only from the
scripture list. Write the whole new file.
