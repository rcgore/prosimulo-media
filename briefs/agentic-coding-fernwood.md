# Agentic Coding: Fernwood Studio story briefs

- **Silo:** Agentic Coding / using more than one AI
- **Item:** Fernwood Studio — Website Relaunch (Showcase, `d3c6bd9b-b5af-4305-94df-81bc8a03e80c`)
- **Landing:** prosimulo.ai/website-relaunch
- **Rules:** follow `STORY_SPEC.md` (real-dialog rule, Template B, post formats, parking).
- **Status:** drafted December 1, 2026, for founder review.

**Cast** (all made up)
- Maya Ortiz owns the studio and makes every decision.
- Theo Lin is the freelance developer; he builds in Cursor.
- Claude plans and keeps the records.
- ChatGPT writes the copy.
- Grok checks outside rules, prices and listings.

**How to use a brief**
- **Slides 1–2 are staged.** They may show only what's in the named records.
- **Slide 4 must be real.** Run the recall question against the Item and trim the answer only for length.
- **"Who"** is the person typing in the story. Slide titles use the assistant or app named.
- **Save types:**
  - *Casual* means the thing worth saving comes up in passing.
  - *Intentional* means something arrives and is saved on purpose (see STORY_SPEC §1).
- **Modes:** 💬 Chat it, 📸 Snap it, 📎 Attach it.

---

## A. Briefs and decisions the agent must follow

### 1. Which brief is current?
- **Save:** intentional · 💬 Chat it
- **Who:** Maya, with Claude
- **Slide 1:** "Brief v2 is the one. Theo builds from this." → AI drafts **Site brief v2** (scope, rules, launch Jan 18, acceptance)
- **Slide 2:** "Yes, and mark v1 superseded so nobody builds from it." → **Site brief v1 (superseded)**
- **Gap:** two weeks later
- **Recall (Theo, in Cursor):** "Which brief do I build from, and what should I ignore?"
- **Real answer from:** Site brief v2; Site brief v1 (superseded); Prompt saved for Cursor
- **Watch:** this overlaps #61. Merge or keep one.

### 2. The class-page plan changed
- **Save:** casual · 💬
- **Who:** Maya, with Claude, reviewing booking questions
- **Slide 1:** "Most people ask about a date, not a class type. Let's do one page per session instead." → **Decision — one page per class session**
- **Slide 2:** "Yes, and include why: the booking questions." → **Booking questions — September and October** (71% asked about a date)
- **Gap:** weeks later
- **Recall (ChatGPT, writing class copy):** "Which class-page design is current, and what did it replace?"
- **Real answer from:** Decision — one page per class session; Decision — class pages by type (superseded); Booking questions

### 3. Why not Shopify?
- **Save:** casual · 💬
- **Who:** Maya, with Claude
- **Slide 1:** "Let's keep our site and build on it. Shopify is more than we need." → **Decision — rebuild on the existing site, not Shopify**
- **Slide 2:** "Yes, and include that we ruled out Squarespace too." → same record (ruled out: Shopify, Squarespace)
- **Gap:** months later
- **Recall (a new AI joining the project):** "Why are we rebuilding the old site instead of using Shopify?"
- **Real answer from:** the decision record; Project overview

### 4. Stripe, not Square
- **Save:** casual · 💬
- **Who:** Maya, with Claude
- **Slide 1:** "We already take cards on Stripe in the studio. Use that online too." → **Decision — Stripe for online payments**
- **Slide 2:** "Yes, and note Square was ruled out." → same record
- **Gap:** weeks later
- **Recall (Theo, in Cursor, before building checkout):** "Which payment provider do I use, and do I have access?"
- **Real answer from:** Decision — Stripe; Stripe access granted to Theo

### 5. Do I build a chat widget?
- **Save:** casual · 💬
- **Who:** Maya, with Claude
- **Slide 1:** "No live chat at launch. A contact form is enough." → **Decision — no live chat at launch**
- **Slide 2:** "Yes, and say we answer within one business day." → same record
- **Gap:** weeks later
- **Recall (Theo, in Cursor):** "Should the site have a chat widget?"
- **Real answer from:** Decision — no live chat at launch

### 6. Gift cards at checkout?
- **Save:** casual · 💬
- **Who:** Maya, with Claude
- **Slide 1:** "Let's hold gift cards until after launch." → **Decision — gift cards wait until after launch**
- **Slide 2:** "Yes, and say we revisit in March." → same record
- **Gap:** weeks later
- **Recall (Theo, in Cursor):** "Should checkout have a gift card field?"
- **Real answer from:** the gift-card decision; Grok review (caught the field); Cursor's response (removed it)

### 7. Where must the refund policy appear?
- **Save:** intentional · 💬
- **Who:** Maya, with Claude
- **Slide 1:** "Here's our cancellation policy: full refund up to 48 hours before, studio credit after." → **Decision — class cancellation policy**
- **Slide 2:** "Yes, and it has to show on every session page and at checkout." → same record
- **Gap:** weeks later
- **Recall (Claude, before launch):** "Where does the refund policy have to appear, and is it there now?"
- **Real answer from:** cancellation decision; Check — whole site against the records; Sign-off — checkout changes

### 8. Shipping and pickup
- **Save:** casual · 💬
- **Who:** Maya, with Claude
- **Slide 1:** "Flat $12 shipping in the US, free pickup at the studio." → **Decision — shipping and pickup**
- **Slide 2:** "Yes, and US only for now." → same record
- **Gap:** weeks later
- **Recall (Theo, in Cursor):** "What do I charge for shipping, and is shipping taxed?"
- **Real answer from:** shipping decision; Bug — tax applied to shipping (fixed: tax on items only); Production settings list

### 9. Do we need a new newsletter platform?
- **Save:** casual · 💬
- **Who:** Maya, with Claude
- **Slide 1:** "Let's stay on our current email service." → **Decision — keep the current email service**
- **Slide 2:** "Yes, and note the free plan covers 1,000 subscribers." → same record
- **Gap:** weeks later
- **Recall (ChatGPT, drafting the welcome email):** "Which email service are we on, and how many subscribers can we have?"
- **Real answer from:** email decision; Goals and success measures (1,200 by June); Newsletter announcement (860 now)
- **Watch:** the real answer may flag that the June goal is above the free plan's 1,000 limit. That's a strong moment.

## B. The agent asks before coding

### 10. What did Cursor flag?
- **Save:** intentional · 📎 Attach it (Theo pastes Cursor's gap report)
- **Who:** Theo, with Claude
- **Slide 1:** "Here's what Cursor flagged before coding. Save it." → **Cursor pre-build review** (3 gaps)
- **Slide 2:** "Yes, and add Maya's answers." → **Owner decisions on Cursor's review**
- **Gap:** weeks later
- **Recall (Theo):** "What did Cursor flag before coding, and what did we decide?"
- **Real answer from:** Cursor pre-build review; Owner decisions on Cursor's review

### 11. Does the shop match the inventory?
- **Save:** intentional · 📎 (inventory spreadsheet)
- **Who:** Maya, with Claude
- **Slide 1:** "Here's the inventory spreadsheet. Import it once." → **Inventory spreadsheet — summary** (24 pieces, $1,662)
- **Slide 2:** "Yes, and after that the site is the inventory." → **Owner decisions on Cursor's review** (item 1)
- **Gap:** two weeks later
- **Recall (Maya, while Cursor builds the shop):** "Does the shop match the inventory?"
- **Real answer from:** Claude check — shop pages on staging (24 imported, 2 without photos, $40/$42 mug)

### 12. Why was the library upgrade rolled back?
- **Save:** casual · 💬
- **Who:** Theo, with Claude
- **Slide 1:** "Version 5 broke the past-session redirect. Rolling back to 4." → **Note — calendar library stays on version 4**
- **Slide 2:** "Yes, and revisit in February, after launch." → same record
- **Gap:** months later
- **Recall (Cursor or Theo):** "Can I upgrade the calendar library?"
- **Real answer from:** library note; Owner decisions (past sessions redirect to /classes)
- **Watch:** overlaps #38. Merge or keep one.

### 13. What blocked checkout testing?
- **Save:** casual · 💬
- **Who:** Theo, with Claude
- **Slide 1:** "Can't test checkout. I'm not on the Stripe account yet." → **Open — Stripe access for Theo**
- **Slide 2:** "Yes, and Maya said by November 30." → same record
- **Gap:** one week later
- **Recall (Maya):** "Is Theo still blocked on checkout?"
- **Real answer from:** Stripe open item (resolved); Stripe access granted to Theo

### 14. Two records disagree: which wins?
- **Save:** intentional · 💬
- **Who:** Maya, with Claude, at kickoff
- **Slide 1:** "Rule: every decision goes in the records, and if a chat and a record disagree, the record wins." → **Kickoff — roles and working rules**
- **Slide 2:** "Yes, and old plans get marked SUPERSEDED, never deleted." → same record
- **Gap:** weeks later
- **Recall (Theo, in Cursor):** "The cart says $65 and the price list says $75. Which is right?"
- **Real answer from:** Class price list — updated November 1; Grok review; Cursor's response; Kickoff rules

## C. Checking work against the records

### 15. Which pages still show $65?
- **Save:** intentional · 📎 (Claude's copy check)
- **Who:** Maya, with Claude
- **Slide 1:** "Check the session pages against the price list." → **Check — session page copy against the records** (4 of 9 had old prices)
- **Slide 2:** "Yes, and note which ones are fixed." → same record (2 fixed, 2 still $65)
- **Gap:** one week later
- **Recall (Maya):** "Are any pages still showing the old $65 price?"
- **Real answer from:** copy check; Cursor's response (no page or cart shows $65 now)
- **Watch:** overlaps #28. Merge or keep one.

### 16. Does the homepage contradict a decision?
- **Save:** intentional · 📎 (ChatGPT's homepage draft)
- **Who:** Maya, with Claude
- **Slide 1:** "Here's ChatGPT's homepage draft. Check it against our decisions." → **Check — homepage copy v1 against the records**
- **Slide 2:** "Yes, and note what it found." → same record (gift cards line conflicts)
- **Gap:** days later
- **Recall (Maya):** "Does anything on the homepage contradict what we decided?"
- **Real answer from:** homepage check; gift-card decision; whole-site check (no gift card mentions remain)
- **Watch:** overlaps #27. Merge or keep one.

### 17. What does each class cost now?
- **Save:** intentional · 📎 (Maya's new price sheet)
- **Who:** Maya, with Claude
- **Slide 1:** "New prices start November 1. Save them." → **Class price list — updated November 1**
- **Slide 2:** "Yes, and note glaze night is new." → same record
- **Gap:** weeks later
- **Recall (ChatGPT, writing session copy):** "What does each class cost now, and how do we compare locally?"
- **Real answer from:** price list; Grok check — local class prices

### 18. What still doesn't match before launch?
- **Save:** casual · 💬
- **Who:** Maya, with Claude
- **Slide 1:** "Before launch, compare every page with the records." → **Check — whole site against the records, before launch**
- **Slide 2:** "Yes, and list what's still mismatched." → same record (3 mismatches)
- **Gap:** one week later
- **Recall (Maya):** "What on the site still doesn't match the records?"
- **Real answer from:** whole-site check; privacy open item; shop check

### 19. What must the privacy page say?
- **Save:** casual · 💬
- **Who:** Maya, with Claude
- **Slide 1:** "We count visits without cookies. The privacy page has to say so." → **Open — privacy page sentence**
- **Slide 2:** "Yes, and it's due before launch." → same record
- **Gap:** weeks later
- **Recall (Maya):** "What does the privacy page need, and is it done?"
- **Real answer from:** privacy open item; whole-site check (still missing)

## D. Handoffs between AIs

### 20. What should the new writer read first?
- **Save:** intentional · 💬
- **Who:** Maya, with Claude
- **Slide 1:** "ChatGPT takes over the copy. Tell it what to read." → **Handoff note — copywriting moves to ChatGPT**
- **Slide 2:** "Yes, and tell it to ignore brief v1." → same record
- **Gap:** the same week, in a different AI
- **Recall (ChatGPT, first day on the job):** "I'm writing Fernwood's copy. What do I read first, and what do I ignore?"
- **Real answer from:** handoff note; Site brief v2; Site brief v1 (superseded); Class price list

### 21. Which words are banned?
- **Save:** casual · 💬
- **Who:** Maya, with Claude
- **Slide 1:** "Say 'class,' not 'workshop.' And never 'artisanal.'" → **Copy style notes for ChatGPT**
- **Slide 2:** "Yes, and prices only come from the price list." → same record
- **Gap:** weeks later
- **Recall (ChatGPT):** "What are the rules for Fernwood copy?"
- **Real answer from:** style notes

### 22. Which AI touched what?
- **Save:** casual · 💬
- **Who:** Maya, with Claude
- **Slide 1:** "Keep a log of which assistant did what." → **Assistant activity log**
- **Slide 2:** "Yes, and update it every week." → same record
- **Gap:** weeks later
- **Recall (Theo):** "Who wrote the session page template, and who checked it?"
- **Real answer from:** activity log; ChatGPT draft — session page template; copy checks

### 23. Can the Guild listing link to the calendar?
- **Save:** casual · 💬 (Grok's findings)
- **Who:** Maya, with Grok
- **Slide 1:** "What are the Makers Guild listing rules?" → **Grok check — Makers Guild listing rules** (one link; listings close the 1st of the prior month)
- **Slide 2:** "Yes, and save that for the January listing." → same record
- **Gap:** weeks later, in Claude
- **Recall (Maya, in Claude):** "Can our January Guild listing link to the new class calendar?"
- **Real answer from:** Guild check; Project overview (launch Jan 18)
- **Watch:** the real answer should flag the conflict: the listing is due before the calendar goes live.

### 24. What tax applies to a pickup order?
- **Save:** casual · 💬 (Grok's findings)
- **Who:** Theo, with Grok
- **Slide 1:** "What sales tax applies to our shop orders?" → **Grok check — sales tax on shop orders**
- **Slide 2:** "Yes, and note pickup in Columbia County counts." → same record
- **Gap:** weeks later, in Cursor
- **Recall (Theo, in Cursor):** "What tax do I charge on a pickup order?"
- **Real answer from:** tax check; Production settings list (8%); Bug — tax applied to shipping

### 25. Pick up where Claude left off
- **Save:** intentional · 💬
- **Who:** Theo, with Claude, at the end of a session
- **Slide 1:** "I'm out of time. Write down where checkout stands." → **Handoff — checkout work, where Claude left off**
- **Slide 2:** "Yes, and list what to read first." → same record
- **Gap:** next day, in a different AI
- **Recall (Theo, in ChatGPT or Cursor):** "Pick up checkout where Claude left off. What's done and what's next?"
- **Real answer from:** handoff note; Cursor's response; Sign-off — checkout changes (shows progress since)

### 26. Catch me up
- **Save:** casual · 💬
- **Who:** Maya, with Claude, after the Friday check-in
- **Slide 1:** "Summarize today's check-in." → **Weekly check-in — November 20**
- **Slide 2:** "Yes, and note photos are at 15 of 24." → same record
- **Gap:** weeks later, in a new AI
- **Recall (a new teammate's AI):** "Catch me up on the Fernwood relaunch in five lines."
- **Real answer from:** Project overview; check-ins; open items; Budget status

### 27. What did Claude's review of ChatGPT find?
- **Save:** intentional · 📎 (ChatGPT's homepage draft)
- **Who:** Maya, with Claude
- **Slide 1:** "Review ChatGPT's homepage draft against the records." → **Check — homepage copy v1 against the records**
- **Slide 2:** "Yes, and send the finding back to ChatGPT." → same record
- **Gap:** days later, in ChatGPT
- **Recall (ChatGPT):** "What did Claude's review of my homepage draft find?"
- **Real answer from:** homepage check; gift-card decision
- **Watch:** overlaps #16. Here the angle is one AI reading another's review.

### 28. Which flagged pages are fixed?
- **Save:** casual · 💬
- **Who:** Theo, with Claude
- **Slide 1:** "Cursor fixed the prices. Note it." → **Cursor's response to Grok's review** (accepted section)
- **Slide 2:** "Yes, and say a check now blocks $65 anywhere." → same record
- **Gap:** one week later
- **Recall (Maya):** "Of the pages flagged for old prices, which are fixed?"
- **Real answer from:** copy check; Cursor's response
- **Watch:** overlaps #15. Merge or keep one.

### 29. Grok reviews Cursor's checkout
- **Save:** intentional · 📎 (Grok's review)
- **Who:** Theo, with Claude
- **Slide 1:** "Grok reviewed the checkout against our decisions. Save its comments." → **Grok review — checkout build against the decisions**
- **Slide 2:** "Yes, and flag the seat-hold suggestion for Maya." → same record
- **Gap:** days later
- **Recall (Maya):** "Does checkout follow our seat-hold and refund rules?"
- **Real answer from:** Grok review; Decision — seat check at checkout; Decision — class cancellation policy; Sign-off

### 30. Which review comments were accepted?
- **Save:** casual · 💬
- **Who:** Theo, with Claude
- **Slide 1:** "Cursor took three of Grok's comments and pushed back on one." → **Cursor's response to Grok's review**
- **Slide 2:** "Yes, and say why: the saved decision says 10 minutes." → same record
- **Gap:** days later
- **Recall (Maya):** "What did Cursor accept from Grok's review, and why did it push back?"
- **Real answer from:** Cursor's response; seat-check decision; kickoff rules (the record wins)
- **Watch:** this is the strongest of the review stories. Consider merging #29 and #31 into it.

### 31. Has anyone signed off?
- **Save:** intentional · 💬
- **Who:** Theo, with Claude
- **Slide 1:** "Re-check checkout after Cursor's fixes, and sign off if it's right." → **Sign-off — checkout changes**
- **Slide 2:** "Yes, and leave the seat-hold question for Maya." → same record
- **Gap:** days later
- **Recall (Maya):** "Has another AI signed off on the checkout changes?"
- **Real answer from:** Sign-off — checkout changes; Grok review; Cursor's response

### 32. Have reviewers flagged old prices before?
- **Save:** casual · 💬
- **Who:** Theo, with Claude
- **Slide 1:** "Grok found $65 in the cart. That's the third time." → **Grok review** (issue 3)
- **Slide 2:** "Yes, and note the two earlier checks." → same record
- **Gap:** weeks later
- **Recall (Maya):** "How many times have old prices slipped back in, and where?"
- **Real answer from:** Check — session page copy; Grok review; Cursor's response (now blocked by a check)

## E. Code-level memory

### 33. What did the old booking form do?
- **Save:** intentional · 📎 (code snapshot)
- **Who:** Theo, with Claude, before the rewrite
- **Slide 1:** "Save a snapshot of the old class pages before we change anything." → **Current site code — classes**
- **Slide 2:** "Yes, and note the booking form has no seat check." → same record
- **Gap:** months later
- **Recall (Theo, in Cursor):** "What did the old booking form do, and why did we replace it?"
- **Real answer from:** code snapshot; Theo's audit; Decision — seat check at checkout

### 34. Why are class pages slow on phones?
- **Save:** intentional · 📎 (Theo's audit)
- **Who:** Theo, with Claude
- **Slide 1:** "Here's my audit of the current site." → **Theo's audit of the current site**
- **Slide 2:** "Yes, and note 62% of visits are on phones." → **Studio background**
- **Gap:** weeks later
- **Recall (Maya):** "Why did we care so much about phone speed?"
- **Real answer from:** Theo's audit (4.8 seconds); Studio background; Decision — one-page checkout

### 35. Which settings does production need?
- **Save:** intentional · 💬
- **Who:** Theo, with Claude
- **Slide 1:** "List the settings the live site needs. No secret values." → **Production settings list (no secrets)**
- **Slide 2:** "Yes, and say where the keys actually live." → same record (host settings panel)
- **Gap:** months later
- **Recall (Theo, in Cursor, setting up the server):** "Which settings does the live site need?"
- **Real answer from:** settings list
- **Watch:** slides must never show key values. The record has none.

### 36. Can we deploy on December 10?
- **Save:** intentional · 💬
- **Who:** Theo, with Claude
- **Slide 1:** "Here's our deploy checklist. Maya approved it." → **Deploy checklist**
- **Slide 2:** "Yes, and nothing goes live during the sale." → **Holiday sale on the current site**
- **Gap:** one week later
- **Recall (Theo, in Cursor):** "Can we deploy the shop on December 10?"
- **Real answer from:** deploy checklist; holiday sale (no: December 5–14 freeze)

### 37. Have we seen this seat bug before?
- **Save:** casual · 📸 Snap it (Theo's screenshot of the calendar)
- **Who:** Theo, with Claude
- **Slide 1:** screenshot + "Calendar says 8 seats, schedule says 9." → **Bug — calendar seat count off by one**
- **Slide 2:** "Yes, and note the fix and the new check." → same record
- **Gap:** weeks later
- **Recall (Theo, in Cursor):** "Seat counts look off again. Have we seen this before?"
- **Real answer from:** seat bug (cause: held seats counted as sold; check 8)

### 38. Can I upgrade that library?
- **Save:** casual · 💬
- **Who:** Theo, with Claude
- **Slide 1:** "Rolled the calendar library back to 4. Version 5 broke the redirect." → **Note — calendar library stays on version 4**
- **Slide 2:** "Yes, and Maya approved waiting until after launch." → same record
- **Gap:** months later
- **Recall (Cursor, suggesting upgrades):** "Should I upgrade the calendar library to version 5?"
- **Real answer from:** library note
- **Watch:** overlaps #12. Keep one.

### 39. What broke last time we changed checkout?
- **Save:** casual · 💬
- **Who:** Theo, with Claude
- **Slide 1:** "Tax was getting added to shipping. Fixed it." → **Bug — tax applied to shipping in the cart total**
- **Slide 2:** "Yes, and note the check we added." → same record
- **Gap:** weeks later
- **Recall (Theo, in Cursor, before changing checkout again):** "What broke the last time we changed checkout?"
- **Real answer from:** tax bug; seat bug

### 40. When did Theo get Stripe access?
- **Save:** intentional · 💬
- **Who:** Maya, with Claude
- **Slide 1:** "Added Theo to Stripe as a developer." → **Stripe access granted to Theo**
- **Slide 2:** "Yes, and the first test checkout passed." → same record
- **Gap:** weeks later
- **Recall (Theo):** "When did I get Stripe access, and what have we tested?"
- **Real answer from:** Stripe access granted; Sign-off — checkout changes

## F. Schedule and launch

### 41. What's still open before launch?
- **Save:** casual · 💬
- **Who:** Maya, with Claude
- **Slide 1:** "Launch is January 18. Keep a list of what's open." → **Project overview**
- **Slide 2:** "Yes, and note the photos are due December 6." → **Open — product photos**
- **Gap:** weeks later
- **Recall (Maya):** "What's still open before launch, soonest first?"
- **Real answer from:** open items; whole-site check; shop check

### 42. Does the announcement email work yet?
- **Save:** casual · 💬
- **Who:** Maya, with Claude
- **Slide 1:** "Scheduled the announcement for January 11 to all 860 subscribers." → **Newsletter announcement email — scheduled**
- **Slide 2:** "Yes, and it links to the new shop and calendar." → same record
- **Gap:** weeks later
- **Recall (Maya):** "When does the announcement go out, and will its links work?"
- **Real answer from:** announcement record; Project overview (launch Jan 18)
- **Watch:** the real answer should catch it: the email goes out January 11, but the pages go live January 18.

### 43. How many photos are left?
- **Save:** casual · 💬
- **Who:** Maya, with Claude
- **Slide 1:** "Photographer did 15 of 24 pieces." → **Open — product photos**
- **Slide 2:** "Yes, and they're due December 6." → same record
- **Gap:** days later
- **Recall (Maya):** "How many product photos are still missing?"
- **Real answer from:** photos item; Claude check — shop pages (2 without photos on staging)

### 44. Which newsletter name, and by when?
- **Save:** casual · 💬
- **Who:** Maya, with Claude
- **Slide 1:** "Torn between Kiln Notes and Fernwood Letters." → **Open — newsletter name**
- **Slide 2:** "Yes, and I'll decide by December 10." → same record
- **Gap:** weeks later, in ChatGPT
- **Recall (ChatGPT, finishing the welcome email):** "What's the newsletter called?"
- **Real answer from:** name item (not decided); welcome email draft (name left blank)

### 45. Who posts the launch posts?
- **Save:** casual · 💬
- **Who:** Maya, with ChatGPT
- **Slide 1:** "Draft three launch posts for Instagram. I'll post them myself." → **Instagram launch posts — plan**
- **Slide 2:** "Yes, and note we have 3,400 followers." → same record
- **Gap:** weeks later
- **Recall (Maya, in Claude):** "What's the Instagram plan for launch?"
- **Real answer from:** Instagram plan

### 46. Which sessions are sold out?
- **Save:** intentional · 📎 (January schedule)
- **Who:** Maya, with Claude
- **Slide 1:** "Here's the January schedule." → **Class schedule — January 2027**
- **Slide 2:** "Yes, and Kids clay on the 16th is sold out." → same record
- **Gap:** weeks later
- **Recall (Theo, in Cursor):** "Which sessions are sold out, and can they be booked?"
- **Real answer from:** schedule; Cursor build report (sold-out session shows "Sold out")

## G. Budget and contractor

### 47. How many hours has Theo billed?
- **Save:** intentional · 📎 (invoice FW-002)
- **Who:** Maya, with Claude
- **Slide 1:** "Theo's November invoice came in." → **Invoice — Theo, November 1–20**
- **Slide 2:** "Yes, and it's paid." → same record
- **Gap:** weeks later
- **Recall (Maya):** "How many hours has Theo billed so far?"
- **Real answer from:** both invoices (26 hours, $1,950)

### 48. What do we still owe the photographer?
- **Save:** intentional · 📸 (deposit receipt)
- **Who:** Maya, with Claude
- **Slide 1:** receipt + "Paid the photographer's deposit." → **Deposit — product photographer**
- **Slide 2:** "Yes, and the rest is due on delivery." → same record
- **Gap:** weeks later
- **Recall (Maya):** "What do we still owe the photographer?"
- **Real answer from:** deposit ($400 due on delivery)

### 49. How much budget is left?
- **Save:** casual · 💬
- **Who:** Maya, with Claude
- **Slide 1:** "Where's the budget at?" → **Budget status**
- **Slide 2:** "Yes, and keep the projection too." → same record
- **Gap:** weeks later
- **Recall (Maya):** "How much of the $4,500 is left?"
- **Real answer from:** budget status; invoices; deposit
- **Watch:** the budget record predates the latest work. The real answer may note that.

### 50. When does hosting renew?
- **Save:** intentional · 📎 (renewal notice)
- **Who:** Maya, with Claude
- **Slide 1:** "Hosting renewal notice came in." → **Site hosting and domain**
- **Slide 2:** "Yes, and it's not part of the project budget." → same record
- **Gap:** months later
- **Recall (Maya):** "When does hosting renew, and is it in the budget?"
- **Real answer from:** hosting record (February 2027, $96 a year, outside the budget)

### 51. What will payment fees cost us?
- **Save:** intentional · 📎 (Stripe statement)
- **Who:** Maya, with Claude
- **Slide 1:** "Here's October's Stripe statement." → **Stripe fees on in-studio card sales — October**
- **Slide 2:** "Yes, and the online shop uses the same account." → same record
- **Gap:** weeks later
- **Recall (Maya):** "What should we expect to pay in fees on online sales?"
- **Real answer from:** fees record (about 3%); Goals ($1,500 a month online)
- **Watch:** no financial advice. Lay out the numbers only.

## H. Goals and results

### 52. What are we measuring at launch?
- **Save:** intentional · 💬
- **Who:** Maya, with Claude
- **Slide 1:** "Our goals: 40% of bookings online, $1,500 a month in shop sales." → **Goals and success measures**
- **Slide 2:** "Yes, and 1,200 newsletter subscribers by June." → same record
- **Gap:** months later
- **Recall (Maya):** "What are we measuring after launch?"
- **Real answer from:** goals

### 53. Why one page per session?
- **Save:** intentional · 📎 (booking question tally)
- **Who:** Maya, with Claude
- **Slide 1:** "Here's what people asked us in September and October." → **Booking questions — September and October**
- **Slide 2:** "Yes, and 71% asked about a date." → same record
- **Gap:** months later
- **Recall (a new AI):** "Why does every class session have its own page?"
- **Real answer from:** booking questions; session decision

### 54. What share of visitors are on phones?
- **Save:** casual · 💬
- **Who:** Maya, with Claude
- **Slide 1:** "About 1,900 visits a month, most on phones." → **Studio background**
- **Slide 2:** "Yes, and 62% are phones." → same record
- **Gap:** weeks later
- **Recall (Theo):** "How much of our traffic is on phones, and what did we change because of it?"
- **Real answer from:** background; one-page checkout decision; Theo's audit

### 55. Are online bookings on track for 40%?
- **Held until after the January 18 launch.** There are no launch records yet.

### 56. What's still open from launch week?
- **Held until after the January 18 launch.**

## I. The bigger point

### 57. How does this team settle conflicts?
- **Save:** intentional · 💬
- **Who:** Maya, with Claude, at kickoff
- **Slide 1:** "Roles: I decide, Theo builds, Claude keeps the records." → **Kickoff — roles and working rules**
- **Slide 2:** "Yes, and the record beats the chat." → same record
- **Gap:** weeks later
- **Recall (a new AI):** "How does this team decide which record wins?"
- **Real answer from:** kickoff rules; Cursor's response (a real example)

### 58. What did Claude flag while Cursor was building?
- **Save:** casual · 💬
- **Who:** Theo, with Claude
- **Slide 1:** "While Cursor works on checkout, check the shop pages." → **Claude check — shop pages on staging**
- **Slide 2:** "Yes, and ask me about the $40 mug." → same record
- **Gap:** days later
- **Recall (Theo):** "What did Claude flag on the shop while Cursor was building checkout?"
- **Real answer from:** shop check

### 59. Have we hit this build error before?
- **Save:** casual · 📸 (error screenshot)
- **Who:** Theo, with Claude
- **Slide 1:** screenshot + "Getting 'date is undefined' on the calendar." → **Build error — 'date is undefined' on the calendar**
- **Slide 2:** "Yes, and note the fix." → same record
- **Gap:** weeks later
- **Recall (Theo, in Cursor):** "Have we seen 'date is undefined' before?"
- **Real answer from:** build error record

### 60. Why did we reject the three-step checkout?
- **Save:** casual · 💬
- **Who:** Maya, with Claude
- **Slide 1:** "Too many steps for phone buyers. One page." → **Decision — one-page checkout, not three steps**
- **Slide 2:** "Yes, and say why: most visits are on phones." → same record
- **Gap:** months later
- **Recall (a new designer's AI):** "Why is checkout one page?"
- **Real answer from:** checkout decision; Studio background; Theo's audit

### 61. Why shouldn't Cursor read brief v1?
- **Save:** intentional · 💬
- **Who:** Theo, with Claude
- **Slide 1:** "Save the prompt I paste into Cursor." → **Prompt saved for Cursor**
- **Slide 2:** "Yes, and tell it to ignore v1." → same record
- **Gap:** weeks later
- **Recall (Cursor):** "There are two briefs. Which one do I follow?"
- **Real answer from:** prompt; Site brief v2; Site brief v1 (superseded)
- **Watch:** overlaps #1. Keep one.
