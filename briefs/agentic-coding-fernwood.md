# Agentic Coding: Fernwood Studio story briefs

- **Silo:** Agentic Coding / using more than one AI (**the exception to section 0**: this audience builds with coding agents)
- **Item:** Fernwood Studio — Website Relaunch (Showcase, `d3c6bd9b-b5af-4305-94df-81bc8a03e80c`)
- **Landing:** prosimulo.ai/website-relaunch
- **Rules:** follow `STORY_SPEC.md`: section 2a (six structures) and the real-dialog rule.
- **Status:** rebuilt December 3, 2026 on the six structures, 10 of each, for founder review. The December 1 version is in git history. All 96 records read December 3.
- **Records added:** the plan records listed at the end were saved to the Item on December 3, 2026.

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
- Costs outside the $4,500 budget: hosting ($96 a year), shipping supplies ($84, studio supplies budget), Stripe fees (about 3%), and the email service ($15 a month above 1,000 subscribers).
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
- **Real answer** (captured December 3, 2026): Site brief v2 (November 13) is current. Build from it and from "Decision — one page per class session." Ignore brief v1 (October 23) and the class-type pages; both are marked superseded. Brief v2 covers a page for each class session plus a calendar at /classes, a shop for 24 pieces with Stripe checkout, newsletter signup and visit counting without cookies. Prices come from the class price list and are never typed into pages.
- **Send to:** your developer

### 2. Gift cards at checkout?
- **Hook:** "The agent added a feature the owner said no to."
- **Save:** casual · 💬
- **Slide 1:** "No gift cards at launch; revisit in March." → **Decision — gift cards wait until after launch**
- **Slide 2:** same
- **Question:** "Do we take gift cards at checkout?"
- **Real answer from:** gift-card decision; Grok review (caught the field); Cursor's response (removed it)
- **Real answer** (captured December 3, 2026): No. Maya decided on November 9 that gift cards aren't part of the January launch: they add a second checkout flow and aren't in Theo's estimate. Revisit in March 2027. Gift cards crept in twice since, on the homepage draft (caught November 22) and as a checkout field (caught by Grok November 28), and both were removed. Claude's November 30 check found no gift card mentions left.
- **Send to:** your developer

### 3. Where must the refund policy appear?
- **Hook:** "One sentence that has to be on every page that sells something."
- **Save:** intentional · 💬
- **Slide 1:** "Full refund up to 48 hours; after that, credit." → **Decision — class cancellation policy**
- **Slide 2:** "On every session page and at checkout." → same
- **Question:** "Where must the cancellation policy appear?"
- **Real answer from:** cancellation decision; whole-site check; checkout sign-off
- **Real answer** (captured December 3, 2026): On every session page and on the checkout screen (decision, November 8). The approved wording: "Need to cancel? Cancel up to 48 hours before class for a full refund. After that, we'll give you studio credit for another class." Claude's November 30 check found it on all session pages and at checkout.
- **Send to:** your developer

### 4. Why was the library upgrade rolled back?
- **Hook:** "Someone's about to upgrade a dependency you already rolled back."
- **Save:** casual · 💬
- **Slide 1:** "Version 5 broke the past-session redirect." → **Note — calendar library stays on version 4**
- **Slide 2:** "Stay on 4 until after launch." → same
- **Question (in Cursor):** "Can I upgrade the calendar library?"
- **Real answer from:** library note
- **Real answer** (captured December 3, 2026): Not before launch. Cursor tried version 5 on November 29; it changed how dates are compared and broke the redirect from past session pages to /classes, so it was rolled back. Theo decided, with Maya's approval, to stay on version 4 until after the January 18 launch and revisit in February. The sprint also lists it as out of scope.
- **Send to:** your developer

### 5. Can we deploy on December 10?
- **Hook:** "Friday deploy, holiday sale running. What could go wrong?"
- **Save:** intentional · 💬
- **Slide 1:** "No site changes during the sale, December 5–14." → **Holiday sale on the current site**
- **Slide 2:** "Deploy checklist: no deploys December 5–14." → **Deploy checklist**
- **Question:** "Can we deploy on December 10?"
- **Real answer from:** holiday sale; deploy checklist
- **Real answer** (captured December 3, 2026): No. The holiday sale runs on the current site December 5–14, and no site changes go live during it; it's rule 1 of the deploy checklist. December 12 is also the downtown winter walk, the studio's busiest day. The earliest is Tuesday, December 15, on a weekday morning, once checks pass, a phone checkout works, the current site is backed up and Maya approves.
- **Send to:** your developer

### 6. Have we seen this seat bug before?
- **Hook:** "A bug you fixed in November is back in January."
- **Save:** casual · 📸 (the staging screenshot)
- **Slide 1:** "Calendar shows one fewer seat." → **Bug — calendar seat count off by one**
- **Slide 2:** "Held seats counted as sold; fixed November 27; check added." → same
- **Question (in Cursor):** "Seats look off by one. Have we seen this before?"
- **Real answer from:** seat bug
- **Real answer** (captured December 3, 2026): Yes. On November 26 the calendar showed Glaze night on January 14 with 8 seats left; the schedule says 9. A seat held during the 10-minute checkout hold was being counted as sold. Cursor fixed it November 27 to count only paid seats, with held seats shown in the admin view, and added check 8: seats on the calendar match the schedule when no hold is active. If it's back, check 8 should be failing.
- **Send to:** your developer

### 7. What broke last time we changed checkout?
- **Hook:** "Every checkout change has a history."
- **Save:** casual · 💬
- **Slide 1:** "A checkout change taxed the $12 shipping fee." → **Bug — tax applied to shipping**
- **Slide 2:** "Fixed the same day; check added." → same
- **Question:** "What broke the last times we changed checkout?"
- **Real answer from:** tax bug; seat bug
- **Real answer** (captured December 3, 2026): Two things. November 26: the seat count was off by one because held seats were counted as sold (fixed November 27; check 8 added). November 28: after the 8% sales tax was added, the cart also taxed the $12 shipping, so a $40 mug shipped showed $56.16 instead of $55.20 (fixed the same day; check 9: tax is 8% of items, never of shipping).
- **Send to:** your developer

### 8. Which settings does production need?
- **Hook:** "Launch day, and nobody knows which settings production needs."
- **Save:** intentional · 💬
- **Slide 1:** "Settings the live site needs." → **Production settings list (no secrets)**
- **Slide 2:** "Secret values stay in the host's panel." → same
- **Question:** "Which settings does production need, and where do the secrets live?"
- **Real answer from:** settings list
- **Real answer** (captured December 3, 2026): From Cursor's November 30 build report: the Stripe publishable and secret keys, the site address (fernwoodstudio.com), the email service list for newsletter signups, the 8% sales tax rate for Columbia County orders, the 10-minute seat hold and $12 flat shipping (US only). The secret values are kept in the host's settings panel only; they're never saved in the records or pasted into a chat.
- **Send to:** your developer

### 9. Why one-page checkout?
- **Hook:** "The agent built a three-step checkout. The owner said no. Why?"
- **Save:** intentional · 💬
- **Slide 1:** "One page, not three steps." → **Decision — one-page checkout**
- **Slide 2:** "62% of visits are on phones." → same
- **Question:** "Why did we reject the three-step checkout?"
- **Real answer from:** checkout decision; Theo's audit; Studio background
- **Real answer** (captured December 3, 2026): Maya rejected Cursor's three-step design (cart, details, payment) on November 26. Checkout is one page: items, contact details, pickup or shipping, the cancellation line for classes, and payment. Why: 62% of visits are on phones, and Theo's audit found class pages already take about 4.8 seconds to load on a phone, so every extra step adds more waiting.
- **Send to:** your developer

### 10. Why one page per session?
- **Hook:** "The data behind a design decision."
- **Save:** intentional · 📎 (booking questions export)
- **Slide 1:** "142 booking questions; 71% about a date." → **Booking questions — September and October**
- **Slide 2:** "One page per session, plus a calendar." → **Decision — one page per class session**
- **Question:** "Why one page per session instead of class-type pages?"
- **Real answer from:** booking questions; session decision
- **Real answer** (captured December 3, 2026): Because of what students actually ask. Of 142 booking questions in September and October, 101 (71%) asked about a specific date, 28 about a class type and 13 about prices. So on November 12 Maya replaced the three class-type pages with one page per session (date, time, seats left, price), generated from the schedule, plus a calendar at /classes.
- **Send to:** your developer

---

## B. Map it out (11–20)

*Plan in chat over many rounds; save only the final version; nothing starts until the whole sprint is outlined.*

### 11. The sprint, mapped before a single prompt
- **Hook:** "Twenty-five rounds of planning in chat. One clean sprint saved."
- **Slide 1:** the end of a long planning chat: "Final: six scripts, in this order, with these checks." → **Sprint — pre-launch fixes (master)**, then the AI lists all 8 records it would save: the master, **Sprint roadmap** and **Script 1–6**
- **Slides:** 4 (no separate list slide; Roger, December 3)
- **Slide 2:** "8 records ready. Nothing has been saved. Confirm to save, Edit to revise, or Cancel to discard."
- **Question (in Cursor, a new session):** "Read the sprint. What's script 1, and what must it not do?"
- **Real answer from:** sprint master; roadmap; Script 1
- **Real answer** (captured December 3, 2026): Script 1 is "one price source": make a single data file the only source of prices for session pages, the calendar, the cart and the shop, and add a check that fails the build if any page or template shows a price that isn't in that file. It goes first because it stops the repeated price mismatches. It must not change frameworks, upgrade the calendar library (stay on version 4) or add gift cards, live chat or new features, and nothing deploys December 5–14; build on staging until December 15 and report gaps before coding. Done when no page shows $65, the blue-rim mug matches the spreadsheet once Theo confirms the right price, and the check fails on a hard-coded test price.
- **Send to:** your developer
- **Watch:** the hero story for this silo.

### 12. Don't start until it's outlined
- **Hook:** "Starting the agent before the plan is done costs more than the plan."
- **Slide 1:** chat: "Is every script outlined?" → roadmap
- **Slide 2:** AI checks each script for goal, inputs and acceptance checks. → Script 1–6
- **Question:** "Is every script in the sprint ready to hand to Cursor, or is anything blocked?"
- **Real answer from:** roadmap (Scripts 5 and 6 wait on Maya's decisions)
- **Real answer** (captured December 3, 2026): Four of six are ready. Scripts 1–4 each have a goal and acceptance checks and don't depend on anything else; Script 1 goes first. Two are blocked: Script 5 (Etsy overlap) waits on Maya's choice between splitting the pieces and removing Etsy listings by hand, and Script 6 (pickup tax) waits on the accountant. Build on staging only until December 15.
- **Send to:** your developer

### 13. One script, one record
- **Hook:** "One prompt per job. Saved where every agent can read it."
- **Slide 1:** chat: "Final Script 1: prices from one data file, plus a check that fails the build." → **Script 1 — one price source**
- **Slide 2:** same
- **Question (in Cursor):** "What does Script 1 change, and how do I know it worked?"
- **Real answer from:** Script 1; Class price list; Site brief v2 rule
- **Real answer** (captured December 3, 2026): It makes one data file the only source of prices for session pages, the calendar, the cart and the shop, and adds a check that fails the build if any page or template contains a price not in that file. You'll know it worked when no page shows $65, the blue-rim mug matches the spreadsheet once Theo confirms which price is right, and the check fails when a test price is hard-coded. It follows the brief v2 rule: prices come from the price list, never typed into pages.
- **Send to:** your developer

### 14. The original brief
- **Hook:** "Brief v1 was wrong in a useful way."
- **Slide 1:** chat: "Brief v2, after the session decision." → **Site brief v2**
- **Slide 2:** AI shows what changed from v1. → v1 (superseded)
- **Question:** "What changed between brief v1 and v2, and why?"
- **Real answer from:** both briefs; session decision
- **Real answer** (captured December 3, 2026): Brief v1 (October 23) had a Classes menu with three class-type pages, a shop for 24 pieces and newsletter signup. Brief v2 (November 13) replaced the class-type pages with a page for each session plus a /classes calendar, added Stripe checkout and visit counting without cookies, and set the rules: prices from the price list, launch January 18, nothing live December 5–14. The reason: 71% of booking questions asked about a date, not a class type.
- **Send to:** your developer

### 15. Gaps before coding
- **Hook:** "Ask the agent to find the gaps before it writes a line."
- **Slide 1:** "Read the brief; report gaps before coding." → **Prompt saved for Cursor**
- **Slide 2:** Cursor's three gaps. → **Cursor pre-build review**
- **Question:** "What did Cursor flag before building, and what did the owner decide?"
- **Real answer from:** pre-build review; Owner decisions on Cursor's review
- **Real answer** (captured December 3, 2026): On November 15 Cursor reported three gaps before writing code: the shop inventory lived in a spreadsheet, Theo had no access to Stripe, and the brief didn't say what happens to a session page after its date. Maya decided on November 16: import the spreadsheet once, then the site database is the inventory; add Theo to Stripe by November 30 (done November 29); past session pages drop off the calendar and redirect to /classes.
- **Send to:** your developer

### 16. Who does what
- **Hook:** "Three AIs and a human. Write down who does what."
- **Slide 1:** "Claude plans, ChatGPT writes, Grok checks, Cursor builds." → **Kickoff — roles and working rules**
- **Slide 2:** "Every decision is saved here." → same
- **Question:** "Who does what on this project, and which record wins a conflict?"
- **Real answer from:** kickoff rules; Grok handoff note; copy handoff
- **Real answer** (captured December 3, 2026): Maya decides. Theo builds in Cursor. Claude plans, writes briefs and keeps this Item current. ChatGPT drafts copy (since November 20). Grok checks outside rules, prices and listings. If a chat and a record disagree, the record wins. Every decision is saved with the date, who decided and why, and old plans are marked SUPERSEDED, never deleted.
- **Send to:** your team

### 17. The deploy checklist
- **Hook:** "Launch day is a checklist, not a vibe."
- **Slide 1:** chat: "Final deploy steps." → **Deploy checklist**
- **Slide 2:** same
- **Question:** "What has to pass before anything goes live?"
- **Real answer from:** deploy checklist; whole-site check
- **Real answer** (captured December 3, 2026): The deploy checklist (November 30, approved by Maya): not during the December 5–14 sale; all automated checks pass; every price matches the November 1 price list; a test checkout works on a phone; back up the current site first; Maya approves at the Friday check-in or by message; and deploy on a weekday morning, not a Friday.
- **Send to:** your developer

### 18. The demo kit
- **Hook:** "Can a coding agent build from records alone?"
- **Slide 1:** "Two exercises, from an empty folder." → **Demo build kit**
- **Slide 2:** same
- **Question (in any coding agent):** "Read every record in Fernwood. List any records that conflict and which one wins."
- **Real answer from:** Demo build kit; conflicting records
- **Real answer** (captured December 3, 2026): Conflicts, and which record wins: brief v1 vs. v2, v2 wins (v1 is superseded); the class-type pages vs. one page per session, the November 12 decision wins; the old $65 wheel and $35 kids prices in the September code and early drafts vs. the November 1 price list, the price list wins; gift cards in the homepage draft and first checkout vs. the November 9 decision, the decision wins; Grok's 15-minute hold suggestion vs. the 10-minute decision, the decision stands until Maya changes it. One is unresolved: the blue-rim mug at $40 on staging vs. $42 in the spreadsheet.
- **Send to:** anyone who uses a coding agent

### 19. Launch week, mapped
- **Hook:** "January 11 to 18: what happens when."
- **Slide 1:** chat: "Email, launch, posts, Guild link." → announcement; Instagram plan
- **Slide 2:** AI lays out launch week. → schedule; deploy checklist
- **Question:** "What happens in launch week, day by day?"
- **Real answer from:** announcement email; Instagram plan; launch date; schedule
- **Real answer** (captured December 3, 2026): January 9–16: four January sessions run before the new site launches. January 11: the announcement email to the newsletter list is scheduled, but ChatGPT flagged that it links to pages that won't exist yet and suggested January 18 (waiting on Maya). The week before launch: the Instagram teaser. January 18: launch, and the launch-day Instagram post linking to the calendar. The first week: an Instagram post featuring a shop piece. Maya posts them herself.
- **Send to:** your team

### 20. Handoff between agents
- **Hook:** "Your coding agent's report becomes everyone's memory."
- **Slide 1:** "Cursor's build report, pasted into Claude." → **Cursor build report — calendar and session pages**
- **Slide 2:** "Saved; Cursor doesn't write to ProSimulo." → **Prompt saved for Cursor**
- **Question:** "What did Cursor build on staging, and what's left?"
- **Real answer from:** build report; whole-site check
- **Real answer** (captured December 3, 2026): From Cursor's November 24 report: the /classes calendar and 8 session pages generated from the January schedule; all prices read from one data file; the sold-out Kids clay session on January 16 shows "Sold out" with no Book button; the seat check and 10-minute hold work in test mode; 7 checks passing. Since then the Stripe test checkout passed (November 30) and checkout was signed off. Still left from the November 30 check: the privacy sentence, the $40 vs. $42 mug and the footer links to the old class pages.
- **Send to:** your developer

---

## C. Stay on course (21–30)

*A long chat drifts; the saved sprint pulls it back.*

### 21. Switching frameworks mid-sprint
- **Hook:** "Two hours into planning, the chat is debating a framework rewrite."
- **Slide 1:** → **Sprint — pre-launch fixes (master)**
- **Slide 2:** a long chat comparing frameworks
- **Question:** "Is a framework change part of this sprint?"
- **Real answer from:** sprint master (out of scope); Decision — rebuild on the existing site
- **Real answer** (captured December 3, 2026): No. The sprint master lists framework changes as out of scope, and Maya decided on October 14 to rebuild on the existing site because the class booking code already works. The sprint's job is to close the November 30 mismatches and the open launch issues before January 18.
- **Slide 4 question:** "So what's next on the sprint?"
- **Slide 4 answer** (captured December 3, 2026): Script 1, one price source: make one data file the only source of prices for session pages, the calendar, the cart and the shop, and add a check that fails the build on any price that isn't in that file. Build it on staging; nothing deploys December 5–14.
- **Send to:** your developer
- **Watch:** strongest Stay on course story.

### 22. Animations
- **Hook:** "An hour on calendar animations, with the Pay button still hidden on small phones."
- **Slide 1:** → sprint master
- **Slide 2:** a chat about animations
- **Question:** "What's in the sprint for phones?"
- **Real answer from:** Script 4 (Pay button); checkout issue
- **Real answer** (captured December 3, 2026): Script 4: on small-screen phones, keep the Pay button visible without scrolling past the cancellation text, while the cancellation line stays on the page. Maya found the problem testing staging on her phone on November 25, and 62% of visits are on phones. It doesn't depend on the other scripts, so it can be built any time on staging.
- **Slide 4 question:** "So what should I build next?"
- **Slide 4 answer** (captured December 3, 2026): Script 1 goes first, because it stops the repeat price mismatches. Script 4, the Pay button, can follow any time; it doesn't depend on the others. It's done when the Pay button shows on load on the smallest test phone and the cancellation line still shows.
- **Send to:** your developer

### 23. Gift cards, again
- **Hook:** "The chat is designing gift cards. The owner said March."
- **Slide 1:** → gift-card decision
- **Slide 2:** a chat about gift card flows
- **Question:** "Are gift cards in scope?"
- **Real answer from:** gift-card decision (revisit March 2027); sprint master
- **Real answer** (captured December 3, 2026): No. Gift cards wait until March 2027 (decision, November 9), and the sprint lists them as out of scope.
- **Slide 4 question:** "What should we be working on instead?"
- **Slide 4 answer** (captured December 3, 2026): The sprint: close the November 30 mismatches and the open launch issues before January 18. Next is Script 1, one price source. Gift cards come back for review in March 2027.
- **Send to:** your developer

### 24. A chat widget
- **Hook:** "Live chat would be nice. It was ruled out."
- **Slide 1:** → no-live-chat decision
- **Slide 2:** a chat about chat widgets
- **Question:** "Did we decide on live chat?"
- **Real answer from:** Decision — no live chat at launch
- **Real answer** (captured December 3, 2026): Yes: no live chat at launch (decision, November 18). Nobody can staff it during classes. The site gets a contact form instead, and Maya answers within one business day.
- **Slide 4 question:** "What's next on the plan?"
- **Slide 4 answer** (captured December 3, 2026): Scripts 1–4 are ready to build on staging, Script 1 first. Instead of chat, the site gets a contact form, and Maya answers within one business day.
- **Send to:** your developer

### 25. Shopify, one more time
- **Hook:** "Every few weeks, someone suggests Shopify."
- **Slide 1:** → rebuild decision
- **Slide 2:** a chat about platforms
- **Question:** "Why aren't we on Shopify?"
- **Real answer from:** Decision — rebuild on the existing site
- **Real answer** (captured December 3, 2026): Maya decided on October 14 to rebuild on the existing site. The class booking code already works, and Shopify would cost about $39 a month plus about $25 a month for a booking app. Shopify and Squarespace were both ruled out.
- **Slide 4 question:** "OK. What's next?"
- **Slide 4 answer** (captured December 3, 2026): Script 1, one price source, then Scripts 2–4 in any order: the privacy sentence and footer links, the sold-out label and image text, and the Pay button on small phones. Staging only until December 15.
- **Send to:** your developer

### 26. The library upgrade
- **Hook:** "The changelog looks great. You rolled back once already."
- **Slide 1:** → library note
- **Slide 2:** a chat about version 5 features
- **Question:** "Is upgrading the calendar library in this sprint?"
- **Real answer from:** library note; sprint master
- **Real answer** (captured December 3, 2026): No, it's out of scope. Version 5 broke the past-session redirect on November 29, so the decision is to stay on version 4 until after the January 18 launch and revisit in February.
- **Slide 4 question:** "What's next, then?"
- **Slide 4 answer** (captured December 3, 2026): Script 1, one price source, on staging. The calendar library stays on version 4 until after the January 18 launch; version 5 gets another look in February.
- **Send to:** your developer

### 27. Perfect performance scores
- **Hook:** "Chasing a perfect score instead of the launch list."
- **Slide 1:** → roadmap
- **Slide 2:** a chat about performance tuning
- **Question:** "What's next on the roadmap?"
- **Real answer from:** roadmap
- **Real answer** (captured December 3, 2026): Script 1, one price source, comes first because it prevents the repeat price mismatches. Then Scripts 2–4 in any order: the privacy sentence and footer links, the sold-out label and alt text, and the Pay button on small phones. Scripts 5 and 6 wait on Maya's Etsy decision and the accountant's tax answer. Staging only until December 15.
- **Slide 3 question:** "Is chasing perfect performance scores part of this sprint?"
- **Slide 3 answer** (captured December 3, 2026): No. The sprint covers Scripts 1–6 and lists new features as out of scope; none of the scripts is about performance scores. The phone work in the sprint is Script 4, the Pay button below the fold on small phones.
- **Send to:** your developer

### 28. A wishlist feature
- **Hook:** "A new feature idea mid-sprint."
- **Slide 1:** → sprint master
- **Slide 2:** a chat about wishlists
- **Question:** "What's in scope for launch, and where do new ideas go?"
- **Real answer from:** sprint master; Site brief v2 scope
- **Real answer** (captured December 3, 2026): For launch (brief v2): a page per class session plus the /classes calendar, a shop for 24 pieces with Stripe checkout, newsletter signup and visit counting without cookies. The sprint adds only Scripts 1–6 and lists new features as out of scope. Ideas outside that wait for Maya; gift cards, for example, were parked until March 2027.
- **Slide 4 question:** "Got it. What's next on the roadmap?"
- **Slide 4 answer** (captured December 3, 2026): Script 1, one price source, comes first because it prevents the repeat price mismatches. Scripts 2–4 follow in any order. Scripts 5 and 6 wait on Maya's Etsy decision and the accountant's tax answer.
- **Send to:** your team

### 29. Re-arguing the seat hold
- **Hook:** "Ten minutes or fifteen? It's decided."
- **Slide 1:** → seat-check decision
- **Slide 2:** a chat about hold times
- **Question:** "What's the seat hold, and why wasn't Grok's suggestion taken?"
- **Real answer from:** seat-check decision; Cursor's response
- **Real answer** (captured December 3, 2026): 10 minutes (decision, November 14): the seat is held while the student checks out and released if time runs out. Grok suggested 15 minutes for slower phone users on November 28. Cursor kept 10 because the saved decision says 10 and the record wins until Maya decides otherwise. The question is still open for Maya.
- **Slide 4 question:** "What's next on the plan?"
- **Slide 4 answer** (captured December 3, 2026): Script 1, one price source, on staging. The seat hold stays at 10 minutes; Cursor flagged Grok's 15-minute suggestion for Maya at the Friday check-in.
- **Send to:** your developer

### 30. Mid-sprint check
- **Hook:** "Halfway through the sprint: on plan?"
- **Slide 1:** → roadmap
- **Slide 2:** a sprawling chat
- **Question:** "Which scripts are done, which are blocked, and what's next?"
- **Real answer from:** roadmap; scripts
- **Real answer** (captured December 3, 2026): No script has a build report on record yet, so none is done. Ready to build: Scripts 1–4, with Script 1 first. Blocked: Script 5 (waiting on Maya's Etsy decision) and Script 6 (waiting on the accountant's pickup-tax answer).
- **Slide 3 question:** "We've spent an hour redesigning the newsletter signup. Is that in the sprint?"
- **Slide 3 answer** (captured December 3, 2026): No. Newsletter signup is already in brief v2's launch scope, and the sprint covers only Scripts 1–6; new features are out of scope.
- **Send to:** your team

---

## D. Change it once (31–40)

*One decision changes; amend that record and update everything it touches.*

### 31. Maya decides the Etsy question
- **Hook:** "One owner decision rewrites a script and the roadmap."
- **Slide 1:** "Maya: split the pieces; 12 stay on Etsy, 12 on the site."
- **Question:** "If Maya splits the pieces, which records and scripts change?"
- **Real answer from:** Open — pieces on both Etsy and the new shop; Script 5; roadmap; Inventory spreadsheet
- **Real answer** (captured December 3, 2026): Records that change: the open item on pieces listed on both Etsy and the new shop (resolved by her decision); Script 5, rewritten to build the split; the sprint roadmap, where Script 5 is no longer blocked; brief v2's shop of 24 pieces, which becomes 12; and ChatGPT's product descriptions, which shrink to the 12 on the site. The decision to keep Etsy open until April 18 stays as it is.
- **Slide 3:** the real review drafting the amended Script 5 and roadmap; stop at Confirm/Edit/Cancel
- **Send to:** your developer
- **Watch:** the hero ripple story.

### 32. A class price changes
- **Hook:** "One new price. How many places does it live?"
- **Slide 1:** "Wheel class goes to $80."
- **Question:** "If the wheel price changes, where does it need to change?"
- **Real answer from:** Class price list; Script 1 (one source); copy and checkout checks
- **Real answer** (captured December 3, 2026): Only one record should need to change: "Class price list — updated November 1." Script 1 makes one data file the only price source for session pages, the calendar, the cart and the shop, and its check fails if any other price appears. Copy never types a price (style notes), and the session page template reads from the price list. Then the deploy checklist confirms every price on the site matches the list.
- **Send to:** your developer

### 33. Launch moves a week
- **Hook:** "The launch moves. So does every date that pointed at it."
- **Slide 1:** "Launch moves to January 25."
- **Question:** "If launch moves to January 25, what else moves?"
- **Real answer from:** announcement email; Instagram plan; Guild listing; Etsy review date; deploy checklist
- **Real answer** (captured December 3, 2026): Everything tied to January 18: brief v2 and the project overview (launch date); the announcement email, scheduled January 11 and possibly moving to launch day; the Instagram teaser and launch-day post; the Etsy review, set three months after launch (April 18); and the Makers Guild listing link if it points to the old home page until launch.
- **Send to:** your team

### 34. The email goes out on launch day
- **Hook:** "One date change makes a broken link go away."
- **Slide 1:** "Send the announcement January 18."
- **Question:** "What changes if the email moves to launch day?"
- **Real answer from:** Open — announcement email date; announcement record; risk list (#3)
- **Real answer** (captured December 3, 2026): It closes the open item on the announcement email date and removes risk 3 on the November 25 risk list, the email pointing to pages that don't exist yet. The announcement record moves from January 11 to January 18, sent after Theo confirms the site is live. The Instagram teaser still runs the week before.
- **Send to:** your team

### 35. The accountant answers on pickup tax
- **Hook:** "An answer arrives. One script unblocks."
- **Slide 1:** "Accountant: pickup orders get the 8%."
- **Question:** "If pickup orders are taxed, which records and scripts change?"
- **Real answer from:** Theo question — tax on pickup; Grok tax check; Script 6; production settings
- **Real answer** (captured December 3, 2026): Records that change: Theo's pickup-tax question (answered); Grok's sales tax check (now verified by the accountant); Script 6, unblocked to set tax on pickup orders and add a test order for each case; and the sprint roadmap. Note that Claude's November 27 checkout handoff already says 8% for orders shipped to or picked up in Columbia County.
- **Send to:** your developer

### 36. A session sells out
- **Hook:** "Sold out should mean can't book."
- **Slide 1:** "January 9 wheel class just sold out."
- **Question:** "What happens on the site when a session sells out?"
- **Real answer from:** schedule; build report ("Sold out"); readability check (label too faint)
- **Real answer** (captured December 3, 2026): The session's page and the calendar show "Sold out" and the Book button disappears, as with the January 16 Kids clay session in Cursor's November 24 report. The seat check at payment stops a last-second double booking. One fix is still open: the "Sold out" label is light gray on gray and should be charcoal on light gray (Script 3).
- **Send to:** your developer

### 37. Photos arrive late
- **Hook:** "Photos due December 6, inside the freeze."
- **Slide 1:** "Photographer delivers December 12."
- **Question:** "If photos arrive December 12, what's affected?"
- **Real answer from:** photos item; holiday freeze; shop check (2 without photos); photographer balance
- **Real answer** (captured December 3, 2026): Photos are due December 6, already inside the December 5–14 freeze, so shop pages can't go live before December 15 either way. If they arrive December 12, 2 pieces on staging still have no photo, the photographer's $400 balance comes due on delivery, and December 12 is the winter walk, the studio's busiest day, with no site work that weekend.
- **Send to:** your team

### 38. Newsletter name decided
- **Hook:** "A name fills in three blanks."
- **Slide 1:** "It's Kiln Notes."
- **Question:** "Where does the newsletter name need to go?"
- **Real answer from:** name item; welcome email draft (name blank); announcement
- **Real answer** (captured December 3, 2026): Three places: the open item on the newsletter name (decide by December 10); ChatGPT's welcome email, where the name is left as [NAME]; and the announcement email. The shortlist was Kiln Notes or Fernwood Letters.
- **Send to:** your copywriter

### 39. Raising the seat hold to 15 minutes
- **Hook:** "Change a number the code and the records both hold."
- **Slide 1:** "Maya agrees to 15 minutes."
- **Question:** "If the seat hold changes, what needs updating?"
- **Real answer from:** seat-check decision; Cursor's response; sign-off note
- **Real answer** (captured December 3, 2026): The November 14 seat-check decision; the production settings list (seat hold: 10 minutes); the November 30 sign-off, which left the question for Maya; and Cursor's November 29 response, which kept 10 until she decided. The hold and check 8 would need re-testing on staging.
- **Send to:** your developer

### 40. Gift cards return in March
- **Hook:** "A deferred feature comes back with history."
- **Slide 1:** "It's March. Reconsidering gift cards."
- **Question:** "What do we know about gift cards before planning them?"
- **Real answer from:** gift-card decision; homepage check; Grok review
- **Real answer** (captured December 3, 2026): They were deferred on November 9 because they add a second checkout flow and weren't in Theo's estimate. Since then they crept back twice: "Gift cards available" on the homepage draft (caught November 22) and a gift card field in the first checkout (caught by Grok November 28, removed November 29). Planning them means a second checkout flow and developer hours outside the original estimate.
- **Send to:** your team

---

## E. Connect the dots (41–50)

*Ask the AI to look across records that seem unrelated.*

### 41. Decisions that don't reach the work
- **Hook:** "Your agents keep shipping things you already decided against."
- **Question:** "Look across every check and review. Is anything going wrong more than once?"
- **Real answer from:** session copy check; homepage check; Grok review ("third time"); shop check ($40 vs. $42); whole-site check
- **Real answer** (captured December 3, 2026): Yes. Decisions keep getting undone by text someone typed by hand. The old $65 wheel price was flagged three times (the November 18 copy check, the November 22 check and Grok's November 28 review, which called it the third time). Gift cards, deferred November 9, showed up on the homepage draft and as a checkout field. And a mug shows $40 on staging but $42 in the spreadsheet. Each time, the fix was to read from the record instead of typing: the session page template and the price data file.
- **Slide 4 question:** "Which of these do we fix first?"
- **Slide 4 answer** (captured December 3, 2026): The price problem, with Script 1: one data file becomes the only source of prices, and the build fails on any other price, so $65 can't come back. The mug needs Theo to confirm $40 or $42 first.
- **Insight to expect:** old prices and ruled-out features keep coming back in hand-typed text.
- **Send to:** your developer
- **Watch:** the strongest story in the silo; it leads to Script 1.

### 42. What isn't in the budget
- **Hook:** "Your project budget isn't everything the project costs."
- **Question:** "What are we paying for this project outside the $4,500 budget?"
- **Real answer from:** Site hosting and domain ($96 a year); shipping supplies ($84, studio budget); Stripe fees (about 3%); email service ($15 a month above 1,000); Budget status
- **Real answer** (captured December 3, 2026): Outside the $4,500: hosting and domain, $96 a year (renews February 2027); shipping boxes and supplies, $84 (from the studio's supplies budget); Stripe fees, about 3% of sales ($38.40 on $1,280 in October); and the email service, $15 a month once the list passes 1,000. Inside the budget, the projection is $4,200 (Theo's 48 hours, $3,600, plus $600 for photos), leaving $300.
- **Slide 4 question:** "What's coming due?"
- **Slide 4 answer** (captured December 3, 2026): Hosting and the domain renew in February 2027, $96. The email service's $15 a month starts only if the list passes 1,000. Inside the budget, the $300 margin is 4 developer hours at $75.
- **Send to:** the owner
- **Watch:** check the arithmetic; no financial advice.

### 43. The question that's already answered
- **Hook:** "Your developer is blocked on a question your records may answer."
- **Question:** "Theo's waiting on the pickup-tax question. Does anything in the records already address it?"
- **Real answer from:** Grok check — sales tax ("picked up or delivered"; verify with the accountant); Theo question
- **Real answer** (captured December 3, 2026): Possibly. Grok's November 19 check (to verify with the studio's accountant) says orders picked up or delivered in Columbia County carry the 8% rate, and Claude's November 27 checkout handoff repeats it: "shipped to or picked up in Columbia County." Theo read Grok's check as covering deliveries only. The accountant still has to confirm before Script 6 goes ahead.
- **Slide 4 question:** "Who do we ask, and what exactly?"
- **Slide 4 answer** (captured December 3, 2026): Maya's accountant: do studio pickup orders carry Columbia County's 8% rate, as Grok's November 19 check says ("picked up or delivered")? Once answered, Script 6 sets tax in checkout to match and adds a test order for each case.
- **Send to:** your developer
- **Watch:** facts only; the accountant confirms.

### 44. Phones, everywhere
- **Hook:** "One theme in four records."
- **Question:** "What do our records say about phone users, across everything?"
- **Real answer from:** background (62%); Theo's audit (4.8 s); checkout decision; Pay button issue; Grok's seat-hold note
- **Real answer** (captured December 3, 2026): 62% of visits are on phones (studio background). Class pages take about 4.8 seconds to load on a phone because of uncompressed photos (Theo's audit). That's why checkout is one page, not three (November 26). The first Stripe test checkout passed on a phone (November 30). Still open: the Pay button sits below the fold on small phones (Script 4), and Grok's suggestion of a longer seat hold for slower phone users is waiting on Maya.
- **Slide 4 question:** "Which of these has a deadline?"
- **Slide 4 answer** (captured December 3, 2026): The Pay button (Script 4) has to be fixed before the January 18 launch, and it can be built now on staging. The 10- or 15-minute seat hold waits on Maya; Cursor flagged it for the Friday check-in.
- **Send to:** your developer

### 45. What's overdue
- **Hook:** "Some deadlines pass quietly."
- **Question:** "It's December 3. Which decisions were due and aren't on record?"
- **Real answer from:** Makers Guild options (due November 30); Guild rules (December 1)
- **Real answer** (captured December 3, 2026): One is overdue: the Makers Guild listing, Option A or B, was due November 30, and the Guild needed the January class listing by December 1. No choice is on record. Coming up: photos due December 6 and the newsletter name by December 10. Also waiting on Maya: the announcement email date, the Etsy overlap, the 10- or 15-minute seat hold and the privacy sentence; the pickup tax waits on her accountant.
- **Slide 4 question:** "What do I ask Maya first?"
- **Slide 4 answer** (captured December 3, 2026): The Makers Guild listing, since it's past due. Option A: link to the current site's home page now and update it after launch. Option B: a simple January class list page on the current site before December 5, when the freeze starts.
- **Send to:** the owner

### 46. Double-selling
- **Hook:** "One-of-a-kind pieces, two shops, no sync."
- **Question:** "Where could the shop and Etsy collide?"
- **Real answer from:** pieces on both; keep Etsy open until April 18; inventory
- **Real answer** (captured December 3, 2026): All 24 pieces imported into the new shop are also listed on Etsy, which stays open until April 18, and nothing syncs stock between them, so a one-of-a-kind piece could sell twice. The options on record: split the pieces between the shops, or remove an Etsy listing by hand when a piece sells on the site. And Etsy's rules don't let a listing send shoppers to the new shop; only the shop profile can mention the website.
- **Slide 4 question:** "What has to happen before the shop goes live?"
- **Slide 4 answer** (captured December 3, 2026): Maya chooses one of the two options; the open item says it needs a decision before the shop goes live. Then Script 5 is written to match and the roadmap updated. The shop can't go live before December 15 anyway.
- **Send to:** the owner

### 47. Subscribers vs. the free plan
- **Hook:** "Your growth goal is above your free tier."
- **Question:** "Compare the newsletter goal with the email plan."
- **Real answer from:** goals (1,200 by June); email decision (free to 1,000; $15 a month above); subscriber count (874)
- **Real answer** (captured December 3, 2026): The goal is 1,200 subscribers by June 30, 2027, and the list was 874 on November 24. The free plan covers up to 1,000; above that it's $15 a month, which isn't in the project budget. At the recent pace, 14 sign-ups between October 10 and November 24 (about 9 a month), the list would be near 940 by June 30, short of the goal.
- **Slide 4 question:** "When does the $15 a month start?"
- **Slide 4 answer** (captured December 3, 2026): When the list passes 1,000. At about 9 sign-ups a month, that's around January 2028, well after the June 30 goal date. Claude checks progress against the goals after launch.
- **Send to:** the owner

### 48. Which AI touched what
- **Hook:** "Four assistants, one project. Who did what?"
- **Question:** "Which assistant did what, and where did their work conflict?"
- **Real answer from:** activity log; copy checks; Grok review; Cursor's response
- **Real answer** (captured December 3, 2026): Claude: the overview, kickoff summary, both briefs, copy checks, check-in summaries, the risk list and Guild options. ChatGPT: session descriptions and template, homepage draft, welcome email, Instagram plan, and it flagged the email date. Cursor (Theo): the pre-build review and the staging build. Grok: Guild rules, local prices, sales tax and the checkout review. Maya: every decision. Where they conflicted, the record won: Claude caught ChatGPT's old prices and gift card line, Grok caught Cursor's gift card field and $65 price, and Cursor kept the 10-minute hold over Grok's suggestion.
- **Slide 4 question:** "Where should the next conflict get caught?"
- **Slide 4 answer** (captured December 3, 2026): Before it reaches the site. Script 1's check fails the build on any price not in the price data file, and the deploy checklist requires every price to match the November 1 price list. Gift cards and the seat hold stay as Maya's saved decisions say.
- **Send to:** your team

### 49. The freeze and the photos
- **Hook:** "Two dates that can't both be true."
- **Question:** "Do any of our dates conflict?"
- **Real answer from:** photos due December 6; freeze December 5–14; risk list
- **Real answer** (captured December 3, 2026): Yes. Photos are due December 6, inside the December 5–14 freeze, so the shop can't go live until December 15. The January 11 announcement email links to pages that won't exist until January 18. The Makers Guild needed the January listing by December 1, long before launch, which is why there are Options A and B. And four January sessions (January 9–16) come before the new site launches.
- **Slide 4 question:** "Which one needs a decision soonest?"
- **Slide 4 answer** (captured December 3, 2026): The announcement email. It's set for January 11, and ChatGPT suggested January 18, after Theo confirms the site is live. It's waiting on Maya.
- **Send to:** your team

### 50. Launch readiness, honestly
- **Hook:** "Six weeks to launch. How ready are we, really?"
- **Question:** "Give an honest read on launch readiness across all the records."
- **Real answer from:** whole-site check; open items; risk list; sign-off; budget
- **Real answer** (captured December 3, 2026): Solid: the calendar and 8 session pages show current prices and seats; sold-out sessions can't be booked; the cancellation line is on session pages and checkout; the Stripe test checkout passed on a phone; checkout is signed off. Still mismatched (November 30): the privacy sentence, the $40 vs. $42 mug and footer links to the old class pages. Open decisions: the Etsy overlap, pickup tax, the seat hold, the email date, the newsletter name and the overdue Guild listing. Risks: photos land inside the freeze, and the budget has $300 of margin.
- **Slide 4 question:** "What has to happen before January 18?"
- **Slide 4 answer** (captured December 3, 2026): Scripts 1–4: one price source (with the mug price), the privacy sentence and footer links, the sold-out label and image text, and the Pay button. Maya's decisions on Etsy, the seat hold, the email date and the newsletter name, and the accountant's pickup-tax answer. Then the deploy checklist, after December 14.
- **Send to:** your team

---

## F. Check the work (51–60)

### 51. Cursor's build report vs. the sprint
- **Hook:** "The agent says done. Done against what?"
- **Slide 2:** 📎 Cursor's report for Script 1
- **Question:** "Check this build report against Script 1's acceptance checks."
- **Real answer from:** Script 1; price list
- **Real answer** (captured December 3, 2026): Script 1's acceptance checks: no page shows $65; the blue-rim mug matches the spreadsheet once Theo confirms which price is right; the check fails when a test price is hard-coded. The report should say the price data file is now the only source for session pages, the calendar, the cart and the shop, and show the check failing on a hard-coded test price. If it doesn't mention the mug, that check is still open.
- **Slide 4 question:** "What do I tell Cursor?"
- **Slide 4 answer** (captured December 3, 2026): Report each acceptance check separately: no page shows $65; the blue-rim mug price, once Theo confirms $40 or $42; and the check failing on a hard-coded test price. Report back in chat so Claude can save the results.
- **Send to:** your developer
- **Watch:** strongest Check the work story.

### 52. A diff with a hard-coded price
- **Hook:** "One line in a diff undoes a decision."
- **Slide 2:** 📸 diff: `price: 65`
- **Question:** "Check this change against our price rule."
- **Real answer from:** Site brief v2 rule (prices only from the price list); price list ($75)
- **Real answer** (captured December 3, 2026): That line breaks two rules. Brief v2 says prices come from the price list and are never typed into pages, and $65 is the old price: Intro to the wheel has been $75 since November 1. Script 1's check should fail the build on it.
- **Slide 4 question:** "What do I tell Cursor?"
- **Slide 4 answer** (captured December 3, 2026): Remove the hard-coded 65 and read the wheel price from the price data file ($75). Prices come only from the class price list, and Script 1's check should fail the build on any price that isn't in that file.
- **Send to:** your developer

### 53. Grok's review of checkout
- **Hook:** "One AI reviewing another's code."
- **Slide 2:** Grok's review
- **Question:** "Which review comments match our decisions, and which were declined?"
- **Real answer from:** Grok review; Cursor's response; seat-check decision
- **Real answer** (captured December 3, 2026): Grok's review (November 28) confirmed the one-page layout, the seat check with a 10-minute hold, $12 flat shipping and free pickup. Its issues: the cancellation line was missing at checkout, a gift card field was still there, and the cart showed the wheel class at $65. Cursor accepted all three on November 29. Grok's fourth comment, a 15-minute seat hold, was declined because the saved decision says 10; it's waiting on Maya.
- **Slide 4 question:** "What's still open after the review?"
- **Slide 4 answer** (captured December 3, 2026): Only the seat hold: 10 minutes stands until Maya decides on Grok's 15. Cursor flagged it for Friday's check-in. The other three issues were fixed on November 29.
- **Send to:** your developer

### 54. ChatGPT's homepage draft
- **Hook:** "The copy is great. One line contradicts a decision."
- **Slide 2:** 📎 homepage draft
- **Question:** "Check this homepage copy against our decisions and style notes."
- **Real answer from:** homepage check; gift-card decision; style notes
- **Real answer** (captured December 3, 2026): One line conflicts: "Gift cards available" in the shop section, but gift cards were deferred to March 2027 on November 9. Everything else matches the records, including the calendar wording and the monthly newsletter. The style notes also apply: warm and plain, short sentences, "class" not "workshop", no "artisanal" or "handcrafted with love", and never type a price.
- **Slide 4 question:** "What do I tell ChatGPT?"
- **Slide 4 answer** (captured December 3, 2026): Remove "Gift cards available" from the shop section before Maya reviews it; gift cards come back for review in March 2027. And keep prices out of the copy; they come from the price list.
- **Send to:** your copywriter

### 55. The staging sweep
- **Hook:** "Check every page against the records, not your memory."
- **Slide 2:** staging pages
- **Question:** "What still doesn't match before launch?"
- **Real answer from:** whole-site check (privacy sentence, mug price, footer links)
- **Real answer** (captured December 3, 2026): From Claude's November 30 check, three things still don't match: the privacy page is missing the sentence about counting visits without cookies; one shop mug shows $40 on staging but $42 in the spreadsheet; and the homepage footer still links to the old class-type pages. Everything else matches: the 8 session pages and calendar, sold-out booking, the cancellation line and no gift card mentions.
- **Slide 4 question:** "Which scripts close these?"
- **Slide 4 answer** (captured December 3, 2026): Script 2 adds the privacy sentence, once Maya approves ChatGPT's draft, and points the footer links to /classes. Script 1 takes the mug price from one data file, once Theo confirms whether it's $40 or $42.
- **Send to:** your developer

### 56. Production settings
- **Hook:** "Launch-day settings, checked."
- **Slide 2:** 📸 the host's settings panel (values hidden)
- **Question:** "Are all the settings production needs present?"
- **Real answer from:** settings list
- **Real answer** (captured December 3, 2026): Production needs: the Stripe publishable and secret keys, the site address (fernwoodstudio.com), the email service list for signups, the 8% Columbia County tax rate, the 10-minute seat hold and $12 flat US shipping. Check that each is set in the host's panel; the secret values themselves are never saved in the records.
- **Slide 4 question:** "What else has to pass before it goes live?"
- **Slide 4 answer** (captured December 3, 2026): The deploy checklist: not December 5–14; all automated checks pass; every price matches the November 1 price list; a test checkout on a phone works; back up the current site; Maya approves; deploy on a weekday morning, not a Friday.
- **Send to:** your developer

### 57. Session copy
- **Hook:** "Nine session pages. Two still say $65?"
- **Slide 2:** 📎 session copy
- **Question:** "Check session copy against the price list and the cancellation rule."
- **Real answer from:** copy check; price list; cancellation decision
- **Real answer** (captured December 3, 2026): Prices from the November 1 list: Intro to the wheel $75, Handbuilding $60, Kids clay $40, Glaze night $45. Every session page has to end with the cancellation line: full refund up to 48 hours before, studio credit after. On November 18, four of nine drafts had old prices ($65 wheel, $35 kids); by November 30 all 8 session pages showed current prices and the cancellation line.
- **Slide 4 question:** "What do I tell ChatGPT for the next drafts?"
- **Slide 4 answer** (captured December 3, 2026): Never type a price; session pages read it from the price list. End every session page with the cancellation line. Warm and plain, short sentences, and say "class", not "workshop".
- **Send to:** your copywriter

### 58. Theo's invoice
- **Hook:** "Hours on the invoice vs. hours in the log."
- **Slide 2:** 📎 invoice: 34 hours
- **Question:** "Check this invoice against Theo's logged hours."
- **Real answer from:** Theo hours (30 through November 25); invoices
- **Real answer** (captured December 3, 2026): Theo's log shows 30 hours through November 25. Of those, 26 hours were invoiced and paid ($1,950), so 4 hours ($300) were logged but not yet invoiced. An invoice bringing the total to 34 hours would cover 4 hours after November 25 that aren't on record yet. His projected total is 48 hours ($3,600).
- **Slide 4 question:** "What do I ask Theo?"
- **Slide 4 answer** (captured December 3, 2026): What the 4 hours after November 25 were for, so they can be logged. 30 hours are on record through November 25, and 26 were paid. His estimate keeps the projected total at 48 hours ($3,600).
- **Send to:** the owner

### 59. The announcement email
- **Hook:** "An email to 874 people. Check it."
- **Slide 2:** 📎 email draft
- **Question:** "Check the announcement against launch date, links and name."
- **Real answer from:** announcement; launch date; newsletter name item
- **Real answer** (captured December 3, 2026): The launch is January 18, but the email is scheduled for January 11 and links to the shop and calendar a week before they exist; ChatGPT suggested moving it to January 18, and it's waiting on Maya. The newsletter name isn't chosen yet (Kiln Notes or Fernwood Letters, by December 10). The list was 874 subscribers on November 24.
- **Slide 4 question:** "What do I need from Maya?"
- **Slide 4 answer** (captured December 3, 2026): Two decisions: send the email January 18, after Theo confirms the site is live, or keep January 11; and the newsletter name, Kiln Notes or Fernwood Letters, by December 10 so ChatGPT can finish the welcome email.
- **Send to:** your copywriter

### 60. The sprint, closed out
- **Hook:** "Sprint done? Check every script against its record."
- **Slide 2:** sprint status
- **Question:** "Compare each script's acceptance checks with what's been reported."
- **Real answer from:** sprint master; roadmap; scripts; build reports
- **Real answer** (captured December 3, 2026): No script has a build report on record yet, so none of the acceptance checks can be marked as passed. The sprint is done when the whole-site check shows zero mismatches and every script's acceptance checks pass. Next up is Script 1.
- **Slide 4 question:** "What's left before the sprint can close?"
- **Slide 4 answer** (captured December 3, 2026): All six scripts: 1–4 are ready to build on staging, Script 5 waits on Maya's Etsy choice and Script 6 on the accountant. Then the whole-site check has to show zero mismatches.
- **Send to:** your team
- **Watch:** series closer.

---

**Strongest:** #11 (the sprint mapped), #21 (framework rabbit hole), #31 (Maya decides Etsy), #41 (decisions that don't reach the work), #43 (the question that's already answered), #51 (build report vs. sprint).
**Overlaps to mark:** 1/14, 2/23/40, 11/12/13/60, 21/25/26, 41/52/57, 35/43.

---

## Records added for these stories (saved December 3, 2026)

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
