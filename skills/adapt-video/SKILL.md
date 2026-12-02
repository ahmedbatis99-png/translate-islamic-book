---
name: adapt-video
description: Turn a finished, verified lecture translation into a final English YouTube
  teleprompter script for Western Muslims, in the presenter's approved style — a ledger of
  everything the lecture says, the script, an independent audit, the final script with show notes
  — with Qur'an/hadith pasted from the datasets and machine-checked and everything added marked.
  Use when the user wants an English video script, teleprompter script, YouTube adaptation or show
  notes from one of Sheikh Ahmad Al-Sayyid's lectures.
---

# Adapt a translated lecture into a final English video script

Run every command from the repo root (`cd "$(git -C "${CLAUDE_SKILL_DIR}" rev-parse --show-toplevel)"`;
other agents: resolve this file's real path, `<repo>/skills/<name>/SKILL.md`, and follow
`<repo>/AGENTS.md`), with `python` meaning `.venv/bin/python`.

One run of this skill should end in a script the presenter can record. The style is
`docs/video-manual/script-style.md`, learned from the scripts he approved; the stage briefs are in
`templates/video-adapter.md`. Everything goes in the lecture's own run, `runs/<slug>/video/`.
(The earlier nine-step process is in `docs/video-manual/English Videos Write-Up Steps and
Prompts.pdf`; its file names still export.)

## Steps

0. **The lecture is translated first.** `python -m scripts.gate runs/<slug>` must exit 0: a
   lecture run from `translate-srt`, or a transcript run (the lecture's written transcript
   translated with `translate-islamic-book`). The script starts from that verified English.
1. **Set up.** `mkdir -p runs/<slug>/video`. If the user or the editor has instructions for this
   video (an analogy, an idea to weave in, a true story of the presenter's, a cut), save them
   verbatim as `runs/<slug>/video/editor-notes.md`. A new series gets a notes file,
   `data/series/<series>.md`, with its English title, the script's names for its key terms, and
   the episode links.
2. **Ledger.** One subagent (a mid-tier model is fine), foreground:
   > You are doing stage `ledger` of runs/<slug>. Read templates/video-adapter.md and follow the
   > shared rules and that stage exactly. Work from the repo root with .venv/bin/python.

   Skim it: every enumeration of the lecture is there with its items, and the evidence table
   agrees with `python -m scripts.video scripture runs/<slug>`.
3. **Script.** A NEW subagent on the most capable model, same brief with stage `script`. It
   writes `video/plan.md` and then `video/script.md` (or `script-1.md`, `script-2.md` when the
   lecture needs parts).
4. **Audit.** A NEW subagent (mid-tier is fine; it must not be the writer), stage `audit` →
   `video/audit.md`.
5. **Final.** The most capable model again, stage `final` → `video/final.md` (or
   `part1-final.md`, `part2-final.md`, …) and `video/show-notes.md`. Then read the final
   yourself, start to finish, against the audit's must-fix list and the style file's checklist.
   If a must-fix survives, run the stage once more naming it. Do not hand over a script you have
   not read.
6. **Export.** `python -m scripts.video export runs/<slug> final` (each part in turn) and
   `… show-notes` → `runs/<slug>/output/video/`. The final is the teleprompter copy: no marks,
   each verse and hadith as its English with its reference. `… export runs/<slug> final --marked`
   writes the editor's copy beside it: additions tagged, scripture with its Arabic. Export refuses
   a file whose `check` fails.
7. **Hand over** the teleprompter copy, the editor's copy and the show notes, and say plainly
   what is in *Items to confirm before recording*: † hadith, added facts, sensitive lines kept,
   anything left out, where a story of the presenter's would fit.
8. **The editor's round.** His changes come back as notes (`video/editor-notes.md`) or as an
   edited `.md`; run stage `final` again on them. Edits made only in Word lose the scripture
   markers and cannot be checked. What he corrects more than once belongs in the style file:
   add it there, so the next script starts from it.

## Non-negotiables

- Scripture only from `python -m scripts.video scripture runs/<slug>` (the lecture's own,
  already-verified citations), trimmed to verbatim spans. `check` fails a verse or hadith that
  deviates from the datasets.
- Nothing added passes as the Sheikh's: every paragraph that is not from the lecture is marked
  `<!--ours-->`, and no personal story of the presenter's is ever invented.
- Nothing substantive is dropped silently: the ledger's core units are all in the script, or the
  omission is listed for the editor.
- The Sheikh is named in the script, and the YouTube description credits the source lecture and
  its link.
- Publishing or uploading anything is a separate action: only when the user asks.
