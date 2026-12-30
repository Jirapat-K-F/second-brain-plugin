---
name: story-judge
description: Check a The Missing Page story script (script.md) before the user approves it and before any voice or render money is spent - a pass/fail floor check of the opening (first two sentences, hook card, frame 0, background), the structure (question, reveal positions, length), the channel rules, the topic and the publish kit's YouTube SEO, every verdict backed by a quoted line, word count or % position. Use whenever a Missing Page story draft is written or rewritten, the user asks to "judge", "check", "review" or "score" a story or script, or types /story-judge. Not for finished videos (that is youtube-short-reviewer).
model: sonnet
---

# story-judge

A **floor check**, not a quality score. It catches the script mistakes that measurably lose viewers, so they are fixed while they cost nothing.

Why it is shaped like this (blind backtest 2026-11-28, vault `20-Research/story-script-judging-methods.md`):
- It reliably catches **broken openings**: every S01 part (setup / "you know how this ends" / "last time" first) came out at the bottom, as in real stayed-to-watch (40-50% vs 50-66%).
- It was **too loose** (33 Shorts compared 2026-12-30): Bluebeard, Banshee and Baba Yaga all got PASS and came out among the weakest. The opening and background checks below are stricter since then.
- It **cannot rank scripts that already pass**. Among S02-S08 the judge's ranking was ≈ random vs real numbers (S07 judged best, really worst). So never give a 0-100 score, never predict a stayed-to-watch %, and never tell the user a passing script "will do well".

## Where things are
- The Missing Page folder: `C:\Users\jirap\Desktop\Personal\vdo\missing-page` (Cowork: `$HOME/mnt/vdo/missing-page` via `device_bash`). Channel rules: `CLAUDE.md` (read it: the "Writing rules for new Shorts" are the source of the checks below; audience, tone, holiday rules may have changed since this skill was written).
- Script: `stories\sNN-slug\script\script.md` (the user names it; otherwise the newest draft).
- **New Shorts only.** Finished videos, their scripts, kits and renders stay as they are (user, 2026-12-30): never re-check one to change it. Long videos: use only the checks that fit, their opening and length rules differ.
- Log: `story-check-log.md`.
- Helper: `scripts/story_lines.py` in this skill (copy it if it isn't reachable from the machine with the script).

## 1. Measure
`python <skill>/scripts/story_lines.py <script.md> [--part N]` prints every spoken line with its word count and the % position and second where it starts, the first two sentences with their word counts, total words and an estimated length. Use those numbers as the evidence for every position item below. Multi-part stories: run it once per part and judge each part as if the viewer never saw the others. A clip cut from a long film is judged the same way, on its own opening.

## 2. Check (each item PASS / FIX / WARN, with evidence)
FIX = must change before approval. WARN = the user's call. Quote the line number and text for every verdict.

**Opening** (the part that decides stayed-to-watch)
| # | Check | FIX when |
|---|---|---|
| O1 | The first **sentence** states the title's strange idea in **≤ 8 words**. Strongest: it denies what the viewer expects. A strange / forbidden act or a rule also works | over 8 words; opens on a place or source ("In Ireland…", "In the tale…"); setup, a greeting, "you know this story", "previously" / "last time"; or the strangeness only arrives later |
| O5 | The second **sentence** adds a new clue or a bigger cost (seconds 3-8 are where the most viewers leave, in every Short) | it is background, a custom, or who / where |
| O2 | Hook card (on screen at 0 s) carries the first sentence's words | missing, or says something the first sentence doesn't (WARN if it means the same in other words) |
| O3 | Cold open: at frame 0 the person and the strange thing are in the picture together, already moving, showing what line 1 says; the voice starts by ~0.3 s | not written, a book / title / establishing shot, or it shows something else than line 1 (WARN if static, one of the two is missing, or the voice starts late: evidence for this one is weaker) |
| O4 | An open question (why / what is it / what happens) is set by line 3, and the viewer always has one open: when it is answered before 50%, a new one is set within the next 2 lines | no question, or one answered before 50% with nothing new taking over |

**Structure** (watch-through; the S06 recap lost viewers at 7-21 s even though its opening held). Only WARN here except where stated: the backtest showed these positions don't separate good from bad scripts yet.
| # | Check | WARN when |
|---|---|---|
| S1 | Background (the known tale, place, custom): one line, ≤ 10 words, after second 8 | > 10 words or > 1 line (**FIX** if any of it comes before second 8) |
| S2 | The big question near halfway | outside 40-60%, or none |
| S3 | The reveal (what the change really is) at about 70% | outside 65-75% |
| S4 | Length from the helper: about 63 s, ~200 words | estimate outside 61-66 s (tempo 1.0-1.2 rescues ±8%); **FIX** if > 250 or < 180 words |
| S5 | The last line leads back into the first (quote both, read them in a row). Not for a series part that ends on a cliffhanger | it doesn't |
| S7 | One short line repeats in the middle, and the cost is bigger each time (quote each) | none |
| S6 | No line over ~20 words (helper flags `<-- long`) | WARN |

**Channel rules** (from `CLAUDE.md`; re-read it, it wins over this list)
| # | Check | FIX when |
|---|---|---|
| R1 | One change to a public-domain tale, statable in one sentence (write it); the source is named; nothing invented is called "the real original" | no source, or invented history presented as real |
| R2 | An adult fear is central (parenthood, marriage, guilt, ageing, debt / bargains, being replaced, lying to protect family); a woman makes the key choice | neither (WARN if only one) |
| R3 | Eerie or sad, not gross; no gore, no jump scare; holiday rules (Christmas week = eerie setup, warm landing; religious holidays: twist the folk characters, never the faith) | any breach |
| R4 | Two people, one promise or secret, one object (a guess being tested, so never FIX). First-listen clarity: ≤ 2 named characters; no unclear he / she; long foreign names said ≤ 2 times (TTS and Whisper trip on them: Rumpelstiltskin) | WARN |
| G | Gate: character sheet, animation per line (what MOVES on every line), cold open | anything missing (the user's approval rule) |

**Topic + packaging** (our mistakes, found 2026-11-28: every single-part Short stopped at ~1.1K feed impressions / ~1.2K views with 54.7% stayed-vs-swiped, and vidIQ's Actionable SEO score was 3/50 with ~8 characters of tags; vault `20-Research/claude-shorts-view-plateau-analysis.md`)
| # | Check | Verdict |
|---|---|---|
| T1 | Topic: Japanese, other Asian or Greek stories before another famous European fairy tale (the weakest group). Viewer requests and outlier-backed topics count too (`20-Research/missing-page-niche-outliers.md`). That Japanese and promise stories win is a guess from 2 videos: log it as a test, don't promise it | WARN when it is a famous European fairy tale |
| T2 | Name the tale's highest-volume search phrase (usually "<name> story", e.g. "aswang story" ~550K/mo, "yuki onna story" ~13K/mo). Use vidIQ keyword research when credits allow (5 each), else write "unchecked" | WARN if none named |
| T3 | YouTube title = the first sentence (a short second one may join), then ` \| ` and the story's name with the T2 phrase: "He Promised Not to Look. She Left the Door Open \| The Crane Wife Story" | **FIX** if it says something else than the first sentence or lacks the story's name |
| K1 | Only when `publish\publish-kit.md` exists: the YouTube section has a `**Tags**` block (12-16 tags, 220-450 of 500 chars: tale name, "<name> story", folklore / author, 2-3 broad genre terms, `the missing page`), the title passes T3, and the T2 phrase is in the description's second line. No hashtag under 750 searches as the main keyword | **FIX** if the tags block is missing; WARN for the rest |

## 3. Verdict
- **PASS**: no FIX. Say plainly that a pass only means no known mistake: among passing scripts the script alone did not predict which one viewers kept.
- **FIX**: list each FIX with a rewritten line (keep the voice: short phrases split by `/`, ~same word count). Don't rewrite the whole story.
- WARNs: one line each; the user decides.

## 4. Save
- Write `script\story-check.md` next to the script: date, verdict, the helper table, the check table with evidence, the suggested rewrites.
- Add a line under the script.md `Status:` line: `Story check YYYY-MM-DD: PASS | FIX (O1, S3) — see story-check.md`.
- K1 fixes go straight into the publish kit (it is text, no cost); say which lines changed.
- Add one row to `story-check-log.md` (date, story, verdict, failed / warned items, blank columns for real stayed-to-watch and avg % viewed). `update-stats` / the user fill those later.
- Re-check after every rewrite and update the same files.

## 5. Calibrate
When a story's real stayed-to-watch and % watched are known, add them to the log. **Hit = at least 70% stayed and at least 65% watched.** Ignore views: most Shorts stop at 1,000-1,600 whatever their quality. Every ~10 new rows, look at whether FIX / WARN stories really did worse. Propose dropping checks that don't separate, or new checks from new drop-off curves (a drop at second X → which line is there?). Change this skill only after the user agrees (bump the plugin version, the user commits + pushes).

## Rules
- No evidence, no verdict. "Weak hook" must quote line 1 and name the pattern it lacks.
- Name what works too (the strongest line, the best image).
- If you wrote the script in this same session, still judge only from the quoted text and the helper numbers, not from what you meant.
- Never voice, render, post or delete anything. Never print `.env` keys.
