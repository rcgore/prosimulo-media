# Task: write the split-layout story files for the first build batch

The founder approved a new slide layout (STORY_SPEC.md section 3b) and locked which picture template each slide uses (`review/slide-templates.csv`). The first 396 stories of the build (`review/final-400.csv`, AIP-001 to AIP-004 excluded) are being rebuilt in that layout. Your job is the words and the chat on each slide. Claude renders the images.

Your issue lists the stories in your chunk. For each, write `split/<ID>.json` in the format in `render/SPLIT_FORMAT.md`, using `split/SAL-004.json` as the model.

## Read first
1. STORY_SPEC.md, all of it, especially section 3b (the layout, the five slide jobs, the templates).
2. `render/SPLIT_FORMAT.md` and `split/SAL-004.json`.

## For each story
Sources: the story's current slides (`templates/<id lowercase, no dash>.json`, e.g. `templates/sal004.json`), its post (`stories/<ID>/post.md`), its brief (in `briefs/`), and its row in `review/slide-templates.csv` (the templates, plus a note on why each slide was picked).

1. **Templates.** Use the locked pick for each slide, exactly. Write the slide's moment for that place: the note column says what the reviewer had in mind.
2. **The five slide jobs.** 1 the hook: the whole story at a glance (save with the review card, Confirm, then the later recall); 2 the situation; 3 the save, or the turn; 4 the later question in a new chat; 5 the payoff or next step. Follow the story's structure (Remember it, Map it out, Stay on course, Change it once, Connect the dots, Check the work) as the brief and post tell it.
3. **Headlines and body.** Plain, concrete, in the story's own facts. The post's first line (the hook) is usually the right slide-1 `h1`. Fresh wording per story: do not reuse the old generic lines ("Add what matters, in your own words.", "Nothing is saved until you say so." on every story).
4. **Real dialog. This is the most important rule.**
   - Every `ai` answer must be text the AI actually gave: copy it word for word from the existing story's chat (the recall answer, usually on the old slide 4). You may split it into its sentences or show only some of them, but never reword it and never write new AI answers.
   - The question before a recalled answer is the question that produced it in the existing story.
   - A save may be staged: the `doc`, `review` lines and the person's messages may be written, but they may only contain facts already in the story (its old slides, post and brief). Do not invent numbers, names, dates or places.
   - Situation slides show the person's own messages and tags; leave the AI out of them unless the existing story has a real AI answer for that moment.
5. **Saves.** Every save shows `review` → `["user", "Confirm"]` → `saved` on the same screen. Slide 1 always includes the review card.
6. **Take a picture** slides start with a `doc` item: the paper, label, ticket or card being photographed, with a short title and 2 to 5 lines taken from the story's facts.
7. **The rules in STORY_SPEC.md all still apply:** no real people's names, no financial, legal, investment, insurance, tax or contractor advice, no account, ID or policy numbers, passwords or codes, no health topics.

## ProSimulo
ProSimulo is connected to you. You may use it **read-only** to check that a recalled answer matches what is saved in the story's Item. Never create, change, confirm or delete anything in ProSimulo.

## Check and hand in
- Run `python3 render/build_split.py --check split/*.json`. Every file in your chunk must pass (no FAIL lines).
- Touch only `split/<ID>.json` files for the stories in your chunk. Do not change `split/SAL-004.json`, other files, or the picks.
- Open one pull request for your chunk. In its description, list any story you could not do and why.
