# Agent brief - shared by every fan-out page of learn-raspberry-pi-5-with-phoebe

You are writing ONE static HTML session page. No servers, no npm. **If your target file already
exists on disk, do not write it; report that and stop.** Write the file, return its path and one
line of coverage. No HTML in your reply.

## Read first, in this order

1. The template page for YOUR track. Copy its structure, classes, SVG grammar and quiz markup
   EXACTLY, including four options per quiz question:
   - Leader: `/Users/phoebe.fu/Documents/Claude_Work/github_repo/learn-raspberry-pi-5-with-phoebe/courses/a1-the-lock-in-itch.html`
   - Builder: `/Users/phoebe.fu/Documents/Claude_Work/github_repo/learn-raspberry-pi-5-with-phoebe/courses/b1-pi-5-headless-setup.html`
2. The source map: every verified number, its evidence tier, per-session coverage, the seams. Use
   ONLY its numbers; never invent a statistic; if a fact is missing, teach the uncertainty.
   `/Users/phoebe.fu/Documents/Claude_Work/github_repo/learn-raspberry-pi-5-with-phoebe/materials/official-course-map.md`
3. The stylesheet `:root` block for the palette tokens: `/Users/phoebe.fu/Documents/Claude_Work/github_repo/learn-raspberry-pi-5-with-phoebe/assets/style.css`

## Page skeleton (keep every component)

toolbar (crumb EXACTLY "<a href="../index.html">learn-raspberry-pi-5-with-phoebe</a> / Leader session N of 6" or "... / Builder session N of 8", #toggle-all, #zoom-toggle) · masthead (eyebrow
"Learn Raspberry Pi 5 with Phoebe · Leader track · Session N of 6" (or "Builder track · Session N of 8"), h1 with one `<span class="accent">`, .sub, .chip-row with the level chip
(🟢 Start here / 🟡 Building / 🟠 Stretch / 🔴 Deep end, per the map's colour for the session), .agenda a1-a4) · main.wrap · section#intro (Part 0: kicker, .lede, .legend pills,
.callout.win "★ What you walk out with tonight") · 3 Parts, each `section.section#part-N` with
section-kicker (klabel "Part N · covers ...", h2, `.tag.concept "N min live"`), a `.lede`, ONE
figure, `details.card` accordions (summary: `.mode.live` or `.mode.self`, title, `.mini`,
`.caret ▶`), at least one `.callout.example` with `span.ex-pill` "Real world" on the page ·
section#demo-1 Build-along (kicker `.tag.demo "★ 22 min · everyone builds"`, .lede, ONE figure,
`.steps > .step`, each with a `.prompt-box.good` carrying a `span.label` where a prompt or command helps; Leader build-alongs are no-code planning artefacts; Builder build-alongs are commands with a laptop-only path for anyone whose Pi has not arrived)
· section#exercise Homework (ol, 4 items) · section#quiz (3 x `.quiz-q data-answer="0-based"`,
`p.qtext`, FOUR `button.qopt` "A · ..." to "D · ...", `p.qwhy`; one `p.quiz-score` after the
last; vary the correct letter) · section#official, h2 EXACTLY "What this session teaches, and where it came from",
`.covered > .covered-row` (pill solid ✓ / light ◐ + name + note), then the `.mono` line EXACTLY
"Every fact on this page, and its verification tier, is recorded in the course's source map." ·
section.cheat#cheatsheet (h3 "Leader session N cheat sheet <span>· pin this</span>" or "Builder session N cheat sheet ...", .grid-2 of six
.cheat-item) · `.callout.next` with `.nx-pill` "Next session" · footer.pagefoot ·
`<script src="../assets/app.js?v=1">`.

Head: the template's social meta block with this page's own title/description/url
(https://phoebefu6.github.io/learn-raspberry-pi-5-with-phoebe/courses/<file>);
`<title>Leader session N · <Title> - learn raspberry pi 5 with phoebe</title>`; `<link rel="stylesheet" href="../assets/style.css?v=1">`.
Nothing else external.

First `details.card` in the FIRST Part is `open`; no other. Sentence case headings. Warm
practitioner voice, concrete, never dry. Inside prompt-boxes escape `&` `<` `>`. 450 to 650 lines
is guidance about depth, never a target: never collapse whitespace, dissolve a list into a
paragraph, or drop a component to fit.

## Hard rules (a violation is rework)

- NEVER an em dash or en dash, anywhere (prose, code, aria-labels, comments). Hyphen only.
- No meta text: never "this course", "in this course", "the course teaches", "banned here". State
  the professional norm directly with its reason. The two exact estate phrases above are the only
  self-references; "session 5" or "builder session 4" cross-references are fine.
- Attribution "by Phoebe Fu". Never "built with" a tool.
- Every number comes from the map or is labelled constructed. For constructed data print "your
  numbers will differ", never invented outputs as if run.
- Contested or missing evidence: teach the disagreement; never resolve what the literature has not (Pi model speed is contested: 3 to 10 tokens per second, measure your own).
- Citations in the exact form of the map's appendix; anything marked R is "reported".
- Describe chance in plain words.
- Default to the English word; no Chinese terms.
- Titles, widget ids and class names must not collide with siblings: "Obsidian & Linked Notes", "PKM", "Notion Mastery", "Your Own Skills Library", "Requirements & Specs", "AI Agents".
- COURSE-SPECIFIC:
  - This is NOT a local-LLM project. Never frame the Pi as "your private AI". The Pi holds the always-on copy of plain files plus nightly git history; the local model is optional and appears only in b8.
  - The running case is "a real build, anonymised": a data leader with seven places (company Claude, personal Claude, personal ChatGPT, paid Obsidian Sync, paid Notion, Google shared drive, three laptops). NEVER name the employer, any client, any person, the Google account, the triage sheet, or say it is Phoebe's own build. Say "the case PRD", "the case TRD", "the case SOP". Each Real world callout ends "A real build, anonymised." or, if invented, "Constructed."
  - Case numbers in the map are TARGETS or ESTIMATES unless the map says otherwise. Nothing has been measured yet: never write a PoC result, a keep rate achieved, or a run that happened.
  - Minimal interruption is the second promise: under 15 minutes a week, one tap a day. Reinforce it where natural.
  - Leader pages are for leaders: no shell commands in the build-along; prompts to an AI are fine.

## Figure grammar (hand-drawn, every figure)

Palette, ONLY these hexes (no invented greys): #24161F (ink) · #5E4D58 (muted) · #CC0085 (accent) · #7A0050 (accent deep, axis captions and values) · #A8006D · #F5A3D3 · #FDF0F8 (accent tint) · #75A928 (leaf) · #1F3300 (leaf ink) · #F1F8E6 (leaf tint) · #EFE4EA · #D9C9D3 · `#FFFFFF` · universal reds
`#991B1B` `#FEF2F2` `#FCA5A5` only for a wrong-way panel.

- `<figure class="zoomable">` > `<svg viewBox="0 0 880 H" role="img" aria-label="the data, not the
  shape">` > `<defs>` + `<style>` + content, then `<figcaption>🔍 Click to zoom - takeaway</figcaption>`.
  Grow H, never W.
- Prefix unique per figure, used for every class and id: page id + letter (a2a, a2b, a2c, a2d; b5a ...).
- `<defs>` holds with the figure prefix P: a wobble filter `id="PSk"`
(`feTurbulence type="fractalNoise" baseFrequency="0.02" numOctaves="2" seed="<int>"` +
`feDisplacementMap scale="2.4" xChannelSelector="R" yChannelSelector="G"`, `x="-3%" y="-3%"
width="106%" height="106%"`), optionally a hachure pattern `id="PHc"` (7x7 userSpaceOnUse, rotate(-38), one
#CC0085 line, opacity .5), an open arrowhead `id="PAr"` (path `M1 1 L9 5 L1 9`, fill none, #24161F stroke
1.6). ALL shapes sit inside ONE `<g filter="url(#PSk)" fill="none" stroke="#24161F" stroke-width="2"
stroke-linecap="round" stroke-linejoin="round">`; rects carry a tiny rotation (under 1 degree for panels). Fills: white, #FDF0F8, #F1F8E6, the hachure for "the pile", and #CC0085 ONLY for the one thing the figure is about (white text on it). Text classes: `.PH` 800 12px ink heading · `.PL` 600 12px
ink label · `.PS` 400 11px muted · `.PB` 800 11px #1F3300 · `.PV` 800 16px #7A0050
value · `.PW` 800 12px white on a fill · `.PA` 700 11px #7A0050 axis caption · `.PN` 400 12px muted
note. Every class in the `<style>` sets its own `fill`.
- ALL `<text>` outside the filtered group, sans stack, never below 10.5px.
- Fit: max chars ≈ (box width - 20) / 7 at 12px, 6.4px per char at 11px; full-width note under 110 chars; 40px between neighbouring labels; bottom
  note 22px below the last row, H clears it by 8px. When in doubt, shorten. A connector line must not cross any text: route lines through empty space; text sitting on hachure gets a white rect behind it.
- Floor: one figure per Part plus one in the build-along. Draw the MECHANISM (what flows where, who may write which file, which step gates which, what is lost when a tool is unplugged), never a metaphor literally, never decoration.

## Voice and honesty

Every Part gets a real-world story from the map's case. Constructed examples say "Constructed." Never claim a test passed.

## Cross-links (absolute URLs)

- PKM method: https://phoebefu6.github.io/learn-pkm-with-phoebe/
- Obsidian app: https://phoebefu6.github.io/learn-obsidian-with-phoebe/
- Notion: https://phoebefu6.github.io/learn-notion-with-phoebe/
- Writing skills: https://phoebefu6.github.io/learn-skills-library-with-phoebe/ and https://phoebefu6.github.io/learn-claude-skills-with-phoebe/
- Spec craft: https://phoebefu6.github.io/learn-requirements-specs-with-phoebe/
- Secrets for agents: https://phoebefu6.github.io/learn-agent-secrets-access-with-phoebe/
- Agents in general: https://phoebefu6.github.io/learn-ai-agents-with-phoebe/
- Hub: https://phoebefu6.github.io/learn-with-phoebe/

## Footer chain(s) and session titles

Leader: a1-the-lock-in-itch.html "The lock-in itch" -> a2-the-prd.html "From itch to PRD" -> a3-the-tech-spec.html "The tech spec" -> a4-improve-it-with-skills.html "Improve the design with top skills" -> a5-make-it-happen.html "Make it happen" -> a6-improve-the-skills.html "Skills that improve themselves"
Builder: b1-pi-5-headless-setup.html "A Pi 5 with no screen" -> b2-the-plain-markdown-vault.html "The plain-markdown vault" -> b3-scan-and-triage.html "Scan before you touch" -> b4-sync-and-the-git-exit.html "Sync is a pipe, git is the exit" -> b5-the-agent-handoff.html "Any agent, five minutes" -> b6-ingest-through-a-screen.html "Ingest through a screen" -> b7-the-lock-in-meter.html "The lock-in meter" -> b8-run-it-quietly.html "Run it quietly"
Footer left: "Leader session N of 6 · learn-raspberry-pi-5-with-phoebe · by Phoebe Fu &nbsp;·&nbsp; 📚 <a href="https://phoebefu6.github.io/learn-with-phoebe/">Learn with Phoebe ↗</a>"
Footer right: "<a href="prev">← Prev: Title</a> &nbsp;·&nbsp; <a href="next">Next: Title →</a>" (first page: "← Course home"; last page: "← Prev" and "Course home").

h1 (sentence case, one accent span) = the session title above.
