# ProSimulo Social Story Spec

This is the one place for every rule about ProSimulo social stories. Use it whether you are Claude, Cursor or another agent. If a rule here conflicts with an older note, this file wins. Change it only with the founder's approval, and add the date.

Last updated: December 2, 2026 (recall questions can state their own date).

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
  - Usually paired with Attach it or Snap it. Use **Save it.** only when there's no file.

Never describe an intentional save as casual; nobody casually happens to mention their septic report.

### Picking the moment (founder lessons)
- **Pick moments people actually care about later.** Good examples: a furnace that keeps shutting off, an insurer asking for a contents list, a lease deadline, the reason behind a decision. Bad examples: nobody tracks when the gutters were cleaned or a downspout was reattached.
- **Match how people really capture the information:**
  - Something visible (a room, equipment, a receipt): **Snap it.** Show the photo in the chat.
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

---

## 2. The real-dialog rule

- **Real answers only.** Any AI answer shown on a slide must be real. Query the Item's records (ProSimulo `query_asset_records`), use what comes back, and trim it only for length. Never invent facts.
- **Staged saves.** The save steps on slides 1–3 may be staged, but they may only show information already in the Item's records.
- **Never do a real save to build a story.** Design the script so the real run never needs a Confirm.
- **Thin Items.** If an Item doesn't have the records to support a strong story, stop. Propose new records for the Item and get the founder's Confirm before building the story (for example, the 6 HVAC records added to 72 Bellwether Farm Road on Dec 1, 2026).

---

## 3. Slides: Template B (zoomed hand-phone carousel)

- **Builder:** `templates/build_carousel.py config.json`. Examples: `templates/carousel_example_BIZ-001.json`, `templates/stu001c.json`. See `templates/CAROUSEL_TEMPLATE.md`.
- **Size:** 1080×1350, 5 slides.

**Fixed on every slide:**
- ProSimulo header with the slide number (n/N); no silo tag.
- The same hand holding the phone, zoomed about 1.6x.
- A two-line explainer band at the top: navy line, then steel-blue line.
- A step strip with the active step lit.
- Footer: "Your information. Your AI. Your control." plus the landing link.

**The 5 slides:**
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

## 4. Post text (founder-approved format, BIZ-001 style)

Every post ends with the same two lines:
```
ProSimulo gives your AI a memory you control.
prosimulo.ai/<landing>
```
- Use plain links only: no tracking codes, no shorteners.
- Use the Item's own landing link in the post text; slide 5 points to the Showcase.

**Habit line, with emoji:**
- `💬 Chat it. Confirm it. Forget it.`
- `📸 Snap it. Confirm it. Forget it.`
- `📎 Attach it. Confirm it. Forget it.`

**Long version (LinkedIn, Facebook, Instagram; same text in three separate posts; 5 slides):**
1. The problem, in one or two sentences.
2. The habit line.
3. How it works, matching the kind of save:
   - Casual: "You don't [keep a log / build a spreadsheet / …]. When you [mention/snap/attach] …, your AI drafts it as a record. You add what matters in your own words. Nothing is saved until you confirm."
   - Intentional: "When something important arrives, send it to your AI and say save it. It pulls out what matters and drafts the record. You add anything else in your own words. Nothing is saved until you confirm."
4. "In our [Item] example, a made-up …, [what was saved]. [Time] later, in a brand-new chat: "[question]?""
5. The real answer as 3–5 bullets (•).
6. One closing line, for example: "The [thing] outlived the chat it was made in."
7. The closing two lines.

**Threads (medium; 5 slides; 500-character limit):**
- Hook, then the habit line plus one sentence on how it works, then "In our [Item] example, a new chat … brought back …", then the closing two lines.

**X and Bluesky (short; same text in two separate posts; 4 slides only):**
- Hook, then the habit line, then one "In our … example" sentence, then the closing two lines.
- X must stay under 280 characters. Count a link as 23 characters and an emoji as 2.
- X is always a single post, never a thread.

**Reddit (r/ProSimulo only; Postpone account 72328; publishing DRAFT):**
- Title: "[Time] after [moment]: "[question]?""
- Body: two short paragraphs (the save, then the recall) and "ProSimulo gives your AI a memory you control. Example: prosimulo.ai/<landing>".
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
