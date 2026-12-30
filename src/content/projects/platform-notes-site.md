---
title: Platform Notes
summary: "A personal docs site with a kanban board, 3D task timeline, terminal, reader mode and an AI usage dashboard."
track: makers
type: site
stack: [Quartz 5, TypeScript, Docker, three.js, Node]
year: 2026
draft: false
cover: platform-notes/overview-cover.webp
video: { src: /media/platform-notes/tour.mp4, poster: platform-notes/tour-poster.webp }
gallery:
  - { src: platform-notes/startup.webp, title: "Startup cover", caption: "Shown the first time the home page opens in a browser session. It draws the notes as a constellation, one hub per section." }
  - { src: platform-notes/overview.webp, title: "Overview", caption: "A pulse panel for the week, four KPI tiles with sparklines, pull requests per week, and what needs me." }
  - { src: platform-notes/kanban.webp, title: "Board, Kanban", caption: "The board is an Obsidian Kanban file. The same data also opens as a table, a calendar and a 3D view." }
  - { src: platform-notes/skyline.webp, title: "Board, 3D skyline", caption: "One cube per task, with arcs from the day a task was added to the day it was done. A replay builds the board up day by day." }
  - { src: platform-notes/flow.webp, title: "Board, 3D flow", caption: "The same board as a cumulative flow chart: work added, work in progress and work done." }
  - { src: platform-notes/atlas.webp, title: "Atlas", caption: "A brand by environment matrix, with a copy button for the command that switches context and a warning when the current one is production." }
  - { src: platform-notes/status.webp, title: "Status", caption: "Read-only checks: which logins are valid, which repos have unpushed work, which notes hold stale facts." }
  - { src: platform-notes/docs.webp, title: "All docs", caption: "Every note by section, with tag filters and a switch between cards and an index." }
  - { src: platform-notes/runbook.webp, title: "A runbook page", caption: "Sections coloured by role, steps as a flow, an outline that follows the scroll and related notes." }
  - { src: platform-notes/reader.webp, title: "Reader mode", caption: "The same runbook as an e-ink style page: one narrow serif column, flat rules, no motion." }
  - { src: platform-notes/ai-rtk.webp, title: "AI and RTK", caption: "Spend per day by model, cache hit rate and savings, fed by a script that reads my local session logs." }
  - { src: platform-notes/diagrams.webp, title: "Diagrams", caption: "Standalone HTML diagrams with live thumbnails, opened full window." }
  - { src: platform-notes/notes.webp, title: "Sticky notes", caption: "Notes stored one per file, draggable on a desk, numbered by creation." }
  - { src: platform-notes/terminal.webp, title: "Terminal", caption: "Opened with the backtick key on any page, with ls, cat, grep, wc and stats over the notes." }
---
Runbooks, procedures and incident notes as Markdown, rendered by Quartz 5 and extended with custom page modules. It runs entirely in Docker and listens on localhost only.

## What is on it

- **Overview** with a pulse panel, KPI sparklines, a pull-request chart, an activity heatmap and an AI usage section.
- **Board** as an Obsidian Kanban file, with Kanban, Table, Calendar and a WebGL 3D view built from each card's added and completed dates.
- **Reader mode** (an e-ink style page), a backtick terminal with `ls`, `cat`, `grep` and `todo` over the notes, Cmd+K search, reader highlights, and a gallery for standalone diagrams.
- **Insights**: a host script reads local AI session logs and writes the numbers behind the dashboard.
- **Atlas**: a brand by environment matrix of cloud accounts and clusters, built from my local CLI configs, with a copy button that prints the command to switch context and a warning when the current one points at production.
- **Status**: read-only checks of which logins are still valid, which repos have unpushed work and which notes hold facts that have gone stale.
- **Control**: a Control Center style page for Spotify, volume, Focus timers and a breathing orb, through a small service on the Mac.
- **Marks, diagrams and sticky notes**: highlights that survive edits to a note, a gallery of standalone diagrams, and a desk of sticky notes.

## How AI was used

I started on 30 October 2026 with links to two sites I liked, alethia.earth and trionn.com, and one idea: turn the documents I keep in Obsidian into a documentation site with that kind of look. In my second message I gave the assistant free rein, because it was a personal project. Over the next two hours I sent 45 messages and 16 screenshots.

Nearly all of those messages were reviews of what it had built. The menu was too static and crowded. A card opened with no data and everything broken. Text could not be read on a dark background. The tag constellation was too small to make anything out. One screen I called very ugly. I asked for an animated cover with cards for each section, a kanban like the one I use in Obsidian, and a cat mascot, which took several rounds: more anime, playing with a ball of yarn, a mouse that shows up and gets chased. I also noticed that two sticky notes created one after the other showed no order, and asked for sorting by creation date.

Some decisions were not about looks. The documents would live inside the container instead of a local mount, the project went into a local git repository from the start, and I asked for backups. The evening ended when I ran out of budget, at about 71 USD.

On 11 November I moved the notes out of the site into their own repository, because I did not want to risk pushing work information to a personal GitHub account. That repository has no remote, and neither does the site, so the code is not published. I kept extending the site in six more sessions between 24 November and 3 December, and the git history has 25 commits up to 27 December.

## Iterations

Nothing in this project was accepted the first time. It ran in rounds of build, review and correction, and each round was reviewed again before it counted.

**Design.**

- The first evening was reviews from screenshots: the menu, the cards that opened empty, the unreadable text, the tag constellation, the mascot. Each was corrected and looked at again.
- On 1 December I redesigned the board and gave the assistant examples from Behance. The first result ignored them. I told it that it was adding things without design rigor in a product where design is what matters, and asked for a list of changes to approve before it built anything. After that I reviewed each view. The table needed more highlight on each row. The Kanban had been laid out horizontally, which made no sense, so its cards became taller, with tags and options on click.
- On 23 December came another round. Timers should stay as small clocks instead of opening up, Atlas was bland, and I wanted a Control page and a place for diagrams. The commits that followed put the pages on a shared palette and added the e-ink reader, marks and the startup cover.

**Functionality.**

- Features came from using the site, not from a plan. I asked the board to record when a task was created and when it was done, and the 3D view is built from those dates.
- Things that broke in use: the Needs you cards could not be reordered, and I asked to drop a card where I wanted instead of using a move button. It listed pull requests merged long ago when it should show only my open ones and the board tasks. Chart dots vanished in night mode, and one chart used a small share of its space.
- I thought about pulling my Jira tasks into the board and dropped it in favour of a local list view.

**Code quality and QA.**

- There are 36 browser tests in 3 Playwright specs, run in an isolated Docker setup that only reads the running site and writes nothing to it, and unit tests for the two host scripts. They were first committed on 1 December.
- That day a subagent reviewed the architecture and returned four refactor candidates. The main one was in the board: the serializer wrote continuation lines with a tab while the parser required at least two whitespace characters, which could lose text when saving and reloading, and some readers used different rules to tell the Done and WIP lanes apart. I did not track which of the four were carried out.
- In the same session the overview showed `Could not load: Cannot read properties of null`. There is now a regression test for null timers on the overview.
- That evening, after about two hours on the board redesign, the container was down: a stylesheet had a syntax error (`expected end of rule`) and Quartz would not build. I told the assistant it had spent two hours on the task with the container broken, and it was fixed.
- Before the big changes I asked for a commit and a branch, and after a rebuild from main I looked at the running site myself instead of trusting the report.
- The board keeps its last 50 versions, deleted notes go to a trash folder and a daily snapshot is kept, so a bad change can be undone.

**Review on review.** The pattern across all of it: the assistant built, I reviewed in the running site, a test or a second review checked what I could not see, and when a fix broke something else the next round started from that. Nothing counted as done because the assistant said so.

## Media

The clip is a 42 second tour. The startup cover and the 3D replay are real captures of the animations, taken frame by frame, and the other pages are screenshots with a slow zoom.

All of it comes from a second copy of the site running on invented data. The real site holds work tickets, account names and hostnames, and blurring them would have hidden the very thing these images are for, the design. The copy runs on its own ports, with its own API, so it cannot read my board, my notes or my status files. I wrote a vault of 20 notes under three invented brands (Orion, Helix and Nimbus), a board of 24 tasks, sticky notes, three diagrams, and the status and Atlas data. Before anything was captured, a script scanned all of it for real company, account and host names, and I reviewed every screenshot.

The one real thing is the AI usage: the totals, the models and the call counts are mine, with the project and session names replaced. Every frame of the clip carries a DEMO DATA tag, and all the images in the gallery below come from the same invented copy.
