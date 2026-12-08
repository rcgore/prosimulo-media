# Task: revise existing stories to the December 2026 review rules

Read `STORY_SPEC.md` first, especially section 3 (slide 1 hook, scene tags, step strip) and section 4 (hook line, ProSimulo line, habit line). The issue lists the story IDs to revise. For each one:

1. **Write the hook.** One question a real person would ask, naming the problem the story solves, in at most about 7 words so it sets on two lines at fs 96. Use the story's own subject (the deed, the turnover, the paving notice). No product name. Example: FAM-001 → "Could your kids find the deed?"
2. **Slide 1.** Hook on top at about fs 96 over two lines; the action line under it in the smaller steel-blue type. If the save is a photo, the action line says exactly what is photographed: "Take a picture of where the deed is." Scale the phone down to fit below; keep every text line above the thumb.
3. **Scene tags** on every phone slide except the close, as the spec describes.
4. **Step strip.** "Snap it." becomes "Take a picture." Everything else stays.
5. **post.md.**
   - Long, Threads, X and Bluesky: first line becomes ➡️ plus the hook in look-alike bold letters (Unicode mathematical sans-serif bold; characters with no bold form stay plain). Remove the old first sentence only if it now repeats the hook; otherwise keep it as the next paragraph.
   - Long and Threads: add the ProSimulo line as the second paragraph: "ProSimulo saves what matters from your AI chats, so a new chat can find it years later."
   - Every "Snap it" becomes "Take a picture".
   - Reddit: plain text; change only "Snap it".
   - Nothing else changes: the real answers, the slide content and the closing two lines stay exactly as they are.
6. Update the story's config in `templates/`, rebuild its slides with `templates/build_carousel.py`, and look at every slide.

Rules: don't edit STORY_SPEC.md, the briefs or the builder. ProSimulo is read-only. Don't post anything. Open one pull request, name the model in its description, and list each story's hook in the description.
