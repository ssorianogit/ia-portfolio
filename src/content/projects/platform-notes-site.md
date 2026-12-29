---
title: Platform Notes
summary: "A personal docs site with a kanban board, 3D task timeline, terminal, reader mode and an AI usage dashboard."
track: makers
type: site
stack: [Quartz 5, TypeScript, Docker, three.js, Node]
year: 2026
draft: false
cover: platform-notes/cover.webp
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

All of these are real screenshots of the running site, cropped. I left out the startup cover, the board, Atlas, Status and the diagrams, because they show work tickets, account names and hostnames.

The 3D view of the board: one cube per task, with arcs from the day a task was added to the day it was done.

![The 3D skyline view of the board](/media/platform-notes/skyline.webp)

The same board as a cumulative flow chart.

![The 3D flow view of the board](/media/platform-notes/flow.webp)

The four KPI tiles of the overview, with their 12 week sparklines.

![The overview KPI tiles](/media/platform-notes/kpis.webp)

The AI and RTK page, fed by a script that reads my local session logs.

![The AI and RTK dashboard](/media/platform-notes/ai-rtk.webp)

The terminal, opened with the backtick key, running over the notes.

![The terminal over the notes](/media/platform-notes/terminal.webp)

Reader mode on the Nocth note.

![Reader mode on a note](/media/platform-notes/reader.webp)
