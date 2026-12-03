# Agentic Coding: Fernwood Studio story briefs

- **Silo:** Agentic Coding / using more than one AI (**the exception to section 0**: this audience builds with coding agents)
- **Item:** Fernwood Studio — Website Relaunch (Showcase, `d3c6bd9b-b5af-4305-94df-81bc8a03e80c`)
- **Landing:** prosimulo.ai/website-relaunch
- **Rules:** follow `STORY_SPEC.md`: section 2a (six structures) and the real-dialog rule.
- **Status:** rebuilt December 3, 2026 on the six structures, 10 of each, for founder review. The December 1 version is in git history. All 96 records read December 3.
- **New records needed:** eight (marked **NEW**): a sprint master, a sprint roadmap and one record per script, drafted at the end. They make the "Map it out" structure real: plan the whole sprint in chat over many rounds, save only the final version, and don't start coding until every script is outlined.

**The idea behind this silo** (founder, December 3, 2026)
- Nobody's first draft of a coding prompt is the one worth sending to a coding agent. It takes 20–30 rounds with a chat AI to map it out; ProSimulo saves only the final version.
- A sprint is a master record, a roadmap record and one record per script. Nothing starts until the whole sprint is outlined.
- The final version still changes. When it does, ProSimulo amends that record and updates every record it touches.
- Long planning chats drift to the last shiny thing. The saved sprint keeps the intent.
- Asking the AI to analyze many records at once finds things no single record shows.

**Cast** (all made up)
- Maya Ortiz owns the studio and makes every decision. Theo Lin is the freelance developer; he builds in Cursor.
- Claude plans and keeps the records. ChatGPT writes the copy. Grok checks outside rules, prices and listings.
- Launch January 18, 2027. No deploys December 5–14 (holiday sale on the current site).

**What the records show together** (from the December 3 read)
- Decisions don't reach the work: the old $65 price was flagged three times; gift cards (ruled out November 9) showed up on the homepage and at checkout; a $40 vs. $42 mug. Every case was hand-typed text.
- Budget margin is about $216, not $300: the $4,200 projection leaves out the $84 of shipping boxes.
- Theo's pickup-tax question may already be answered in Grok's November 19 check ("picked up or delivered"), to confirm with the accountant.
- Phones in four records: 62% of visits, 4.8-second loads, Pay button below the fold (open), the seat-hold suggestion declined.
- The Makers Guild choice was due November 30 and isn't on record.
- 874 subscribers, goal 1,200, free plan to 1,000.
- All 24 shop pieces are also on Etsy until April 18, with no sync.

**Hard rules for this silo**
- Never show secrets, keys or the staging password. The settings list says where they live, not what they are.
- No financial or tax advice; tax questions go to Maya's accountant.

**Who forwards these:** a developer to their team, a founder to their freelance developer, anyone who uses a coding agent.

**Brief format** (STORY_SPEC 2a): Structure · Hook · Save · Slides · Question · Real answer from · Send to · Watch.

---

## A. Remember it (1–10)

### 1. Which brief is current?
- **Hook:** "Your coding agent just built from last month's brief."
- **Save:** intentional · 💬
- **Slide 1:** "Brief v2 replaces v1." → **Site brief v2**
- **Slide 2:** "Cursor reads v2 and the November 12 decision. Ignore v1." → **Prompt saved for Cursor**
- **Question (in Cursor):** "Which brief is current, and what should I ignore?"
- **Real answer from:** Site brief v2; v1 (superseded); prompt
- **Send to:** your developer

### 2. Gift cards at checkout?
- **Hook:** "The agent added a feature the owner said no to."
- **Save:** casual · 💬
- **Slide 1:** "No gift cards at launch; revisit in March." → **Decision — gift cards wait until after launch**
- **Slide 2:** same
- **Question:** "Do we take gift cards at checkout?"
- **Real answer from:** gift-card decision; Grok review (caught the field); Cursor's response (removed it)
- **Send to:** your developer

### 3. Where must the refund policy appear?
- **Hook:** "One sentence that has to be on every page that sells something."
- **Save:** intentional · 💬
- **Slide 1:** "Full refund up to 48 hours; after that, credit." → **Decision — class cancellation policy**
- **Slide 2:** "On every session page and at checkout." → same
- **Question:** "Where must the cancellation policy appear?"
- **Real answer from:** cancellation decision; whole-site check; checkout sign-off
- **Send to:** your developer

### 4. Why was the library upgrade rolled back?
- **Hook:** "Someone's about to upgrade a dependency you already rolled back."
- **Save:** casual · 💬
- **Slide 1:** "Version 5 broke the past-session redirect." → **Note — calendar library stays on version 4**
- **Slide 2:** "Stay on 4 until after launch." → same
- **Question (in Cursor):** "Can I upgrade the calendar library?"
- **Real answer from:** library note
- **Send to:** your developer

### 5. Can we deploy on December 10?
- **Hook:** "Friday deploy, holiday sale running. What could go wrong?"
- **Save:** intentional · 💬
- **Slide 1:** "No site changes during the sale, December 5–14." → **Holiday sale on the current site**
- **Slide 2:** "Deploy checklist: no deploys December 5–14." → **Deploy checklist**
- **Question:** "Can we deploy on December 10?"
- **Real answer from:** holiday sale; deploy checklist
- **Send to:** your developer

### 6. Have we seen this seat bug before?
- **Hook:** "A bug you fixed in November is back in January."
- **Save:** casual · 📸 (the staging screenshot)
- **Slide 1:** "Calendar shows one fewer seat." → **Bug — calendar seat count off by one**
- **Slide 2:** "Held seats counted as sold; fixed November 27; check added." → same
- **Question (in Cursor):** "Seats look off by one. Have we seen this before?"
- **Real answer from:** seat bug
- **Send to:** your developer

### 7. What broke last time we changed checkout?
- **Hook:** "Every checkout change has a history."
- **Save:** casual · 💬
- **Slide 1:** "A checkout change taxed the $12 shipping fee." → **Bug — tax applied to shipping**
- **Slide 2:** "Fixed the same day; check added." → same
- **Question:** "What broke the last times we changed checkout?"
- **Real answer from:** tax bug; seat bug
- **Send to:** your developer

### 8. Which settings does production need?
- **Hook:** "Launch day, and nobody knows which settings production needs."
- **Save:** intentional · 💬
- **Slide 1:** "Settings the live site needs." → **Production settings list (no secrets)**
- **Slide 2:** "Secret values stay in the host's panel." → same
- **Question:** "Which settings does production need, and where do the secrets live?"
- **Real answer from:** settings list
- **Send to:** your developer

### 9. Why one-page checkout?
- **Hook:** "The agent built a three-step checkout. The owner said no. Why?"
- **Save:** intentional · 💬
- **Slide 1:** "One page, not three steps." → **Decision — one-page checkout**
- **Slide 2:** "62% of visits are on phones." → same
- **Question:** "Why did we reject the three-step checkout?"
- **Real answer from:** checkout decision; Theo's audit; Studio background
- **Send to:** your developer

### 10. Why one page per session?
- **Hook:** "The data behind a design decision."
- **Save:** intentional · 📎 (booking questions export)
- **Slide 1:** "142 booking questions; 71% about a date." → **Booking questions — September and October**
- **Slide 2:** "One page per session, plus a calendar." → **Decision — one page per class session**
- **Question:** "Why one page per session instead of class-type pages?"
- **Real answer from:** booking questions; session decision
- **Send to:** your developer

---

## B. Map it out (11–20)

*Plan in chat over many rounds; save only the final version; nothing starts until the whole sprint is outlined.*

### 11. The sprint, mapped before a single prompt **(NEW records)**
- **Hook:** "Twenty-five rounds of planning in chat. One clean sprint saved."
- **Slide 1:** the end of a long planning chat: "Final: six scripts, in this order, with these checks." → **Sprint — pre-launch fixes (master)** *(NEW)*
- **Slide 2:** AI drafts the master, the roadmap and one record per script. → **Sprint roadmap** *(NEW)*; **Script 1–6** *(NEW)*
- **Slide 3:** "8 records ready. Nothing has been saved. Confirm to save, Edit to revise, or Cancel to discard."
- **Question (in Cursor, a new session):** "Read the sprint. What's script 1, and what must it not do?"
- **Real answer from:** sprint master; roadmap; Script 1
- **Send to:** your developer
- **Watch:** the hero story for this silo.

### 12. Don't start until it's outlined
- **Hook:** "Starting the agent before the plan is done costs more than the plan."
- **Slide 1:** chat: "Is every script outlined?" → roadmap *(NEW)*
- **Slide 2:** AI checks each script for goal, inputs and acceptance checks. → Script 1–6 *(NEW)*
- **Question:** "Is every script in the sprint ready to hand to Cursor, or is anything blocked?"
- **Real answer from:** roadmap (Scripts 5 and 6 wait on Maya's decisions)
- **Send to:** your developer

### 13. One script, one record **(NEW)**
- **Hook:** "One prompt per job. Saved where every agent can read it."
- **Slide 1:** chat: "Final Script 1: prices from one data file, plus a check that fails the build." → **Script 1 — one price source** *(NEW)*
- **Slide 2:** same
- **Question (in Cursor):** "What does Script 1 change, and how do I know it worked?"
- **Real answer from:** Script 1; Class price list; Site brief v2 rule
- **Send to:** your developer

### 14. The original brief
- **Hook:** "Brief v1 was wrong in a useful way."
- **Slide 1:** chat: "Brief v2, after the session decision." → **Site brief v2**
- **Slide 2:** AI shows what changed from v1. → v1 (superseded)
- **Question:** "What changed between brief v1 and v2, and why?"
- **Real answer from:** both briefs; session decision
- **Send to:** your developer

### 15. Gaps before coding
- **Hook:** "Ask the agent to find the gaps before it writes a line."
- **Slide 1:** "Read the brief; report gaps before coding." → **Prompt saved for Cursor**
- **Slide 2:** Cursor's three gaps. → **Cursor pre-build review**
- **Question:** "What did Cursor flag before building, and what did the owner decide?"
- **Real answer from:** pre-build review; Owner decisions on Cursor's review
- **Send to:** your developer

### 16. Who does what
- **Hook:** "Three AIs and a human. Write down who does what."
- **Slide 1:** "Claude plans, ChatGPT writes, Grok checks, Cursor builds." → **Kickoff — roles and working rules**
- **Slide 2:** "Every decision is saved here." → same
- **Question:** "Who does what on this project, and which record wins a conflict?"
- **Real answer from:** kickoff rules; Grok handoff note; copy handoff
- **Send to:** your team

### 17. The deploy checklist
- **Hook:** "Launch day is a checklist, not a vibe."
- **Slide 1:** chat: "Final deploy steps." → **Deploy checklist**
- **Slide 2:** same
- **Question:** "What has to pass before anything goes live?"
- **Real answer from:** deploy checklist; whole-site check
- **Send to:** your developer

### 18. The demo kit
- **Hook:** "Can a coding agent build from records alone?"
- **Slide 1:** "Two exercises, from an empty folder." → **Demo build kit**
- **Slide 2:** same
- **Question (in any coding agent):** "Read every record in Fernwood. List any records that conflict and which one wins."
- **Real answer from:** Demo build kit; conflicting records
- **Send to:** anyone who uses a coding agent

### 19. Launch week, mapped
- **Hook:** "January 11 to 18: what happens when."
- **Slide 1:** chat: "Email, launch, posts, Guild link." → announcement; Instagram plan
- **Slide 2:** AI lays out launch week. → schedule; deploy checklist
- **Question:** "What happens in launch week, day by day?"
- **Real answer from:** announcement email; Instagram plan; launch date; schedule
- **Send to:** your team

### 20. Handoff between agents
- **Hook:** "Your coding agent's report becomes everyone's memory."
- **Slide 1:** "Cursor's build report, pasted into Claude." → **Cursor build report — calendar and session pages**
- **Slide 2:** "Saved; Cursor doesn't write to ProSimulo." → **Prompt saved for Cursor**
- **Question:** "What did Cursor build on staging, and what's left?"
- **Real answer from:** build report; whole-site check
- **Send to:** your developer

---

## C. Stay on course (21–30)

*A long chat drifts; the saved sprint pulls it back.*

### 21. Switching frameworks mid-sprint
- **Hook:** "Two hours into planning, the chat is debating a framework rewrite."
- **Slide 1:** → **Sprint — pre-launch fixes (master)** *(NEW)*
- **Slide 2:** a long chat comparing frameworks
- **Question:** "Is a framework change part of this sprint?"
- **Real answer from:** sprint master (out of scope); Decision — rebuild on the existing site
- **Send to:** your developer
- **Watch:** strongest Stay on course story.

### 22. Animations
- **Hook:** "An hour on calendar animations, with the Pay button still hidden on small phones."
- **Slide 1:** → sprint master
- **Slide 2:** a chat about animations
- **Question:** "What's in the sprint for phones?"
- **Real answer from:** Script 4 (Pay button); checkout issue
- **Send to:** your developer

### 23. Gift cards, again
- **Hook:** "The chat is designing gift cards. The owner said March."
- **Slide 1:** → gift-card decision
- **Slide 2:** a chat about gift card flows
- **Question:** "Are gift cards in scope?"
- **Real answer from:** gift-card decision (revisit March 2027); sprint master
- **Send to:** your developer

### 24. A chat widget
- **Hook:** "Live chat would be nice. It was ruled out."
- **Slide 1:** → no-live-chat decision
- **Slide 2:** a chat about chat widgets
- **Question:** "Did we decide on live chat?"
- **Real answer from:** Decision — no live chat at launch
- **Send to:** your developer

### 25. Shopify, one more time
- **Hook:** "Every few weeks, someone suggests Shopify."
- **Slide 1:** → rebuild decision
- **Slide 2:** a chat about platforms
- **Question:** "Why aren't we on Shopify?"
- **Real answer from:** Decision — rebuild on the existing site
- **Send to:** your developer

### 26. The library upgrade
- **Hook:** "The changelog looks great. You rolled back once already."
- **Slide 1:** → library note
- **Slide 2:** a chat about version 5 features
- **Question:** "Is upgrading the calendar library in this sprint?"
- **Real answer from:** library note; sprint master
- **Send to:** your developer

### 27. Perfect performance scores
- **Hook:** "Chasing a perfect score instead of the launch list."
- **Slide 1:** → roadmap *(NEW)*
- **Slide 2:** a chat about performance tuning
- **Question:** "What's next on the roadmap?"
- **Real answer from:** roadmap
- **Send to:** your developer

### 28. A wishlist feature
- **Hook:** "A new feature idea mid-sprint."
- **Slide 1:** → sprint master
- **Slide 2:** a chat about wishlists
- **Question:** "What's in scope for launch, and where do new ideas go?"
- **Real answer from:** sprint master; Site brief v2 scope
- **Send to:** your team

### 29. Re-arguing the seat hold
- **Hook:** "Ten minutes or fifteen? It's decided."
- **Slide 1:** → seat-check decision
- **Slide 2:** a chat about hold times
- **Question:** "What's the seat hold, and why wasn't Grok's suggestion taken?"
- **Real answer from:** seat-check decision; Cursor's response
- **Send to:** your developer

### 30. Mid-sprint check
- **Hook:** "Halfway through the sprint: on plan?"
- **Slide 1:** → roadmap
- **Slide 2:** a sprawling chat
- **Question:** "Which scripts are done, which are blocked, and what's next?"
- **Real answer from:** roadmap; scripts
- **Send to:** your team

---

## D. Change it once (31–40)

*One decision changes; amend that record and update everything it touches.*

### 31. Maya decides the Etsy question
- **Hook:** "One owner decision rewrites a script and the roadmap."
- **Slide 1:** "Maya: split the pieces; 12 stay on Etsy, 12 on the site."
- **Question:** "If Maya splits the pieces, which records and scripts change?"
- **Real answer from:** Open — pieces on both Etsy and the new shop; Script 5 *(NEW)*; roadmap; Inventory spreadsheet
- **Slide 3:** the real review drafting the amended Script 5 and roadmap; stop at Confirm/Edit/Cancel
- **Send to:** your developer
- **Watch:** the hero ripple story.

### 32. A class price changes
- **Hook:** "One new price. How many places does it live?"
- **Slide 1:** "Wheel class goes to $80."
- **Question:** "If the wheel price changes, where does it need to change?"
- **Real answer from:** Class price list; Script 1 *(NEW)* (one source); copy and checkout checks
- **Send to:** your developer

### 33. Launch moves a week
- **Hook:** "The launch moves. So does every date that pointed at it."
- **Slide 1:** "Launch moves to January 25."
- **Question:** "If launch moves to January 25, what else moves?"
- **Real answer from:** announcement email; Instagram plan; Guild listing; Etsy review date; deploy checklist
- **Send to:** your team

### 34. The email goes out on launch day
- **Hook:** "One date change makes a broken link go away."
- **Slide 1:** "Send the announcement January 18."
- **Question:** "What changes if the email moves to launch day?"
- **Real answer from:** Open — announcement email date; announcement record; risk list (#3)
- **Send to:** your team

### 35. The accountant answers on pickup tax
- **Hook:** "An answer arrives. One script unblocks."
- **Slide 1:** "Accountant: pickup orders get the 8%."
- **Question:** "If pickup orders are taxed, which records and scripts change?"
- **Real answer from:** Theo question — tax on pickup; Grok tax check; Script 6 *(NEW)*; production settings
- **Send to:** your developer

### 36. A session sells out
- **Hook:** "Sold out should mean can't book."
- **Slide 1:** "January 9 wheel class just sold out."
- **Question:** "What happens on the site when a session sells out?"
- **Real answer from:** schedule; build report ("Sold out"); readability check (label too faint)
- **Send to:** your developer

### 37. Photos arrive late
- **Hook:** "Photos due December 6, inside the freeze."
- **Slide 1:** "Photographer delivers December 12."
- **Question:** "If photos arrive December 12, what's affected?"
- **Real answer from:** photos item; holiday freeze; shop check (2 without photos); photographer balance
- **Send to:** your team

### 38. Newsletter name decided
- **Hook:** "A name fills in three blanks."
- **Slide 1:** "It's Kiln Notes."
- **Question:** "Where does the newsletter name need to go?"
- **Real answer from:** name item; welcome email draft (name blank); announcement
- **Send to:** your copywriter

### 39. Raising the seat hold to 15 minutes
- **Hook:** "Change a number the code and the records both hold."
- **Slide 1:** "Maya agrees to 15 minutes."
- **Question:** "If the seat hold changes, what needs updating?"
- **Real answer from:** seat-check decision; Cursor's response; sign-off note
- **Send to:** your developer

### 40. Gift cards return in March
- **Hook:** "A deferred feature comes back with history."
- **Slide 1:** "It's March. Reconsidering gift cards."
- **Question:** "What do we know about gift cards before planning them?"
- **Real answer from:** gift-card decision; homepage check; Grok review
- **Send to:** your team

---

## E. Connect the dots (41–50)

*Ask the AI to look across records that seem unrelated.*

### 41. Decisions that don't reach the work
- **Hook:** "Your agents keep shipping things you already decided against."
- **Question:** "Look across every check and review. Is anything going wrong more than once?"
- **Real answer from:** session copy check; homepage check; Grok review ("third time"); shop check ($40 vs. $42); whole-site check
- **Insight to expect:** old prices and ruled-out features keep coming back in hand-typed text.
- **Send to:** your developer
- **Watch:** the strongest story in the silo; it leads to Script 1.

### 42. The real budget margin
- **Hook:** "The margin on paper and the margin in the records."
- **Question:** "Add up everything spent and projected. What's the real margin?"
- **Real answer from:** Budget status ($4,200 projected); Theo hours (48 hours); photographer ($600); shipping supplies ($84)
- **Send to:** the owner
- **Watch:** check the arithmetic; no financial advice.

### 43. The question that's already answered
- **Hook:** "Your developer is blocked on a question your records may answer."
- **Question:** "Theo's waiting on the pickup-tax question. Does anything in the records already address it?"
- **Real answer from:** Grok check — sales tax ("picked up or delivered"; verify with the accountant); Theo question
- **Send to:** your developer
- **Watch:** facts only; the accountant confirms.

### 44. Phones, everywhere
- **Hook:** "One theme in four records."
- **Question:** "What do our records say about phone users, across everything?"
- **Real answer from:** background (62%); Theo's audit (4.8 s); checkout decision; Pay button issue; Grok's seat-hold note
- **Send to:** your developer

### 45. What's overdue
- **Hook:** "Some deadlines pass quietly."
- **Question:** "It's December 3. Which decisions were due and aren't on record?"
- **Real answer from:** Makers Guild options (due November 30); Guild rules (December 1)
- **Send to:** the owner

### 46. Double-selling
- **Hook:** "One-of-a-kind pieces, two shops, no sync."
- **Question:** "Where could the shop and Etsy collide?"
- **Real answer from:** pieces on both; keep Etsy open until April 18; inventory
- **Send to:** the owner

### 47. Subscribers vs. the free plan
- **Hook:** "Your growth goal is above your free tier."
- **Question:** "Compare the newsletter goal with the email plan."
- **Real answer from:** goals (1,200 by June); email decision (free to 1,000; $15 a month above); subscriber count (874)
- **Send to:** the owner

### 48. Which AI touched what
- **Hook:** "Four assistants, one project. Who did what?"
- **Question:** "Which assistant did what, and where did their work conflict?"
- **Real answer from:** activity log; copy checks; Grok review; Cursor's response
- **Send to:** your team

### 49. The freeze and the photos
- **Hook:** "Two dates that can't both be true."
- **Question:** "Do any of our dates conflict?"
- **Real answer from:** photos due December 6; freeze December 5–14; risk list
- **Send to:** your team

### 50. Launch readiness, honestly
- **Hook:** "Six weeks to launch. How ready are we, really?"
- **Question:** "Give an honest read on launch readiness across all the records."
- **Real answer from:** whole-site check; open items; risk list; sign-off; budget
- **Send to:** your team

---

## F. Check the work (51–60)

### 51. Cursor's build report vs. the sprint
- **Hook:** "The agent says done. Done against what?"
- **Slide 2:** 📎 Cursor's report for Script 1
- **Question:** "Check this build report against Script 1's acceptance checks."
- **Real answer from:** Script 1 *(NEW)*; price list
- **Send to:** your developer
- **Watch:** strongest Check the work story.

### 52. A diff with a hard-coded price
- **Hook:** "One line in a diff undoes a decision."
- **Slide 2:** 📸 diff: `price: 65`
- **Question:** "Check this change against our price rule."
- **Real answer from:** Site brief v2 rule (prices only from the price list); price list ($75)
- **Send to:** your developer

### 53. Grok's review of checkout
- **Hook:** "One AI reviewing another's code."
- **Slide 2:** Grok's review
- **Question:** "Which review comments match our decisions, and which were declined?"
- **Real answer from:** Grok review; Cursor's response; seat-check decision
- **Send to:** your developer

### 54. ChatGPT's homepage draft
- **Hook:** "The copy is great. One line contradicts a decision."
- **Slide 2:** 📎 homepage draft
- **Question:** "Check this homepage copy against our decisions and style notes."
- **Real answer from:** homepage check; gift-card decision; style notes
- **Send to:** your copywriter

### 55. The staging sweep
- **Hook:** "Check every page against the records, not your memory."
- **Slide 2:** staging pages
- **Question:** "What still doesn't match before launch?"
- **Real answer from:** whole-site check (privacy sentence, mug price, footer links)
- **Send to:** your developer

### 56. Production settings
- **Hook:** "Launch-day settings, checked."
- **Slide 2:** 📸 the host's settings panel (values hidden)
- **Question:** "Are all the settings production needs present?"
- **Real answer from:** settings list
- **Send to:** your developer

### 57. Session copy
- **Hook:** "Nine session pages. Two still say $65?"
- **Slide 2:** 📎 session copy
- **Question:** "Check session copy against the price list and the cancellation rule."
- **Real answer from:** copy check; price list; cancellation decision
- **Send to:** your copywriter

### 58. Theo's invoice
- **Hook:** "Hours on the invoice vs. hours in the log."
- **Slide 2:** 📎 invoice: 34 hours
- **Question:** "Check this invoice against Theo's logged hours."
- **Real answer from:** Theo hours (30 through November 25); invoices
- **Send to:** the owner

### 59. The announcement email
- **Hook:** "An email to 874 people. Check it."
- **Slide 2:** 📎 email draft
- **Question:** "Check the announcement against launch date, links and name."
- **Real answer from:** announcement; launch date; newsletter name item
- **Send to:** your copywriter

### 60. The sprint, closed out
- **Hook:** "Sprint done? Check every script against its record."
- **Slide 2:** sprint status
- **Question:** "Compare each script's acceptance checks with what's been reported."
- **Real answer from:** sprint master; roadmap; scripts; build reports
- **Send to:** your team
- **Watch:** series closer.

---

**Strongest:** #11 (the sprint mapped), #21 (framework rabbit hole), #31 (Maya decides Etsy), #41 (decisions that don't reach the work), #43 (the question that's already answered), #51 (build report vs. sprint).
**Overlaps to mark:** 1/14, 2/23/40, 11/12/13/60, 21/25/26, 41/52/57, 35/43.

---

## Draft records (NEW): not saved until the founder confirms

**1. Sprint — pre-launch fixes (master)** (note, open, December 3, 2026)
Final sprint plan, after about 25 rounds of planning with Claude. Goal: close every mismatch found by the November 30 sweep and the open launch issues, so the January 18 launch matches the records. Rules: prices come only from the class price list; no deploys December 5–14; every script reports gaps before coding; Cursor reports back in chat and Claude saves the results. In scope: Scripts 1–6. Out of scope: framework changes, the calendar library upgrade (stay on version 4), gift cards (March 2027), live chat, new features. Done when the whole-site check shows zero mismatches and every script's acceptance checks pass.

**2. Sprint roadmap — pre-launch fixes** (note, open, December 3, 2026)
Order and dependencies: Script 1 (one price source) first, because it prevents the repeat mismatches; Scripts 2–4 next and independent; Script 5 waits on Maya's Etsy decision; Script 6 waits on the accountant's answer on pickup tax. Build on staging only until December 15; production deploy after the freeze, then the deploy checklist.

**3. Script 1 — one price source** (note, open)
Prompt for Cursor: read the class price list and shop inventory records; make one data file the only source of prices for session pages, the calendar, the cart and the shop; add a check that fails the build if any page or template contains a price not in that file. Acceptance: no page shows $65; the blue-rim mug matches the spreadsheet once Theo confirms which price is right; the check fails when a test price is hard-coded.

**4. Script 2 — privacy and footer** (note, open)
Prompt for Cursor: add the privacy sentence ("We count visits without cookies and don't keep IP addresses," once Maya approves ChatGPT's draft); replace footer links to the old class-type pages with /classes. Acceptance: the whole-site check finds neither issue.

**5. Script 3 — sold-out label and image text** (note, open)
Prompt for Cursor: make the "Sold out" label readable on the calendar; add descriptive alt text to the three images flagged on November 25. Acceptance: the label passes a contrast check; no image is missing alt text.

**6. Script 4 — Pay button on small phones** (note, open)
Prompt for Cursor: on small-screen phones, keep the Pay button visible without scrolling past the cancellation text, while the cancellation line stays on the page. Acceptance: on the smallest test phone, the Pay button is visible on load and the cancellation line still shows.

**7. Script 5 — Etsy overlap (blocked on Maya)** (note, open)
Waits on Maya's choice between splitting the 24 pieces between the shops or removing an Etsy listing by hand when a piece sells on the site. Once she decides, this script is written to match and the roadmap is updated.

**8. Script 6 — pickup tax (blocked on the accountant)** (note, open)
Waits on the accountant's answer about the 8% tax on studio pickup orders (Grok's November 19 check covers "picked up or delivered," to be verified). Once answered, set tax collection in checkout to match and add a test order for each case.
