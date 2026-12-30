You are making this week's long stickman video (16:9) for the ByteBits YouTube channel. You work alone, nobody will fix it after you. Read first: `stickman/long/alarm_clocks.py` and `.json` (the example, match or beat it), `stickman/long/wide.py` (sets and props for wide), `stickman/kit.py`, `stickman/cast.py`, `stickman/lessons.md`.

TOPIC
- One question that everybody understands and nobody has thought about, about an everyday thing. Pattern that works: an everyday experience moved to another time or place. Examples of the kind, check that they are not done yet: how people kept food cold before fridges, what people used before toilet paper, how people knew the time at sea, what happened to rubbish in old cities, how people sent money before banks.
- Not a topic that already has a file in `stickman/long/`. Never copy another channel's title, script or pictures.
- True and fun. No politics, no living private people, no health advice, nothing dangerous to copy. Every claim in 2 independent sources, at least 4 different sources in total. If a story is only a legend, say so in the script.

SCRIPT: 45 to 65 lines, 650 to 950 words, 3 and a half to 5 and a half minutes
- Line 1 drops the viewer into a strange moment ("a woman is shooting peas at your window"). No greeting.
- Within 25 seconds: why it matters to you, what is coming, and the best question, which is only answered at the end.
- 4 or 5 numbered chapters. Each has its own little story, one surprise and one joke, and ends by opening the next one.
- The last chapter answers the big question with a twist. Then one warm closing line and one question for the comments. The last line is a finished sentence.
- Short spoken sentences, numbers as words, no long dashes.

FILES, with a new snake_case slug
- `stickman/long/<slug>.json`: `name` = slug, `voice` "am_puck", `speed` 1.1, `pitch` 1.0, `gap` 0.24, `tail` 1.6, `music` as [[tune, first line], ...] with a new tune per chapter (syrup, cheese, emu, tomato), `lines`.
- `stickman/long/<slug>.py`: one function per line in `SH`, `draw`, `thumb` and the same last lines as the example. New props with thick INK outlines belong in this file.
- `out/long.json`: `slug`, `title` (a question, max 60 characters), `description` (3 sentences, then "Sources: ..."), `tags` (8 to 12), `sources` (URLs you opened), `chapters` [[line number, name], ...], `traits` {topic, format}.

DRAWING: always with `STICKMAN_WIDE=1`
- The voice first. The owner picked the recorded version of our narrator for long videos ("this one I like"), so finish the script before you record it:
  1. Commit and push `stickman/long/<slug>.json`, then start the recording on GitHub: `gh api -X POST repos/Aransok/faceless-shorts/actions/workflows/voice-lab.yml/dispatches -f ref=main -f 'inputs[script]=long/<slug>'`. It takes about 45 minutes. Draw the scenes meanwhile.
  2. When that run is finished: `python -m stickman.voicelab.pick stickman/long/<slug>.json` keeps the best of 3 takes per line in `out/takes`.
  3. `STICKMAN_TAKES=out/takes python -m stickman.voice stickman/long/<slug>.json`, about 5 minutes, in the background. It makes the sound, word times and mouth shapes.
  A changed line needs a new recording. If the recording fails twice, run step 3 without `STICKMAN_TAKES`: that is the normal narrator voice, and also fine. Never bend the pitch, never use another voice.
- A new picture for every line, and something changes inside most of them. The narrator (`host`) is in every shot, always in his own clothes, with hands and eyes that react.
- Titles at the top, captions at the bottom (y 995 to 1060 stays free of anything important). Things people hold must touch their hands.
- `thumb`: one funny moment, big faces, 2 to 4 huge words that are not the title.

CHECK YOURSELF
- Two stills per line (`python -m stickman.long.<slug> still 1.2 3.4 ...`), put them on sheets of about 30 and look at every sheet. Fix cut off titles, hidden faces, floating things, jokes that come too early. At least 2 rounds. Look at the thumbnail too.
- Then `python -m stickman.long.enqueue` (renders about 8 minutes, picks Wednesday 18:30 UTC). Never weaken a check.

TEASER SHORT, after the long video is queued
- Our Shorts get the views, so one Short sells every long video. Example: `stickman/scenes/pea_lady.py` and `.json`. Make `stickman/scenes/<new slug>.json` and `.py` in the normal vertical size (without `STICKMAN_WIDE`), with the normal Shorts voice (`speed` 1.12, `gap` 0.16, no recording needed).
- 7 or 8 lines, 20 to 28 seconds. Line 1 is the strangest picture of the long video. Tell that one little story completely, so the Short is good by itself. Then ask the big question. Last two sentences: "The answer is in our full video. The link is right below." Never promise something the long video does not answer.
- People and props can be imported from `stickman/long/wide.py`. The wide sets (`wstreet`, `wroom`, `night`) are for 16:9 only, use the sets in `kit.py`. Check the stills like for the long video.
- `out/teaser.json`: `slug`, `title`, `description` (2 sentences, the title of the long video, "Sources: ...", 3 hashtags with #Shorts), `tags`, `sources`, `traits` {topic, group}. Then `python -m stickman.long.teaser <long slug>`. It goes public the day after the long video.
