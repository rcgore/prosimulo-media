# Task: Agentic Coding pilot (2 stories)

Build two stories from `briefs/agentic-coding-fernwood.md` as a pilot, so the format can be checked before the other 58: **brief #1 ("Which brief is current?")** and **brief #11 ("The sprint, mapped before a single prompt")**.

Story IDs: brief #1 is **AGC-001**; brief #11 is **AGC-011** (AGC-NNN = brief number).

## Read first
1. `STORY_SPEC.md`: sections 0, 2, 2a, 3 and 4. It wins over anything else.
2. `templates/CAROUSEL_TEMPLATE.md`, `templates/build_carousel.py` and `templates/carousel_example_BIZ-001.json` (copy its slide 5, the standard close, exactly).
3. The two briefs in `briefs/agentic-coding-fernwood.md`, including each brief's **Real answer** line.
4. The ProSimulo Showcase Item **Fernwood Studio — Website Relaunch** (`d3c6bd9b-b5af-4305-94df-81bc8a03e80c`), read-only, following all pages of results (104 records).

## Build, for each story
1. A config `templates/agc<NNN>.json` and five slides `stories/AGC-NNN/AGC-NNN-c1.png` … `-c5.png` (1080×1350), built with `templates/build_carousel.py`.
2. Slide order by structure (STORY_SPEC section 2a):
   - **AGC-001 (Remember it):** Capture → Add what matters → Confirm → Recall → standard close. Step strip: Chat it. / Confirm it. / Forget it. Landing link: prosimulo.ai/website-relaunch. Slide 4 chat title: "Cursor — new session".
   - **AGC-011 (Map it out):** Think it through → Lay it out → Confirm → Start from the plan → standard close.
     - Slide 1 explainer: "Rounds of back-and-forth? / Save only the final." The phone shows the end of a long planning chat ("Final: six scripts, in this order, with these checks.") and the AI's one-line summary of the final sprint.
     - Slide 2: the AI drafts the records: "Here are the 8 records I'd save to Fernwood Studio:" listing the sprint master, the roadmap and Scripts 1–6 by title.
     - Slide 3: "8 records ready for Fernwood Studio. Nothing has been saved. **Confirm** to save, **Edit** to revise, or **Cancel** to discard." → user "Confirm" → "✓ Saved 8 records to Fernwood Studio."
     - Slide 4: "A new session in Cursor." chat title "Cursor — new session"; the question from the brief and the real answer.
     - Step strip: Think it through. / Save the final. / Then start.
3. If the builder can't take custom step-strip labels, add an optional config key for them. Keep the change backward compatible: existing configs must build exactly as before.
4. A post file `stories/AGC-NNN/post.md` with the long version, Threads, X/Bluesky and Reddit texts, per STORY_SPEC section 4. First line: the brief's **Hook**. Habit line: the structure's habit line from section 2a. Before the closing two lines, one forward line built from the brief's **Send to** (e.g. "Send this to your developer."). Closing two lines: "ProSimulo gives your AI a memory you control." / "prosimulo.ai/website-relaunch". X under 280 characters (links count 23, emoji 2).

## Rules
- **Slide 4 uses the brief's "Real answer" text,** trimmed only for length; don't reword it. Check it against the Item; if the records say something different, say so in the PR instead of changing it.
- **Staged slides (1–3) may show only what's in the records** the brief names. Check each against the Item.
- **Look at every slide** before finishing: text inside the screen and off the thumb. Shorten text rather than shrinking it; use `hfs` for long headlines.
- Never show secrets, keys or the staging password.
- **ProSimulo is read-only.** Don't create or change anything there.
- Don't edit `STORY_SPEC.md` or the briefs. Don't post or schedule anything.
- Open one pull request with the new configs, slides, post files and any builder change. In the PR description, list for each story: the records each slide came from, anything you trimmed, and anything that didn't match.
