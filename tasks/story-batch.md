# Task: build a batch of stories from a silo's briefs

Each GitHub issue names one silo's brief file, the Item, the landing link, the story-ID prefix and the brief numbers to build. Build every story in that range. Story ID = prefix + brief number in three digits (e.g. brief #7 in Agentic Coding is `AGC-007`).

AGC-001 and AGC-011 (merged) are the approved examples. Match them in look, text size and tone.

## Read first
1. `STORY_SPEC.md` sections 0, 2, 2a (slides by structure, **step strip by structure**, "how it works" sentences), 3 and 4. It wins over everything else.
2. `templates/build_carousel.py`, `templates/agc001.json` (Remember it) and `templates/agc011.json` (Map it out). The close slide is always the one in those configs, unchanged.
3. The issue's briefs, including every **Real answer** line and any **Slide 3/Slide 4 question** and **answer** lines.
4. The issue's ProSimulo Item, read-only, following every page of results.

## Build, for each story
1. A config `templates/<prefix lowercase><NNN>.json` and slides `stories/<ID>/<ID>-c1.png` … built with `templates/build_carousel.py` (1080×1350). Five slides, except **Map it out: four** (spec 2a).
2. A post file `stories/<ID>/post.md` with Long, Threads, X and Bluesky, and Reddit, per section 4. First line: the brief's **Hook**. Habit line: the structure's (2a). How-it-works sentence: the structure's (2a). Forward line from **Send to**. Closing two lines with the issue's landing link. X under 280 (links 23, emoji 2).

## Slides by structure (what goes on each phone screen)
- **Remember it:** like AGC-001. Slide 1 capture + drafted record, slide 2 what the user adds, slide 3 Confirm/Edit/Cancel → "✓ Saved", slide 4 the question and the **Real answer**.
- **Map it out:** like AGC-011. Slide 1: the user's closing planning message, then the record(s) the brief names in its Slide 1 and Slide 2 lines ("Here are the N records I'd save to …"). Slide 2: Confirm/Edit/Cancel → "✓ Saved N records". Slide 3: new session, the question and the **Real answer**. If the brief points only at existing records rather than a new plan record, the AI drafts one summary record named for the topic (e.g. "Plan — fall layup routine"), and its lines come only from the **Real answer**.
- **Stay on course:** slide 1 the saved plan record (staged, from the record's own text); slide 2 a long chat drifting into the brief's detail (several short bubbles, no save, no answer to a planning question); slide 3 the brief's question and **Real answer**; slide 4 the **Slide 4 question** and **answer**. Whenever a brief gives a **Slide 3 question/answer** (Agentic #27 and #30; every Boat Stay on course story), that goes on slide 3 and the brief's main question and **Real answer** go on slide 4.
- **Change it once:** slide 1 the user states the change (the brief's Slide 1 line); slide 2 the question and **Real answer**; slide 3 the drafted updates (one short line per record named in the answer, nothing more) and the Confirm/Edit/Cancel line, with no "Saved" line; slide 4 "✓ Updated N records." where N is the number of records the answer names.
- **Connect the dots:** slide 1 a list of 6–10 real record titles from the Item that the answer draws on; slide 2 the question; slide 3 the **Real answer**; slide 4 the **Slide 4 question** and **answer**.
- **Check the work:** slide 1 the decision or plan record the check uses (staged, from its own text); slide 2 the work arriving (📎 or 📸, as the brief says): show it as a file card or a short excerpt **only from what the brief states** (e.g. a diff line `price: 65`, "invoice: 34 hours"); if the brief gives no content, show just a file card with a plain name; slide 3 the question and **Real answer**; slide 4 the **Slide 4 question** and **answer**.

## Fixes from the first review (apply to every story)
- **AI text on a slide is only one of two things:** a captured answer from the brief (Real answer, Slide 3 or Slide 4 answer), or a drafted record/review inside a save step. Never write other AI replies.
- **Every save step shows the Confirm/Edit/Cancel line.** A slide that only needs to show that something is already saved (slide 1 of Stay on course and Check the work) shows it as a saved record card instead: chat title = the Item name, a small gray "Saved [date from the record]" label, the record title in bold, then its text (trimmed). No user bubble, no "Saved to …" line.
- **Stay on course slide 2 (the drift):** only the user's own messages, 3–4 short bubbles about the detail, then a small gray line such as "… 40 messages later". No AI replies.
- **Text size: fill the screen.** Text on the phone must be as large as on the approved AGC-001 and AGC-011 slides (`fs` about 40–48) or larger. Split answers into short paragraphs at sentence breaks, and raise `fs` until the text reaches just above the thumb. A screen that's half empty means the text is too small. If a long answer won't fit at that size, drop whole sentences from the end (the post keeps them) rather than shrinking.

## Rules
- **Answers are real.** Use the brief's captured answer text on the slide, trimmed only for length; never reword or add. If the records disagree with a captured answer, say so in the PR and leave the text alone.
- **Staged slides show only what's in the records** the brief names. Check each against the Item. Don't invent names, numbers, dates or features.
- **Look at every slide** before finishing: all text inside the phone screen and clear of the thumb, readable at phone size. Shorten (trim, don't reword) before shrinking; use `hfs` for long headlines.
- Headlines (a/b lines) are short and plain, like the approved examples; they can't claim anything the records don't.
- Never show secrets, keys, passwords or account numbers. No financial, legal, tax or investment advice.
- **ProSimulo is read-only.** Don't create or change anything there.
- Don't edit `STORY_SPEC.md`, the briefs or `templates/build_carousel.py`. If the builder can't do something, say so in the PR.
- Don't post or schedule anything.
- Open one pull request for the batch. In the description, state the model that ran the task, then for each story: the records each staged slide came from, what you trimmed, and anything that didn't match.
