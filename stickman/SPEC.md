# Stickman Shorts: automated, and learning from its own stats

Goal: one new stickman Short a day from GitHub Actions, no manual work, each one written with what earlier videos taught us. Owner picked this look on 2026-12-29 from the `emu_war` and `ocean_dive` samples.

## What already exists on this branch (tested)
| File | Does |
|---|---|
| `engine.py` | skia frames piped to ffmpeg, captions, lip sync mouth, easing, text, gradients |
| `cast.py` | reusable cast and sets: `guy` (talking stickman), `emu`, outback, tags, props |
| `voice.py` | script JSON to voice, word times and mouth shapes (Rhubarb). Kokoro offline, or Andrew with `TTS_BACKEND=edge_tts` (NOT tested yet, no network where it was written) |
| `finish.py` | joins parts, adds a synthesised music bed, sets loudness. No sound effects, owner rule |
| `scenes/*.py`, `scenes/*.json` | the two approved samples. They are the quality bar and the examples Opus copies from |
| `learn.py` | real YouTube stats to `lessons.md`, 5 tests |

Run one: `python -m stickman.voice stickman/scenes/emu_war.json`, then `python -m stickman.scenes.emu_war`, then `python -m stickman.finish emu out.mp4`. Stills: `python -m stickman.scenes.emu_war still 0 3 8`.

## Status 2026-12-29
Live. Queue with fixed publish times (`assets/promo/stickman/manifest.json`), uploaded as scheduled videos by `stickman-daily.yml` twice a day. Slots 13:00, 17:00, 21:00 UTC. New videos are added with `python -m stickman.enqueue`. Kit of props in `kit.py`. One fixed narrator, locked in `cast.py`. Retention per line in `retention.py`, lessons in `learn.py`. Below is the original plan, kept for the gates and the Mozuk part.

## Phase 0: get uploads working again (do this first)
1. No upload since 2026-12-06. Merge the Commons width fix (1600 to 1920, only standard widths are served now). Also change `pipeline/wikimedia.py` from 1080 to 1280.
2. Since 2026-12-18 runs create no video row at all. Read the Actions logs, find the cause, fix it.
3. Alert when 2 daily runs in a row upload nothing. A 3 week silence must not happen again.

Done when: 3 daily runs in a row upload.

## Phase 1: can Opus write a scene alone? (the real gate)
The engine is proven. A scene written with no human in the loop is not.

`stickman/make.py <topic>` does:
1. **Script** (Opus 5.6, `claude-opus-5-6`): 6 to 7 lines, 55 to 80 words, 22 to 35 s. First line is the wild claim. Last line is a finished sentence (owner, 2026-12-29: mid-thought endings feel cut off). Input: `lessons.md`, `config/persona.md`, the last 30 topics.
2. **Facts**: every number needs a source URL saved in the JSON. No source, no line.
3. **Voice**: `voice.py`. Fail if the word match is under 80%.
4. **Scene** (Opus): writes `scenes/<slug>.py` from the word times, `cast.py` and the two samples. One shot or more per line, the stickman talks on screen in every line.
5. **Look**: render 12 stills to one sheet, Opus looks at it and fixes. Max 3 rounds.
6. **Checks in code**: runs without error, right length, frame 0 has a face and a headline, no black borders, captions not covering the mouth, something changes at least every 2.5 s.
7. **Fallback**: if it fails after 3 rounds, skip and log it. Never upload a weak one.

New characters and props go into `cast.py`, so the library grows and later videos get faster and stay consistent.

**Gate G1:** 5 topics, no human help. Owner watches all 5. Go on only if at least 4 are good enough to post. Write down the usage each one cost.

## Phase 2: GitHub Actions
New workflow `stickman-daily.yml`, two jobs:
- **make**: writes and renders. Holds only `CLAUDE_CODE_OAUTH_TOKEN`. It runs code that a model wrote, so it must never see the YouTube secrets. `permissions: contents: read`. Hands over the mp4 and metadata as an artifact.
- **upload**: downloads that artifact and uploads with the existing code. Holds the YouTube secrets, runs no generated code, uses the `faceless-shorts-state-writer` concurrency group.

Cache the voice, Rhubarb and ASR downloads. Pin actions by SHA like the other workflows. First 7 videos upload as private for the owner to approve, then switch to scheduled.

## Phase 3: learning
Store for every video in `style_json`: `traits` (topic, hook type, setting, character, length, ending) and `lines` (start and end of each spoken line).

Two signals, very different speed:
1. **Where people leave** (fast). `stats.fetch_retention_curve()` plus `learn.line_drops()` gives the audience lost on each line. Opus reads the worst line of the last 10 videos and must say what it changed.
2. **Views** (slow). `learn.score_traits()`. Views are so noisy (log sd about 1.3) that proving a 2x effect takes about 57 videos per side, and 1.5x about 166. So a trait stays a "guess" until its likely range clears zero. Do not lower that bar.

70% of videos follow the rules, 30% test one new thing. Run `learn.py` weekly after the stats sync and commit `lessons.md`.

What the existing 322 uploads already say: food gets about 1.5x the views, programming about 0.77x. Everything else is still a guess. So start with **food and food history told by the stickman**.

## Phase 4: Mozuk
Mozuk remembers Claude Code sessions. It does not read YouTube stats, so it is not the learner. `learn.py` is. They connect like this:
- **M1, works with Mozuk today:** copy `lessons.md` into claude-playbook as a rule file. `mozuk_rules` then serves it whenever a Shorts task starts on the PC. In Actions, `lessons.md` goes straight into the prompt, because the runner is wiped after each run.
- **M2, new Mozuk feature, "outcomes":** let any project attach a real result to a piece of work (`mozuk outcome add <id> --metric views --value 1500`). Forge can then learn from results, not only from how a session felt. Useful far beyond Shorts. Spec it in mozuk-lab, not here.
- **Privacy:** this repo is public. Never commit transcripts or Mozuk data here.

## Risks
- YouTube limits mass-produced content. Keep to 1 a day, real topic variety, no template swaps.
- The doodle trial lost (about 50 views against 226). Judge stickman after 20 videos against normal Shorts from the same weeks: median views and average watched %. If it is clearly worse, stop.
