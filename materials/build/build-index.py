"""Builds index.html for learn-raspberry-pi-5-with-phoebe. Mindmap data via json.dumps."""
import json, pathlib, re
R = pathlib.Path(__file__).resolve().parents[2]
donor = (R.parent / "learn-databricks-with-phoebe" / "index.html").read_text()
style = donor[donor.index("<style>"):donor.index("</head>")]
style = style.replace('<style>/* contrast-patch-2 */', '<style>/* contrast */')

L = [
 ("a1-the-lock-in-itch.html","🔐","#34D399","The lock-in itch","Seven tools, seven slices of you, and none of them holds all of it. Three kinds of lock-in, three afternoon tests, and the design line: the files are the product.",["Seven slices","Format, access, habit","Files are the product"]),
 ("a2-the-prd.html","📝","#34D399","From itch to PRD","Goals, the non-goals that do the real work, a data boundary between personal and work, requirements that each carry a test, ten options scored, and a pre-mortem.",["Non-goals","Data boundary","Pre-mortem"]),
 ("a3-the-tech-spec.html","🧩","#FBBF24","The tech spec","What the PRD says, the TRD makes buildable: principles with tests, three zones, roles that may and may not write, data contracts, and the harness around the model.",["Principles + tests","Roles","Plan, then apply"]),
 ("a4-improve-it-with-skills.html","🛠️","#FBBF24","Improve the design with top skills","Adopt, borrow, build or skip the best open-source second-brain skills; a skills bill of materials; and a four-lens review that changed the design.",["Adopt or borrow","Bill of materials","Lethal trifecta"]),
 ("a5-make-it-happen.html","🚀","#FB923C","Make it happen","The nano-version in one evening, two spikes on the riskiest unknowns, stage gates that each end in something working, and time-boxed proofs.",["Nano-brain first","Stage gates","Time-boxed proofs"]),
 ("a6-improve-the-skills.html","🔁","#F87171","Skills that improve themselves","Read fifty notes before trusting a metric, keep rate as the main number, autonomy earned per job, and one upgrade a month that must beat the last.",["Keep rate","Earned autonomy","Upgrade loop"]),
]
B = [
 ("b1-pi-5-headless-setup.html","🍓","#34D399","A Pi 5 with no screen","What to buy and why, a headless install from the laptop, five checks over SSH, and a private network with no port open to the internet.",["Buy for uptime","Headless install","Private network"]),
 ("b2-the-plain-markdown-vault.html","🗂️","#34D399","The plain-markdown vault","Who writes in which folder, the front matter every note carries, three data classes, and a vault that reads perfectly with every plugin switched off.",["Who writes where","Front matter","No plugin needed"]),
 ("b3-scan-and-triage.html","🔎","#FBBF24","Scan before you touch","A read-only inventory with fingerprints, triage by folder not by file, move never delete, and work folders judged by name only.",["Read-only scan","Triage by folder","Move, never delete"]),
 ("b4-sync-and-the-git-exit.html","🔄","#FBBF24","Sync is a pipe, git is the exit","Headless sync on the Pi, one nightly commit that only the Pi makes, a restore from yesterday, and what happens when you and the agent touch the same note.",["Sync as a pipe","Nightly history","Your edits win"]),
 ("b5-the-agent-handoff.html","🤝","#FB923C","Any agent, five minutes","One entry file and a small context folder that any AI reads first, so moving between company Claude, personal Claude and ChatGPT takes minutes.",["AGENTS.md","context/ folder","Same five answers"]),
 ("b6-ingest-through-a-screen.html","🛂","#FB923C","Ingest through a screen","Seven sources, one rule: convert, review, screen, batch. A blocklist that lives outside the vault, a planted fake name, and a model that only proposes.",["Seven adapters","Sensitivity screen","Changesets"]),
 ("b7-the-lock-in-meter.html","📏","#F87171","The lock-in meter","A computed bench: portability out of 100, hours to leave every tool, items lost if one disappears, and the bill when one doubles. Four stacks, then yours.",["Portability score","Exit time","Price shocks"]),
 ("b8-run-it-quietly.html","🌙","#F87171","Run it quietly","Nightly, weekly and monthly jobs, a morning report written by a script, one tap a day, a ten-minute review, a stop switch, and the optional offline model.",["Morning report","One tap a day","Rebuild drill"]),
]

def cards(rows, track):
    out=[]
    for i,(href,ic,diff,title,blurb,_) in enumerate(rows,1):
        num = f"{track} session {i}" + (" · start here" if i==1 else "")
        meta = ""
        if i==1: meta='\n        <span class="meta"><span class="pill amber">▶ Start here</span></span>'
        if track=="Builder" and i==7: meta='\n        <span class="meta"><span class="pill amber">the bench</span></span>'
        if track=="Leader" and i==6: meta='\n        <span class="meta"><span class="pill amber">the leader capstone</span></span>'
        out.append(f'''      <a class="course-card" href="courses/{href}" style="--diff:{diff}">
        <span class="cicon">{ic}</span>
        <span class="cnum">{num}</span>
        <h3>{title}</h3>
        <p>{blurb}</p>{meta}
      </a>''')
    return "\n".join(out)

mm = {"title":"Own your\nmemory","centerColor":"#7A0050","sessions":[
  {"label":t if len(t)<=22 else t[:22].rsplit(" ",1)[0],"href":"courses/"+h,"concepts":[{"label":c,"href":"courses/"+h} for c in cs]} for (h,_,_,t,_,cs) in L+B]}

html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<!-- social:start -->
<meta name="description" content="Fourteen sessions on owning your memory: a tool-agnostic second brain whose master copy is plain files on a Raspberry Pi 5 at home. Six leader sessions go from an idea to a PRD, a tech spec, a design review with the best open-source skills, a build plan and skills that improve themselves. Eight builder sessions build it. Free, by Phoebe Fu.">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Learn with Phoebe">
<meta property="og:title" content="Raspberry Pi 5: Own Your Memory">
<meta property="og:description" content="Plain files on a CPU you own are the product. Every AI tool and note app is a pipe, a viewer or a worker you can unplug the same afternoon.">
<meta property="og:url" content="https://phoebefu6.github.io/learn-raspberry-pi-5-with-phoebe/">
<meta property="og:image" content="https://phoebefu6.github.io/learn-raspberry-pi-5-with-phoebe/assets/og-cover.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="Raspberry Pi 5: Own Your Memory">
<meta name="twitter:description" content="A tool-agnostic second brain on a Raspberry Pi 5, from idea to PRD to build.">
<meta name="twitter:image" content="https://phoebefu6.github.io/learn-raspberry-pi-5-with-phoebe/assets/og-cover.png">
<!-- social:end -->
<title>Raspberry Pi 5: Own Your Memory - Learn with Phoebe</title>
<link rel="stylesheet" href="assets/style.css?v=1">
{style}</head>
<body>

<header class="masthead">
  <div class="wrap">
    <div class="eyebrow">Learn with Phoebe · Productivity</div>
    <h1>Raspberry Pi 5: <span class="accent">Own Your Memory</span></h1>
    <p class="sub">A company Claude, a personal Claude, a personal ChatGPT, a paid Obsidian plan, a paid Notion workspace, a shared drive and three laptops: each knows a slice of you, and none knows all of it. This is not a local-AI project. A Raspberry Pi 5 at home keeps the one copy of your memory that you own, as plain files with a nightly history, and every tool plugs into it and can be unplugged the same afternoon. Six leader sessions follow one real build, anonymised, from an itch to a PRD, a tech spec, a design review with the best open-source skills, a build plan and skills that keep improving. Eight builder sessions build it, with a laptop-only path until your Pi arrives, and end on a bench that measures your own lock-in.</p>
    <div class="stats-row">
      <div class="stat"><b data-count="14">14</b><span>sessions, two tracks</span></div>
      <div class="stat"><b data-count="7">7</b><span>tools, one memory</span></div>
      <div class="stat"><b data-count="1">1</b><span>folder of plain files you own</span></div>
      <div class="stat"><b data-count="15">15</b><span>minutes a week to keep it running (target)</span></div>
      <div class="stat"><b data-count="45">45</b><span>min per session</span></div>
    </div>
  </div>
</header>

<main class="wrap">

  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>Leader track 🧭 <span style="font-size:.85rem;font-weight:600;color:var(--muted)">· six sessions, no code</span></h2>
      <p class="plede">For anyone who decides what gets built: how an idea becomes a PRD, a PRD becomes a tech spec, the best existing skills improve the design, a plan makes it real, and the skills keep getting better after launch.</p>
    </div>
    <div class="course-grid">
{cards(L,"Leader")}
    </div>
  </section>

  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>Builder track 🔧 <span style="font-size:.85rem;font-weight:600;color:var(--muted)">· eight sessions, hands-on</span></h2>
      <p class="plede">For whoever builds it: the Pi, the vault, the scan, sync and the git exit, the hand-off to any AI, ingestion through a screen, the lock-in bench, and a rhythm that runs at under fifteen minutes a week.</p>
    </div>
    <div class="course-grid">
{cards(B,"Builder")}
    </div>

    <div class="diff-legend">
      <span><i style="background:#34D399"></i>start here</span>
      <span><i style="background:#FBBF24"></i>foundations</span>
      <span><i style="background:#FB923C"></i>hands-on</span>
      <span><i style="background:#F87171"></i>advanced and capstone</span>
    </div>
  </section>

  <section class="section">
    <div class="paths">
      <h2>Choose your path 🗺️</h2>
      <p class="plede">Three doors into the same build. Each starts at a session 1, because "the files are the product" is what makes the rest make sense.</p>
      <div class="path"><b>💡 I have an idea, not a spec</b>
        <a class="pstep" href="courses/a1-the-lock-in-itch.html">L1</a>
        <span class="parr">→</span>
        <a class="pstep" href="courses/a2-the-prd.html">L2</a>
        <span class="parr">→</span>
        <a class="pstep" href="courses/a3-the-tech-spec.html">L3</a>
        <span class="parr">→</span>
        <a class="pstep" href="courses/a5-make-it-happen.html">L5</a>
        <span style="font-size:.82rem;color:var(--muted)">from an itch to a plan you can hand over</span>
      </div>
      <div class="path"><b>🔀 I switch AI tools every day</b>
        <a class="pstep" href="courses/a1-the-lock-in-itch.html">L1</a>
        <span class="parr">→</span>
        <a class="pstep" href="courses/b5-the-agent-handoff.html">B5</a>
        <span class="parr">→</span>
        <a class="pstep" href="courses/b7-the-lock-in-meter.html">B7</a>
        <span style="font-size:.82rem;color:var(--muted)">one context any AI reads, and a number for your lock-in</span>
      </div>
      <div class="path"><b>🍓 My Pi just arrived</b>
        <a class="pstep" href="courses/b1-pi-5-headless-setup.html">B1</a>
        <span class="parr">→</span>
        <a class="pstep" href="courses/b2-the-plain-markdown-vault.html">B2</a>
        <span class="parr">→</span>
        <a class="pstep" href="courses/b4-sync-and-the-git-exit.html">B4</a>
        <span class="parr">→</span>
        <a class="pstep" href="courses/b8-run-it-quietly.html">B8</a>
        <span style="font-size:.82rem;color:var(--muted)">from an empty board to a brain that tends itself</span>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>Your passport 🎫</h2>
      <p class="plede">Clear all three quiz questions in a session and it gets stamped. Fourteen stamps across both tracks, and they live in this browser only.</p>
    </div>
    <div class="pp-strip"></div>
  </section>

  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>What is real here 🧾</h2>
      <p class="plede">A second brain is only worth trusting if it says where each claim came from. These pages do the same.</p>
    </div>
    <table class="clean">
      <tr><th>Claim</th><th>Status</th></tr>
      <tr><td>The running case</td><td>A real build, anonymised: one person's PRD, tech spec, review and setup guide, written over one week before any of it was built. No employer, client or person is named</td></tr>
      <tr><td>Targets in the case (15 minutes a week, rebuild in 2 hours, 17 of 20 questions)</td><td>Targets the case set, not results. Nothing in the case has been measured yet, and the pages say so each time</td></tr>
      <tr><td>Ten options scored out of 100</td><td>The case's own pre-test estimates, labelled as estimates</td></tr>
      <tr><td>Every number on the lock-in bench</td><td>Computed in your browser from the inputs on screen; the weights and the four example stacks are a teaching model, not a standard</td></tr>
      <tr><td>Tool commands (headless sync, the agent runtime, exports)</td><td>From each tool's own documentation as read in December 2026; several are in beta, so check the docs on the day</td></tr>
      <tr><td>Speed of a small model on a Pi 5</td><td>Contested: community benchmarks report roughly 3 to 10 tokens per second; measure your own</td></tr>
    </table>
  </section>

  <section class="section mm-section">
    <h2>The knowledge map 🧠</h2>
    <p class="mm-lede">Both tracks at a glance - hover a session to spotlight its concepts, click any node to jump in.</p>
    <div class="mm-wrap"><div id="mindmap"></div></div>
  </section>

  <footer class="pagefoot">
    <span>learn-raspberry-pi-5-with-phoebe · by Phoebe Fu &nbsp;·&nbsp; 📚 <a href="https://phoebefu6.github.io/learn-with-phoebe/">Learn with Phoebe ↗</a></span>
    <span>Neighbours on the shelf: <a href="https://phoebefu6.github.io/learn-pkm-with-phoebe/">PKM ↗</a> &nbsp;·&nbsp; <a href="https://phoebefu6.github.io/learn-obsidian-with-phoebe/">Obsidian &amp; Linked Notes ↗</a> &nbsp;·&nbsp; <a href="https://phoebefu6.github.io/learn-skills-library-with-phoebe/">Your Own Skills Library ↗</a></span>
  </footer>

</main>

<script>
window.MINDMAP_DATA = {json.dumps(mm, ensure_ascii=False, indent=2)};
</script>
<script src="assets/app.js?v=1"></script>
<script src="assets/mindmap.js?v=1"></script>
</body>
</html>
'''
(R/"index.html").write_text(html)
print("ok", len(html.splitlines()))
