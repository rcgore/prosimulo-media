# ProSimulo Social Story Spec

This is the one place for every rule about ProSimulo social stories. Use it whether you are Claude, Cursor or another agent. If a rule here conflicts with an older note, this file wins. Change it only with the founder's approval, and add the date.

Last updated: December 14, 2026 (copy rules from the first-batch review; "This example" label on slide 1; phone and laptop on the last two slides). Earlier: December 3, 2026 (audience and reach, six story structures, Showcase records can change to serve a story).

---

## 0. Who the stories are for (founder, Dec 3, 2026)

- **Audience:** ordinary people dealing with real life-admin problems: family continuity, home records, projects, documents, decisions that get lost. They aren't looking for AI plugins or developer tools. They respond to clear outcomes that reduce risk, chaos or wasted effort. **Agentic Coding is the exception:** its audience is people who build with coding agents.
- **Stories drive traffic; the Showcase is the destination.** Lead with the problem and the outcome, not the product or the technology. Once a story lands, the next step is the Showcase, to see the same approach across the other silos.
- **Priority silos first:** Estate Records ("where things are"), Moving, Home Ownership, renovations (Bathroom Remodel), Home Furnishings (inventory). Others follow once the pattern is proven.
- **Every story must travel outside our channels:**
  - Open with a **recognition hook**: the problem or tension the reader already feels.
  - Keep the product mention **light and late**. The useful outcome does the work.
  - Make shareable formats: short outcome posts, simple checklists people can send, brief demos of getting the information back.
  - Place them where the conversations already happen: Threads, Instagram, relevant Reddit communities, Facebook groups and other life-admin spaces, not mainly AI-tool circles.
- **The "send this to someone" trigger:** write so the reader wants to forward it to a partner, sibling, parent or co-owner. Practical relief plus mild urgency (what happens if this can't be found) gets shared more than brand content.
- **The goal** isn't one viral post. It's a steady flow of the right people finding the examples because the stories reached them where they already talk about these problems.

---

## 1. What a story is

A story shows one everyday moment where something worth keeping becomes lasting memory:

1. **Moment:** something happens that's worth keeping. You decide something, pay for something, measure something, sign something, or something important arrives.
2. **Save:** the AI drafts a record, you add what matters in your own words, and you Confirm.
3. **Recall:** weeks or months later, in a new chat, you ask a real question and get a real answer from the saved records.

The point is that the user doesn't take notes. The AI drafts the record, and the user confirms it.

### Two kinds of save (founder, Dec 1, 2026)
Not every story starts with a casual chat. Use whichever kind is true to the moment.
- **Casual:** the important part comes up in passing, while chatting about something else, and the AI offers to save it. Examples: a decision made mid-conversation, a measurement mentioned while planning.
  - Slide 1 explainer: "Mention a [thing] in a casual AI chat. / Your AI offers to save it."
  - Long-post line: "You don't keep a log. When you mention …, your AI drafts it as a record."
- **Intentional:** something arrives that the user knows matters and deliberately saves. Examples: a septic or inspection report, an insurance policy, a signed lease, a warranty, a closing document, a test result for a well.
  - The user opens the chat to save it: "The septic report came in. Save it to the house."
  - The AI reads it, pulls out what matters (dates, findings, next due date, cost, who did it) and drafts the record.
  - Slide 1 explainer: "Got the [report]? / Send it to your AI and save it."
  - Long-post line: "When something important arrives, send it to your AI and say save it. It pulls out what matters and drafts the record."
  - Usually paired with Attach it or Take a picture. Use **Save it.** only when there's no file.

Never describe an intentional save as casual; nobody casually happens to mention their septic report.

### Picking the moment (founder lessons)
- **Pick moments people actually care about later.** Good examples: a furnace that keeps shutting off, an insurer asking for a contents list, a lease deadline, the reason behind a decision. Bad examples: nobody tracks when the gutters were cleaned or a downspout was reattached.
- **Match how people really capture the information:**
  - Something visible (a room, equipment, a receipt): **Take a picture.** Show the photo in the chat. When the story names the action, say exactly what is photographed: "Take a picture of where the deed is."
  - A document (a lease, a contract, an estimate, an invoice): **Attach it.** Show a PDF in the chat. The AI summarizes it and builds the record from the summary.
  - Something said or decided: **Chat it.**
  - **Save it.** is reserved for other cases.
- **The recall question must be one a real person would ask under pressure.** Examples: "My insurer wants…", "The plumber starts next week…", "The furnace keeps shutting off…"

### Content rules (always)
- **Instructional only, no selling.** Organic posts teach a habit; selling is for paid ads.
- **Voice:** use the brand voice ("we"). Never name or show the founder.
- **Topics:** no health topics, ever.
- **Examples:** every example is a made-up Showcase Item. Say so: "In our X example, a made-up …".
- **Advice:** no financial, legal or investment advice. Lay out the numbers; don't recommend (for example, don't suggest a rent).
- **Personal details:** never show tenant names, contact details, tax IDs, account numbers or other personal identifiers.

### Copy rules (founder, December 14, 2026; from the first-batch review)
These apply to every line on the slides and in the posts: headlines, explainers, chat lines and post text.
1. **Plain questions in full words.** A headline or opening line is a plain question a real person would ask, written out in full. No clipped shorthand that only makes sense if you already know the story. If it won't fit, cut words or rewrite; don't compress it into a phrase. Examples flagged in review: "Agree the rules before the dumpster" (REN-009), "Where are the points?" (STU-005), "Where did we leave work trip ready?" (BIZ-001), "Two weeks out, why these sources?" (STU-001).
2. **The precise term, not a vague word.** Use the word a person in that field would use. Examples: "HVAC tech", not "tech" (HOM-001); "clean out", not "lid" (HOM-002); "Is the new tub left or right handed?", not "Is the drain on the right side?" (REN-001); "drinking window" for wine (COL-001); "room contents", not "the room" (INV-001). Don't use a vague noun like "box" or "platform" unless the story has already said what it is (FAM-002, STU-009, AIP-001).
3. **One name for each thing, and the key point stated.** Call each thing by the same name all the way through a story: not "living room" on one slide and "great room" on the next (INV-002). When the story turns on a distinction, say it outright: for example, that the mattress counts as part of the bed for value or cost (INV-007).

---

## 2. The real-dialog rule

- **Real answers only.** Any AI answer shown on a slide must be real. Query the Item's records (ProSimulo `query_asset_records`), use what comes back, and trim it only for length. Never invent facts.
- **Staged saves.** The save steps on slides 1–3 may be staged, but they may only show information already in the Item's records.
- **Never do a real save to build a story.** Design the script so the real run never needs a Confirm.
- **Real is the goal; the Showcase serves the story.** The Showcase Items are made up and exist to make compelling stories. If a story would be stronger with records an Item doesn't have, or with a record changed, propose the new or corrected records and get the founder's Confirm, then build the story on them (for example, the 6 HVAC records added to 72 Bellwether Farm Road on Dec 1, 2026). Never fake an answer to avoid changing the Item.

---

## 2a. Six story structures (founder, Dec 3, 2026)

Each silo gets **60 stories: 10 of each structure.** Remembering is only one thing the AI and ProSimulo do together; the other five show planning, focus, keeping a plan consistent, insight and checking.

The last slide is always the standard close (slide 5; slide 4 in Map it out). The slides before it and the step strip depend on the structure. In every structure, any answer shown is real; save steps may be staged (section 2).

| # | Structure | What it shows | Habit line |
|---|---|---|---|
| 1 | **Remember it** | Save something, forget it, and the AI brings it back when it matters. | `AI forgets. Don't let it.` (founder, December 13, 2026; replaces "Chat it. Confirm it. Forget it.") |
| 2 | **Map it out** | Think it through in chat (often 20–30 rounds), save only the final version: a master record, a roadmap record and one record per part. Nothing starts until the whole thing is mapped. | `🗺️ Think it through. Save the final. Then start.` |
| 3 | **Stay on course** | A long chat drifts to the latest shiny thing. The saved plan pulls it back to the intent. | `🧭 Save the plan. Ask if you're still on it.` |
| 4 | **Change it once** | One thing changes. The AI finds every record it touches and drafts the updates, so the whole plan stays consistent. | `🔁 Change it once. Update it everywhere.` |
| 5 | **Connect the dots** | Ask the AI to look across many records that seem unrelated; it finds what no single record shows. | `🔍 Save it all. Ask what you're missing.` |
| 6 | **Check the work** | A draft, quote, invoice, delivery or build is checked against what was decided; the AI catches what doesn't match. | `✅ Save the decision. Check the work against it.` |

**Slides 1–4 by structure:**

1. **Remember it:** Capture → Add what matters → Confirm → Recall (section 3).
2. **Map it out** (4 slides; Roger, December 3: the record list belongs on slide 1, not on a slide of its own):
   1. *Think it through, lay it out.* Explainer: "Rounds of back-and-forth? / Save only the final." The phone shows the end of a long planning chat, the AI's summary of the final version and, under it, the records it would save: "Here are the N records I'd save to [Item]: …".
   2. *Confirm.* The Confirm/Edit/Cancel line, as in section 3.
   3. *Start from the plan.* A new chat, or a different AI or helper: "Read the plan. What's step 1, and what must it not do?" Real answer.
   4. The standard close.
3. **Stay on course:**
   1. *The plan is saved.* The master record, staged.
   2. *Down the rabbit hole.* A long chat about a detail. No save.
   3. *"Are we still on plan?"* The user names the detail and asks whether it's part of the plan. Real answer from the plan.
   4. *Back on track.* "What's next on the plan?" Real answer.
4. **Change it once:**
   1. *What changed.* The user says what's different.
   2. *What it touches.* "If [change], which records need to change?" Real answer.
   3. *Update them together.* The AI's drafted corrections and the Confirm/Edit/Cancel line. The real run stops here, at the review step.
   4. *Consistent again.* "✓ Updated N records." Staged; it may show only what the review showed.
5. **Connect the dots:**
   1. *Months of records.* A list of real record titles from the Item.
   2. *The question.* "Look across everything. What am I not seeing?" or a narrower version.
   3. *The insight.* Real answer: two or three findings that need several records together.
   4. *What it means now.* A real follow-up answer: which finding has a deadline, or what to ask whom. Lay out facts; give no financial, legal or investment advice.
6. **Check the work:**
   1. *The decision is saved.* The decision record, staged.
   2. *The work arrives.* Take a picture or Attach it: a draft, quote, invoice, delivery or build report.
   3. *"Check this against what we decided."* Real answer listing what matches and what doesn't.
   4. *Catch it now.* Real answer to "What do I need to tell them?" or "What still has to change?"

**Step strip by structure** (three steps; the active one is lit):

| Structure | Steps | Lit on slides 1 / 2 / 3 / 4 |
|---|---|---|
| Remember it | Chat it. / Confirm it. / Forget it. (or Take a picture. / Attach it.) | 1 / 1 / 2 / 3 |
| Map it out | Think it through. / Save the final. / Then start. | 1 / 2 / 3 / close |
| Stay on course | Save the plan. / Ask if you're on it. / Back on track. | 1 / 2 / 2 / 3 |
| Change it once | Change it once. / Find what it touches. / Update it everywhere. | 1 / 2 / 3 / 3 |
| Connect the dots | Save it all. / Ask what you're missing. / Act on it. | 1 / 2 / 2 / 3 |
| Check the work | Save the decision. / Check the work. / Catch it now. | 1 / 2 / 2 / 3 |

**"How it works" sentence for the long post, by structure** (section 4, item 3):
- Map it out: "You don't hand [a helper] the first draft. You think it through, then save only the final version. Nothing is saved until you confirm."
- Stay on course: "Save the plan once. When a long chat wanders, ask whether you're still on it; the answer comes from the plan, not from the last ten messages."
- Change it once: "When one thing changes, ask what it touches. Your AI finds every record and drafts the updates together. Nothing is saved until you confirm."
- Connect the dots: "Save things as they happen. Then ask your AI to look across all of it for what no single record shows."
- Check the work: "Save what you decided. When the work arrives, ask your AI to check it against the decision."

**Brief format (all structures):**
- **Structure** (1–6) · **Hook** (the recognition line that opens the post) · **Save** (type and mode, if any) · **Who** · **Slides 1–4**, each staged slide pointing to a named record · **Gap** (if any) · **Question(s)** · **Real answer from** · **Send to** (who the reader would forward it to) · **Watch** (optional).

---

## 3. Slides: Template B (zoomed hand-phone carousel)

- **Builder:** `templates/build_carousel.py config.json`. Examples: `templates/carousel_example_BIZ-001.json`, `templates/stu001c.json`. See `templates/CAROUSEL_TEMPLATE.md`.
- **Size:** 1080×1350, 5 slides.

**Fixed on every slide:**
- ProSimulo header with the slide number (n/N); no silo tag.
- The same hand holding the phone, zoomed about 1.6x.
- A two-line explainer band at the top: navy line, then steel-blue line.
- **Slide 1 is the hook (December 2026 review).** Line 1 is the problem the reader recognizes, as a question, set over two lines at about twice the normal headline size (about fs 96), and it is the biggest text on the slide. Line 2 is the action in the smaller steel-blue type (about fs 46), for example "Could your kids find the deed?" / "Take a picture of where the deed is." The phone sits below the hook, scaled down to fit. This applies to slide 1 of every structure.
- **Scene tags.** Each phone slide carries a small yellow pill (#F2A900, navy bold text) at the top left of the photo naming the moment in one to four words: "Saving it" on save slides, "[Time] later · a new chat" (for example "Years later · a new chat") on the new-chat slide, and the moment itself elsewhere ("Planning", "40 messages later", "The work arrives"). The close slide has no tag.
- A step strip with the active step lit.
- Footer: "Your information. Your AI. Your control." plus the landing link.

**The 5 slides** (Remember it; for the other structures see section 2a):
1. **Capture.** Explainer matching the kind of save (section 1): casual, like "Mention a [thing] in a casual AI chat. / Your AI offers to save it."; intentional, like "Got the septic report? / Send it to your AI and save it."; or "Snap a room…" / "Attach a lease…". The phone shows the user's casual message, or the photo or PDF with a line of text, and the AI's drafted record: "Here's the record I'd save to [Item]: …".
2. **Add what matters.** Explainer: "Add what matters, / in your own words." The user writes "Yes, and include …"; the AI replies "Added a second record: …".
3. **Confirm.** Explainer: "Nothing is saved / until you say so." The AI says "N records ready for [Item]. Nothing has been saved. **Confirm** to save, **Edit** to revise, or **Cancel** to discard." The user types "Confirm", then "✓ Saved N records to [Item]." Always include the Confirm/Edit/Cancel line. Never show buttons.
4. **Recall.** Explainer like "Two weeks later, a new chat." or "Months later, a new chat." (choose by the real dates), plus a short second line. The chat title is "New chat". Show the question and the real answer below it.
5. **Standard close.** Copy the last slide from `carousel_example_BIZ-001.json`:
   - The phone shows the Showcase capture.
   - A floating card says "Find your example. / Assets, business, writing, coding and more."
   - The strip reads "Works with the AI you already use."
   - The footer link is prosimulo.ai/showcase.html.

**Dates in the recall:** a story doesn't have to be run on the day it depicts. When the answer depends on "today" (what's due, what's overdue, what's next), put the date in the question: "It's November 24. When is section 4 due?" or "Peer review is December 3. What do I need to bring?" The AI answers from that date. Before using the answer, check it doesn't mention a record saved after the stated date.

**Layout checks:**
- Look at every slide before presenting.
- Keep text off the thumb and inside the screen. Shorten the text rather than shrinking it.
- Use `hfs` for long headlines.
- Keep the Instagram post's isAiGenerated flag set to true. The hand photo is AI-generated.

**Photos and PDFs on slide 1:**
- A photo goes into the chat as an `<img>` on the user side.
- A PDF goes in as a chip: a red "PDF" tile plus a short filename, so it doesn't wrap.

---

## 3b. Split layout and the five picture templates (founder, December 13, 2026)

Approved December 13, 2026 for the next rebuild of the stories. Where it conflicts with section 3, this section wins for rebuilt stories.

**The slide (1080×1350, 5 slides):**
- **Left panel (navy #0B1F33), the same on every slide:** the ProSimulo logo; "Your AI. Your data. Your way." under it; the slide's headline in white with its second line in steel blue; one or two lines of body text. On slides 1 and 5, add "A database you can talk to." in bold brand yellow (#F2A900) directly above "Save → Confirm → Recall". At the bottom: "AI forgets. Don't let it." and prosimulo.ai with the slide number (n/5).
- **Right side:** a real photo, one of the five templates below, with the chat shown on its screen or screens.
- **Chat screens:** the chat fills each screen and follows the device's own edges and angle. On the phone-in-hand photo the phone is straightened so the screen is upright. Text never sits under a finger: it wraps around the fingertip.
- **Every save slide** shows the review card with Confirm / Edit / Cancel, then "Saved to [Item]".

**The five slide jobs:** 1 the hook (the whole story at a glance: save, Confirm, later recall); 2 the situation; 3 the save, or the turn (the news, the document arriving, the rabbit hole); 4 the later question in a new chat; 5 the payoff or next step.

**The five picture templates:**
1. **Phone in hand.** A moment away from a desk: a quick question, a note in the car, at the store, in the yard, on site; the rabbit hole on the phone; the next step at the end.
2. **Two monitors.** Office desk work: an earlier chat on one screen and a new chat on the other, a document beside the records, or two AIs side by side.
3. **Phone + laptop.** Saved on the phone, used on the laptop. Use it where the story's point is that the same records reach every device, most often on slide 1.
4. **Take a picture.** Any photo save: a label, a receipt, a delivery ticket, a permit card, a place. The background stays the same (a phone photographing papers on a table); the chat shows the actual photo.
5. **Laptop.** Sit-down work for people without an office setup: students, writers, freelancers, homeowners doing totals, plans and comparisons.

**"This example" label on slide 1 (founder, December 14, 2026):** so the reader sees the story comes from a specific Item (a database), not just a chat.
- **Where:** on slide 1, in the left panel, directly above the headline. Keep the same gap below "Your AI. Your data. Your way." that the headline had; move everything below down to make room.
- **Look:** brand yellow (#F2A900), left-aligned with the headline, about 24 px, no box and no shadow. It pairs with "A database you can talk to." (the label names the database; the closing line says what it is), so keep yellow for only these two lines.
- **Three lines:** `This example:` / the Showcase Item in bold / the Showcase feature in parentheses. Use "This example:", not "This Showcase example:".
- **Names** come from the Showcase Map (Story Code Cross-Reference):

| Code | Item (line 2) | Feature (line 3) |
|---|---|---|
| STU | History 210 Research Paper | (Term Papers) |
| WRI | Series Bible | (Book Writing) |
| AGC | Fernwood Studio | (Agentic Coding) |
| HOM, RUR | 72 Bellwether Farm Road | (Homeownership) |
| INV | Home Furnishings | (Home Inventory) |
| REN | Upstairs Bathroom Remodel | (Renovations) |
| LAN | Maple Street House | (Rental Property) |
| DEA | Elm Street 12-Unit Garden Apartments * | (Deal Analysis) |
| BOA | 2023 Sabre 45 Salon Express | (Boats) |
| VEH | 2021 Airstream Flying Cloud 25 * | (RVs) |
| EQP | D5 Dozer | (Heavy Equipment) |
| STA | Harbor Lane Studio LLC | (Business Startup) |
| FRE | Cedar & Pine Bakery Rebrand | (Client Projects) |
| RES | Mid-Atlantic Coffee Roasters | (Sales Pipeline) |
| BIZ | Northline Travel | (Business Processes) |
| AIP | Newsletter Launch Plan | (Project Planning) |
| LIF | Family Move Spring 2027 | (Moving) |
| FAM | Where Things Are | (Estate Records) |
| BRD | Oak Hollow HOA Board | (HOAs & Boards) |
| COL | Wine Collection | (Collections) |
| HOB | Vegetable Garden Log | (Gardening) |

\* Too long for one line at this size. Proposed slide-only names, pending founder approval: "Elm Street Apartments" and "2021 Airstream Trailer". Course Management (School) has no code or Item yet. Full decision, rejected placements and a mockup: Social Media Item record "Story slides — General note 1".

**Phone and laptop on the last two slides (founder, December 14, 2026):** when the last two slides would show the same screen image, put one on the phone and the other on the laptop (either order). This shows that you can come back later, on any device, and get the same data. Where it applies, this rule takes precedence over the pick in `review/slide-templates.csv` for that slide.

**Choosing:** choose by the storyline, slide by slide, never by silo. A story can switch templates between slides (for example laptop → take a picture → phone in hand). Pick the place where that slide's moment really happens. Each story's picks are in `review/slide-templates.csv`, locked by the founder on December 13, 2026 after a story-by-story check of slides 2–5: use them as written; do not change a pick while building a story.

---

## 4. Post text (founder-approved format, BIZ-001 style)

Every post ends with the same two lines (founder, December 13, 2026):
```
ProSimulo: Your AI. Your data. Your way.
prosimulo.ai/<landing>
```
- Use plain links only: no tracking codes, no shorteners.
- Use the Item's own landing link in the post text; slide 5 points to the Showcase.

**Habit line:**
- Remember it: `AI forgets. Don't let it.` (founder, December 13, 2026: "Forget it" clashed with the campaign hook; the old "Chat it / Snap it / Attach it. Confirm it. Forget it." lines are retired). Say "take a picture", never "snap".
- For the other five structures, use the structure's habit line in section 2a.

**Hook and forward line (every format):**
- The first line is the recognition hook: the problem the reader already feels, in their words, matching slide 1. No product name. In the long, Threads, X and Bluesky versions it starts with ➡️ and the words are set in look-alike bold letters (Unicode mathematical sans-serif bold); characters with no bold form, such as "?", stay plain. Example: "➡️ 𝗖𝗼𝘂𝗹𝗱 𝘆𝗼𝘂𝗿 𝗸𝗶𝗱𝘀 𝗳𝗶𝗻𝗱 𝘁𝗵𝗲 𝗱𝗲𝗲𝗱?" Keep it short enough to fit one line on a phone, alone on its line. Reddit keeps plain text.
- In the long and Threads versions, the second line says what ProSimulo is: "ProSimulo saves what matters from your AI chats, so a new chat can find it years later." Otherwise name ProSimulo only in the closing two lines.
- Before the closing two lines, add one forward line that names who to send it to, for example: "Send this to whoever would have to find it."

**Long version (LinkedIn, Facebook, Instagram; same text in three separate posts; 5 slides):**
1. The hook line (➡️ plus bold hook).
2. The ProSimulo line.
3. The habit line.
4. How it works, matching the kind of save:
   - Casual: "You don't [keep a log / build a spreadsheet / …]. When you [mention/photograph/attach] …, your AI drafts it as a record. You add what matters in your own words. Nothing is saved until you confirm."
   - Intentional: "When something important arrives, send it to your AI and say save it. It pulls out what matters and drafts the record. You add anything else in your own words. Nothing is saved until you confirm."
5. "In our [Item] example, a made-up …, [what was saved]. [Time] later, in a brand-new chat: "[question]?""
6. The real answer as 3–5 bullets (•).
7. One closing line, for example: "The [thing] outlived the chat it was made in."
8. The closing two lines.

**Threads (medium; 5 slides; 500-character limit):**
- Hook line, then the ProSimulo line, then the habit line plus one sentence on how it works, then "In our [Item] example, a new chat … brought back …", then the closing two lines.

**X and Bluesky (short; same text in two separate posts; 4 slides only):**
- Hook, then the habit line, then one "In our … example" sentence, then the closing two lines.
- X must stay under 280 characters. Count a link as 23 characters and an emoji as 2.
- X is always a single post, never a thread.

**Reddit (r/ProSimulo only; Postpone account 72328; publishing DRAFT):**
- Title: "[Time] after [moment]: "[question]?""
- Body: two short paragraphs (the save, then the recall) and "ProSimulo: Your AI. Your data. Your way. Example: prosimulo.ai/<landing>".
- Attach the 5 slides.
- Write no "Disclosure:" label.
- Posts in topic subreddits are optional and teach a method in plain words: "I'm building ProSimulo… made-up … we use for demos."

---

## 5. Parking (Metricool brand 8365724, America/New_York)

- **Dates:** park on the next open day in the **2028** sequence (stories started January 1, 2028), at 9:00 AM, one story per day. Check the calendar first with `getScheduledPosts`.
  - Jan 17, 2028 is held for AIP-002.
  - Jan 18–24, 2028 are STU, STA, AIP-001, REN, INV, LAN and HOM.
  - The next open day is Jan 25, 2028.
- **All posts are drafts:** `draft: true`.
- **One post per network** (never combine networks in one post): LinkedIn, Facebook, Instagram, X, Bluesky, Threads.
- **Image descriptions are required:** `mediaAltText` on every slide, in the form "Slide N: …" describing what the chat shows.
- **Images:** use raw GitHub URLs from `rcgore/prosimulo-media/main/stories/<ID>/<ID>-c<n>.png`. When replacing an image, add `?v=2` to the URL.
- **Updating a post:** `updateScheduledPost` changes the post's id but keeps its uuid, so log both.

---

## 6. Workflow and approvals

1. **Gather:** read the story's Story Library record and the Item's records.
2. **Build:** write the config, build the slides and check them visually.
3. **Get approval:** present to the founder one story at a time, with the slides and all post texts (long, Threads, X/Bluesky, Reddit) together.
4. **On approval:**
   - Push the slides to `stories/<ID>/`.
   - Create the 6 Metricool drafts.
   - Create the Postpone Reddit draft.
5. **Update the Story Library record (Item d5b87f3d-…):** append a section, never overwrite. Set `story.status`, `story.publishDate`, `story.carouselFormat` and `story.habitLine`. Prepare the review and wait for the founder's "Confirm".
6. **Any change to a ProSimulo record needs the founder's explicit Confirm.** Never confirm on your own.
7. **Commits:** commit as "Claude" with the attribution lines, push with `git -c push.negotiate=true push origin main`, then check the raw URL returns 200.

---

## 7. Approved examples

| ID | Mode | Item / landing | Parked |
|---|---|---|---|
| BIZ-001 | Chat it | Northline / northline | 2028-01-16 |
| STU-001 | Chat it | History 210 Research Paper / history-paper | 2028-01-18 |
| STA-001 | Chat it | Harbor Lane Studio LLC / harbor-lane | 2028-01-19 |
| AIP-001 | Chat it | Newsletter Launch Plan / newsletter-plan | 2028-01-20 |
| REN-001 | Chat it | Upstairs Bathroom Remodel / bathroom-remodel | 2028-01-21 |
| INV-001 | Snap it | Home Furnishings / home-inventory | 2028-01-22 |
| LAN-001 | Attach it | Maple Street House / maple-street | 2028-01-23 |
| HOM-001 | Chat it | 72 Bellwether Farm Road (HVAC) / farmhouse | 2028-01-24 |

The configs are in `templates/` and the slides are in `stories/<ID>/`. The full post texts are in each Story Library record.
