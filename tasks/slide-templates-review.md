# Task: review the picture template for every slide

Read `STORY_SPEC.md` section 3b first. It defines the five slide jobs and the five picture templates.

`review/slide-templates.csv` has one row per story with a template for each of its five slides. Slide 1 was chosen story by story and is approved. Slides 2–5 were filled in by rules and need checking.

## What to do, for each story in your batch

1. Read the story's brief in `briefs/` (the `### N.` block; the story number is the last three digits of its ID) and its `stories/<ID>/post.md`.
2. For slides 2–5, ask: where does this slide's moment really happen? Use the slide jobs in section 3b (2 the situation, 3 the save or the turn, 4 the later question, 5 the payoff).
3. If a slide's template doesn't fit, change it to the one that does. Use only the five names exactly as written: `Phone in hand`, `Two monitors`, `Phone + laptop`, `Take a picture`, `Laptop`.
4. Set `status`:
   - `checked` if you changed nothing,
   - `changed` if you changed one or more slides, with a short `note` saying which slides and why (for example `s3: the save is a photo of the receipt`),
   - `flag` if you're unsure, with a `note` saying what the choice depends on. Leave the slides as they are.

## Guidance

- `Take a picture` is for any slide where the person photographs something to save it. Use it only on a save slide.
- A story may stay on one template if every moment really happens in one place, such as a coding sprint at a desk. Don't add switches for variety.
- `Two monitors` is for office desk work. A student, a writer, a freelancer or a homeowner at a desk uses `Laptop`.
- News that arrives by call, text or email lands on `Phone in hand`. The replanning that follows happens at a desk.
- Don't change `slide1`.

## Rules

- Edit only the rows for your batch, and only the `slide2`–`slide5`, `status` and `note` columns. Keep the row order and every other column as it is.
- Don't edit `STORY_SPEC.md`, the briefs, the builder or any story files. Don't rebuild slides.
- ProSimulo is read-only. Don't post anything.
- Open one pull request. In its description, name the model you ran on and give the counts of `checked`, `changed` and `flag` rows.
