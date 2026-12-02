# Carousel template: hand-held phone, zoomed (approved December 1, 2026)

Use for stories told as a short chat sequence (4-7 slides, 1080x1350).

Fixed on every slide:
- ProSimulo header (icon + wordmark) with the slide number (n/N); no silo tag
- The same hand holding the phone (hand-phone-greenscreen.png), zoomed about 1.6x so the chat is readable
- Step strip "Chat it. / Confirm it. / Forget it." (or "Snap it." / "Attach it." / "Save it." as step 1); the active step lights up
- Footer: "Your information. Your AI. Your control." and the landing link

Changes per slide:
- The explainer line at the top (two lines: navy, then steel blue)
- The phone screen (chat title, bubbles, answer)

Story pattern (BIZ-001):
1. Casual message + the AI's drafted record
2. "Yes, and include ..." in the user's own words
3. Review: "Nothing has been saved. Confirm to save, Edit to revise, or Cancel to discard." then "Confirm" then "Saved" (no buttons)
4. "Two weeks later, a new chat." Question + the real answer below it
5. Close: icon, "ProSimulo gives your AI a memory you control.", link, example note

Dialog rule: any answer shown must be real (run against the records, trimmed only for length). A save may be staged only if everything it shows is already in the Item.

Build: python3 build_carousel.py config.json  (see carousel_example_BIZ-001.json; per slide keys: a, b, step, screen, optional title, fs)

Closing slide (standard, approved December 1, 2026):
- Phone shows a capture of prosimulo.ai/showcase.html, zoomed larger (no white band; scale 1.95, ph_top 120)
- Floating white card: "Find your example." / "Assets, business, writing, coding and more."
- Bottom bar replaces the step strip: "Works with the AI you already use."
- Footer link: prosimulo.ai/showcase.html
- Per-slide keys used: full_html, ph_top, scale, cy, hfs, strip_text, link

See STORY_SPEC.md at the repo root for all story rules (it supersedes this file where they differ).
