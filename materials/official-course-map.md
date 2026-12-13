# Course map - learn-raspberry-pi-5-with-phoebe

Internal build document. Never linked from an audience page.

**Title:** Own Your Memory - a tool-agnostic second brain on a Raspberry Pi 5
**Shape:** Leader 6 (a1-a6, idea to spec to better design to plan to self-improving skills) + Builder 8 (b1-b8, the hands-on build). Bench in b7.
**Audience:** personal / KOL followers - knowledge workers who juggle several AI tools, note apps and laptops.
**Grilled:** 2026-12-13 (Phoebe). Running case = Phoebe's own Pi Brain build, ANONYMISED. Re-verify fast-moving tools (obsidian-headless beta, Hermes, model names) before delivery.

## The one idea (every page serves it)

This is NOT a local-LLM project. The Pi holds the one copy of your memory that you own: plain markdown files plus git history, on your own CPU at home. Every tool around it - enterprise Claude, personal Claude, personal ChatGPT, Obsidian (paid Sync), Notion (paid), Google shared drive, local files on three laptops - is a pipe, a viewer or a worker that can be unplugged. A small local model on the Pi is an optional extra for offline lookups, taught in b8 only.

Design line (from the case TRD): "Plain markdown files are the product; everything else is a replaceable worker or viewer around those files."

Second promise: minimal interruption. The design target is under 15 minutes a week and one tap a day to keep it running (case TRD quality target). If it asks for more, the design is wrong, not the person.

## The running case (label on every page: "a real build, anonymised")

A data leader works across seven places: a company Claude account, a personal Claude account, a personal ChatGPT account, a paid Obsidian Sync plan, a paid Notion workspace, a Google shared drive, and local files on three laptops. She bought a Raspberry Pi 5 (8 GB) and in one week went from an idea to a PRD (v0.1 then v0.2), a technical design (TRD v0.1, then v0.2 after a mentor-panel review), a scan of her first laptop, and a step-by-step SOP. The pages narrate that path. Strip on the way in: employer name, client names, the triage sheet id, folder names, people, Google account. Never name the employer. Never call it "Phoebe's build" (the grill chose anonymised).

Case facts usable on pages (tier C = from the case documents, anonymised):
- Time line: PRD v0.1 day 1; PRD v0.2 day 4 (Pi merged in as the "home node"); TRD v0.1 and v0.2 day 7. No build before the owner's yes. [C]
- First laptop scan: about 25,000 document files in 140 folders, each folder given a proposed domain and action in one triage sheet; 26 folders needed the owner's call. [C]
- PRD rubric (100 points): exit and portability 25, any-agent access 20, governance 20, retrieval 15, fit with existing setup 10, cost and effort 10. [C]
- Ten candidates scored (pre-PoC estimates, labelled as estimates, not tests): markdown + git LLM wiki 87 (spine); Basic Memory 83; Obsidian + AI plugins 74; Khoj 69; Onyx 67; AnythingLLM 66; Mem0/OpenMemory 62; Anytype 61; Notion as home 60; NotebookLM 45. Reading: "the answer is a stack, not a winner". [C]
- Data boundary, owner's words paraphrased: all personal material plus the thinking, planning, strategy and learning part of work; never business secrets or domain-specific data. Work folders judged by name only; their content never sent to a cloud model at triage. [C]
- Budget ceiling USD 200 a month; expected 25-160; Obsidian Sync 4-10 a month (estimate, check at purchase); cloud model cap assumed USD 30. [C, estimates]
- Five tending jobs: compile (nightly), link (nightly), merge (weekly, proposals only), structure (weekly lint + hubs), viewpoints (weekly perspectives note). [C]
- Writer rule: the agent never edits the owner's sentences; it writes its own files stamped author: agent and one marked "Related" block. [C]
- Mentor review changes TRD v0.1 -> v0.2: model proposes, code applies (changeset, no write tool); curator egress to the model API only, morning report written by a script; a third data class "private" that never leaves the Pi; autonomy L0 propose / L1 own folders / L2 the Related block, promoted by keep rate (80 percent over 2 weeks and 30+ rated items for L1; 4 weeks clean for L2); evals from the owner's own labels (read 50 notes first); nano-brain prototype + Pi spike before the build; vectors only on a measured gap; upgrade loop quarterly first. [C]
- Quality targets: nightly run under 60 minutes at 25 items; recovery point 24 hours of agent work; Pi rebuilt from git in under 2 hours; phone note on the Pi in under 2 minutes; keep rate 80 percent+ above L0; retrieval 17 of 20 golden questions plus 3 of 3 "not in the brain"; owner time under 15 minutes a week; system code under about 2,000 lines of Python. [C, targets not results]
- Pipe-swap test: switch off Obsidian Sync, carry the vault with Syncthing or plain git, all devices back in step within one hour, no note lost. [C, a requirement, not yet run]
- Build order: 0 nano-brain (one evening, Mac) + Pi spike, A skeleton, B first notes (50-item sample, all jobs at L0), C home node, D sources, E enrich, F upgrade loop. [C]
- Pre-mortem lines: "Nine products were started in one week and none finished"; "The Pi became a hobby"; "Obsidian Sync became the thing you could not leave"; "It became a landfill". [C]

Not yet true (teach as plan, never as result): nothing is installed; no PoC has run; no golden questions written; Hermes on Pi and `ob sync --continuous` on arm64 unverified.

## Verified public facts (tier A = read at source; R = reported/secondary)

- Raspberry Pi 5 8 GB; official 27W USB-C supply recommended for stable USB power with a disk; active cooler advised under sustained load; Raspberry Pi OS Lite 64-bit; headless setup via Raspberry Pi Imager customisation (hostname, user, Wi-Fi, SSH key). [A: raspberrypi.com docs; case setup guide]
- Obsidian Headless Sync (`obsidian-headless`, command `ob`): open beta, Node 22+, `ob login`, `ob sync-setup`, `ob sync --continuous`; never run desktop Sync and headless Sync for the same vault on the same device. [A: obsidian.md/help/sync/headless, as read 2026-12-10; re-verify]
- Karpathy "LLM wiki" pattern: raw sources, compiled markdown wiki, index.md and log.md, an agent maintains it. [A: gist 442a6bf555914893e9891c11519de94f]
- Tina Huang, "Local AI In 19 Minutes" (YouTube, 2026-12-07) and the Lonely Octopus Pi Brain runbook: Pi 5 8 GB, llama.cpp, Gemma 4 E2B Q4, Hermes agent, Obsidian vault + headless Sync, a coding agent runs the install over SSH. Her own runbook notes Hermes runs on a cloud model, not the Pi model. [A, case guide read the transcript in full]
- Gemma 4 E2B on a Pi 5: community benchmarks disagree, roughly 3 to 10 tokens per second. CONTESTED: teach the range, tell learners to measure with llama-bench. [R]
- Simon Willison, "the lethal trifecta" (June 2025): private data + untrusted content + a way to send data out. [A]
- Hermes agent (NousResearch/hermes-agent, MIT): profiles, skills, cron, MCP; star counts as reported 2026-12-13 (271,237) - quote as "as reported that day". [R]
- obsidianmd/obsidian-skills (MIT, 58,429 stars reported 2026-12-13): obsidian-markdown, obsidian-bases, defuddle. [R]
- Borrowed patterns (all MIT unless noted): claude-obsidian (fingerprint-checked journaled writes), obsidian-second-brain (maintenance cadence, merge into a redirect), karpathy-llm-wiki (grounding invariant: every number, date, quote in an agent page must appear verbatim in its source), My-Brain-Is-Full-Crew (guard hooks exit code 2), basic-memory (AGPL-3.0, markdown knowledge graph over MCP), notoma (no licence - pattern only). [R, GitHub API 2026-12-13]
- markitdown converts PDF, Word, PowerPoint, Excel, HTML, CSV to markdown. [A]
- Syncthing: free, peer-to-peer file sync. Tailscale: private network, no port forwarding. [A]
- Export paths: Notion "Export all workspace content" Markdown & CSV; ChatGPT and Claude data exports in account settings; Google Drive via browser download or rclone read-only scope. Menu wording changes - re-verify on screen. [A, re-verify]

## Per-session coverage

### Leader track (no code; a planning page and a decision each time)
- **a1 The lock-in itch** (green). Seven tools, one memory. Where your knowledge actually lives today; the three kinds of lock-in (format, access, habit); "files are the product". Build-along: the Memory Map - list every tool, what it holds, export format, minutes to leave. Seam: PKM owns note method.
- **a2 The PRD** (green). Turning the itch into goals, non-goals, decisions locked, requirements with acceptance tests, a data boundary (personal / work-thinking / out of scope), a pre-mortem. Case: v0.1 to v0.2 and why the scope changed twice. Build-along: a one-page PRD with five non-goals and three acceptance tests. Seam: learn-requirements-specs owns general spec craft.
- **a3 The tech spec** (yellow). PRD says what and why; TRD says how. Principles (files are the API, sources immutable, your words are yours, deterministic first, everything derived is disposable, least privilege); architecture zones; data contracts (front matter, marked block, run ledger); the harness. Build-along: write five principles, each with a test. 
- **a4 Improve the design with top skills** (yellow). Mentor-panel review as a design tool; adopt vs borrow vs build vs skip; skills bill of materials with licence and last push; the v0.1 to v0.2 change table; the lethal trifecta. Build-along: score three candidate skills on the rubric and write one adopt/borrow decision record. Seam: learn-skills-library and learn-claude-skills own writing skills.
- **a5 Make it happen** (orange). Build order with stage gates, nano-brain first, the Pi spike, PoCs with pass lines and 90-minute time boxes, "the Pi became a hobby" guard, success measures. Build-along: a stage plan where each stage ends with something that works alone.
- **a6 Improve the skills** (red). Self-upgrade loop: error analysis on 50 notes, keep rate as the main number, autonomy L0-L2 earned, golden questions, shadow trial, one candidate a month, pinned versions and a ledger; "done for today" folds lessons into the skill. Build-along: a keep-rate log and a promotion rule.

### Builder track (hands-on; the Pi is needed from b1, but every build-along has a laptop-only path)
- **b1 Pi 5 headless setup** (green). Shopping list, Imager customisation, first boot, SSH checks (`uname -m` = aarch64, `free -h`, `df -h`), updates, Tailscale, disk encryption note. Laptop-only path: the same vault folder on the Mac; the Pi joins later.
- **b2 The plain-markdown vault** (green). Folder layout (raw/, notes/, concepts/, entities/, topics/, agent/, context/), SCHEMA.md, index.md, log.md, AGENTS.md, POLICY.md; front matter contract; classes private/personal/public; no required plugin (J5). Build-along: create the skeleton and one note with full front matter; open it in a plain text editor.
- **b3 Scan and triage** (yellow). The SOP: look before you touch, move never delete, your yes per batch, work stays out (judged by name only), leave MOVED.md, one record per source. scan.py read-only inventory -> manifest.csv; triage by FOLDER not file. Build-along: scan one folder read-only and triage ten folders.
- **b4 Sync and the git exit** (yellow). Obsidian Sync is a pipe, not the home; headless sync on the Pi; only the Pi commits nightly; conflict copies; quiet window; recovery table. Build-along: two-way sync test plus a nightly commit job.
- **b5 The agent handoff** (orange). AGENTS.md as the entry contract; context/ folder (about-me, now, preferences) agents load first; session-start ritual (SCHEMA, index, last 30 lines of log); one context file so switching between company Claude, personal Claude, ChatGPT, Codex takes minutes; read-only MCP for chat-only clients; portable context report prompt. Build-along: AGENTS.md + context/now.md, then the same five questions asked to two different AI tools. Seam: learn-context-engineering (planned) owns context engineering in general.
- **b6 Ingest through a screen** (orange). Seven adapters, one rule: convert to markdown, review, drop into raw/inbox, ingest one batch; the work filter table; sensitivity screen with a blocklist kept outside the vault; quarantine; plan-apply (model returns a changeset, code applies). Build-along: a blocklist, a planted fake client name, and proof it is stopped. Seam: learn-agent-secrets-access owns secrets.
- **b7 The Lock-in Meter (bench)** (red). Computed in the browser: each tool's portability score, exit time, and what breaks if one tool doubles its price or disappears. Ladder of four stacks: (1) everything in one notes app, (2) app + exports, (3) files on your CPU with the app as a pipe, (4) files + git + rehearsed pipe-swap. Build-along: enter your own seven tools.
- **b8 Run it quietly** (red). Nightly/weekly/monthly cadence, morning report written by a script, one tap a day, 10-minute weekly review, stop switch (PAUSE file), budgets, rebuild drill (<2h), optional local model for offline lookups (contested 3-10 tok/s), "a second brain that becomes a second job" guard.

## Bench spec (b7, `assets/lockin-bench.js`, real computation, no simulation)

Each tool row: role (home | pipe | viewer | worker | source), storage (own-cpu-plain | cloud-plain-export | cloud-proprietary-export | cloud-no-export), export format (markdown | csv/json | html/pdf | none), sync dependency (yes/no), price per month, items held.
Portability per tool (0-100) = format 40 (markdown 40, csv/json 28, html/pdf 12, none 0) + storage 35 (own-cpu-plain 35, cloud-plain-export 22, cloud-proprietary-export 10, cloud-no-export 0) + role 25 (pipe/viewer/worker 25, source 15, home 0 unless home is own-cpu-plain then 25).
Exit minutes per tool = setup minutes by storage (own-cpu-plain 0, cloud-plain-export 20, cloud-proprietary-export 60, cloud-no-export 240) + items x seconds per item by format (markdown 0, csv/json 0.5, html/pdf 3, none 30) / 60.
Stack score = items-weighted mean portability. "Price doubles" = recompute the monthly bill; flag any tool where the doubled price lands on the HOME role. "Tool disappears" = notes lost = items held by that tool if it is the only holder (home and not own-cpu), else 0.
All weights are teaching constructs, labelled on the widget: "the weights are a teaching model, not a standard; change them and watch the ranking".

## Seams (link out, never re-teach)

| Neighbour | Owns | This course takes |
|---|---|---|
| learn-pkm-with-phoebe | note-taking method (capture, PARA, progressive summarisation) | only "projects as a view" and the weekly review as a running cost |
| learn-obsidian-with-phoebe | the app: links, graph, plugins, Bases | only Sync as a pipe and "no required plugin" |
| learn-notion-with-phoebe | workspace craft | Notion as a SOURCE with an export path |
| learn-skills-library-with-phoebe, learn-claude-skills-with-phoebe | writing and organising skills | choosing, pinning and upgrading skills for this one system |
| learn-requirements-specs-with-phoebe | spec craft for data products | the PRD -> TRD chain on one personal system |
| learn-agent-secrets-access-with-phoebe | secrets and access for agents | only "keys never in the vault" |
| learn-ai-agents-with-phoebe | agent design in general | the curator/librarian roles in this system |

Banned sibling names (do not reuse as h1): "Obsidian & Linked Notes", "PKM", "Notion Mastery", "Your Own Skills Library", "Requirements & Specs".

## Not covered (honest list)

Fine-tuning; a local LLM as the main brain; semantic search over the whole archive; the Arduino display from the runbook; VPS hosting; team or multi-user brains; a public site and newsletter (the case PRD stages them later); Windows/Linux laptop specifics beyond the Mac path; any measured PoC result (none exists yet).

## Appendix - citation forms

- Karpathy, "LLM Wiki" gist (github.com/karpathy, gist 442a6bf5...), read at source.
- Obsidian Help, "Headless Sync" (obsidian.md/help/sync/headless), read 2026-12-10, open beta.
- Tina Huang, "Local AI In 19 Minutes", YouTube, 2026-12-07; Lonely Octopus, "Pi Brain Runbook".
- Simon Willison, "The lethal trifecta for AI agents", simonwillison.net, June 2025.
- NousResearch/hermes-agent, GitHub, star count as reported 2026-12-13.
- Raspberry Pi documentation, "Getting started" and "Raspberry Pi 5" (raspberrypi.com/documentation).
- Case documents: PRD v0.1, PRD v0.2, TRD v0.1, TRD v0.2, SOP - a real build, anonymised, cited as "the case PRD / TRD / SOP".
