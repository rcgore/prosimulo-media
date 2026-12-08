# Task: revise existing stories to the December 2026 review rules

Read `STORY_SPEC.md` first, especially section 3 (slide 1 hook, scene tags, step strip) and section 4 (hook line, ProSimulo line, habit line). The issue lists the story IDs to revise. For each one:

1. **Write the hook.** One question a stranger scrolling past would recognize as their own problem, in at most about 7 words so it sets on two lines at fs 96. Use everyday words: no names from the example (no "Cobblestone", "Valley Paving", "Oak Hollow"), no jargon ("counter", "NOI", "handoff"). The reader has never heard of the example. Good: "Could your kids find the deed?", "What breaks if the move date slips?", "Is the wine actually insured?" Bad: "Is the counter still open?", "Is the Cobblestone price right?"
2. **Slide 1.** Hook on top at about fs 96 over two lines; the action line under it in the smaller steel-blue type. The action line is the thing the reader does, as an instruction, in the story's words: "Take a picture of where the deed is.", "Save the plan before you start.", "Tell your AI once. It finds the rest." Never a label ("The 12 oz price list.", "The plan is saved."). **Scale the whole hand-and-phone photo down to fit below the hook; never crop it.** The thumb and the full screen must stay visible, and every line of screen text sits above the thumb. Shorten the screen text rather than cropping it.
3. **Scene tags** on every phone slide except the close: a yellow pill (#F2A900, navy bold, about fs 38) on the photo at the top left, outside the phone screen, as the spec describes. Not inside the phone.
4. **Step strip.** "Snap it." becomes "Take a picture." Everything else stays.
5. **post.md.**
   - Long, Threads, X and Bluesky: first line becomes ➡️ plus the hook in look-alike bold letters (Unicode mathematical sans-serif bold; characters with no bold form stay plain). Remove the old first sentence only if it now repeats the hook; otherwise keep it as the next paragraph.
   - Long and Threads: add the ProSimulo line as the second paragraph: "ProSimulo saves what matters from your AI chats, so a new chat can find it years later."
   - Every "Snap it" becomes "Take a picture".
   - Reddit: plain text; change only "Snap it".
   - Stay inside the limits: X and Bluesky 280 characters, Threads 500. To make room, drop the old opener sentence first, then shorten the how-it-works sentence.
   - Nothing else changes: the real answers, the slide content and the closing two lines stay exactly as they are.
6. Update the story's config in `templates/`, rebuild its slides with `templates/build_carousel.py`, and look at every slide.

Rules: don't edit STORY_SPEC.md, the briefs or the builder. ProSimulo is read-only. Don't post anything. Open one pull request, name the model in its description, and list each story's hook in the description.
