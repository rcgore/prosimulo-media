# Split-layout story files (`split/<ID>.json`)

One file per story. `render/build_split.py` turns it into the five slides described in STORY_SPEC.md section 3b.
`split/SAL-004.json` is the worked example: copy its shape.

```json
{
  "id": "SAL-004",
  "item": "Coffee prospects",               // the ProSimulo Item the story saves to (same as the existing story)
  "link": "prosimulo.ai/coffee-prospects",  // the story's existing link (shown on slide 5)
  "title": "What's in the sample kit?",
  "slides": [ five slide objects ]
}
```

## A slide

| key | what |
|---|---|
| `template` | exactly the locked pick for this slide in `review/slide-templates.csv`: `Phone in hand`, `Two monitors`, `Phone + laptop`, `Take a picture` or `Laptop` |
| `label` | slides 2–5 only: a short label in sentence case, e.g. `The situation`, `Saving it`, `Weeks later`, `The payoff` |
| `h1`, `h2` | the two headline lines, 48 characters or fewer each. `h2` is the second, steel-blue line |
| `body` | a list of 1 or 2 short sentences, 130 characters or fewer in total. Desk, laptop and phone + laptop slides show them as one line, so keep those short |
| `screens` | a list of chat screens, each a list of items. The number of screens depends on the template (below) |

Slides 1 and 5 automatically get "A database you can talk to." and Save → Confirm → Recall; slide 5 shows the story's link. Do not write these yourself.

## Screens per template

| template | screens, in order |
|---|---|
| Phone in hand | 1: the phone |
| Take a picture | 1: the phone that took the picture (start it with a `doc` item) |
| Laptop | 1: the laptop |
| Two monitors | 2: left monitor, right monitor (usually the earlier chat on the left, the new chat on the right) |
| Phone + laptop | 2: the laptop first, then the phone |

## Chat items

Each item is a list whose first entry says what it is:

| item | shows |
|---|---|
| `["tag", "Weeks later · new chat"]` | a small heading bar: when or where this chat happens |
| `["user", "text"]` | the person's message (blue, right) |
| `["ai", "text"]` | the AI's answer (grey, left). `\n` starts a new line |
| `["doc", "TITLE", ["line", "line"]]` | the picture the person took of a paper, label or ticket, sent in the chat |
| `["review", "Ready to save to <Item>", ["line", "line"]]` | the review card, with Confirm / Edit / Cancel |
| `["saved", "Saved to <Item>"]` | green chip after Confirm |
| `["got", "Retrieved from <Item>"]` | blue chip before a recalled answer |

A save is always: `review` → `["user", "Confirm"]` → `saved`, all on the same screen.

## Checking

```
python3 render/build_split.py --check split/*.json
```

prints `FAIL` lines for anything wrong (wrong template, missing review card before a save, headline too long, wrong number of screens). Every file must pass. Rendering (`python3 render/build_split.py OUTDIR split/X.json`) is optional for you; Claude renders after merge.
