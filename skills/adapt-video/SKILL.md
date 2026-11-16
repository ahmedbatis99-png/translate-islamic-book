---
name: adapt-video
description: Turn a finished, verified lecture translation into an English YouTube talking-head
  teleprompter script for Western Muslims — summary, full documentation, two independent drafts,
  merge, critique — following the friends' English Videos Write-Up manual, with Qur'an/hadith
  pasted from the datasets and machine-checked and added scenarios marked. Use when the user wants
  an English video script, teleprompter script, YouTube adaptation or show notes from one of
  Sheikh Ahmad Al-Sayyid's lectures.
---

# Adapt a translated lecture into an English video script

Run every command from the repo root (`cd "$(git -C "${CLAUDE_SKILL_DIR}" rev-parse --show-toplevel)"`;
other agents: resolve this file's real path, `<repo>/skills/<name>/SKILL.md`, and follow
`<repo>/AGENTS.md`), with `python` meaning `.venv/bin/python`.

The process is the friends' *English Videos Write-Up Steps and Prompts*
(`docs/video-manual/`), with Steps 2–3 (NotebookLM audio → TurboScribe → hand rewrite) replaced by
a Claude-written second draft. The prompts live in `templates/video-adapter.md`, one section per
stage. Everything goes in the lecture's own run, `runs/<slug>/video/`.

## Steps

0. **The lecture is translated first.** `python -m scripts.gate runs/<slug>` must exit 0 (run
   `translate-srt` if not). The scripts start from that verified English.
1. **Set up.** `mkdir -p runs/<slug>/video`. If the user has extra instructions for this video
   (an analogy to add, an idea to integrate — the manual's page-10 kind), save them verbatim as
   `runs/<slug>/video/editor-notes.md`.
2. **Draft (Step 1).** One subagent (Sonnet), foreground:
   > You are doing stage `draft` of runs/<slug>. Read templates/video-adapter.md and follow the
   > shared rules and that stage exactly. Work from the repo root with .venv/bin/python.
3. **Deep dive (replaces Steps 2–3).** A NEW subagent, same brief with stage `deepdive`. It must
   not be the drafter: the second angle is the point.
4. **Merge (Step 4).** A new subagent, stage `merge`. Then read `v1-merged.md` yourself against
   Task 2 of `draft.md`: dropped points, ours-passages that read as fact. Re-run the stage with
   the gaps named if it fell short.
5. **Export for the editor.** `python -m scripts.video export runs/<slug> draft`, `… deepdive`,
   `… v1-merged`, `… show-notes` → `runs/<slug>/output/video/<manual's name> <title>.docx`.
   Export refuses a file whose `check` fails.
6. **Editor (Step 5).** The user's editor revises the script and saves it as
   `runs/<slug>/video/v2-merged.md` — in the .md: the Word file drops the scripture markers, so
   edits made there can't be checked.
7. **Critique (Step 6).** A subagent, stage `critique`, on `video/v2-merged.md` → `critique-1.md`;
   export it. Applying it (Step 7 → `v1-final.md`) is the editor's job, or stage `apply` when the
   user asks Claude to do it.
8. **Critique again (Step 8).** Stage `critique` on `video/v1-final.md` → `critique-2.md`; the
   editor (or stage `apply`) makes `v2-final.md`.
9. **Final.** `python -m scripts.video check runs/<slug> v2-final` until OK, then export it: the
   final file loses the ours-tags and reads as clean teleprompter text. Hand the user every .docx in
   `output/video/` (manual Step 9: the full set for review), and say plainly what the checks
   flagged: † hadith, lecture evidence the script dropped, the show notes' editor flags.

## Non-negotiables

- Scripture only from `python -m scripts.video scripture runs/<slug>` (the lecture's own,
  already-verified citations; full ayat per the Sheikh's manual). `check` fails a verse or hadith
  that deviates from the datasets.
- Nothing added passes as the Sheikh's: every scenario, swapped example, analogy and editor
  addition is marked `<!--ours-->` until the final export.
- The YouTube description credits the source lecture and its link.
- Publishing or uploading anything is a separate action: only when the user asks.
