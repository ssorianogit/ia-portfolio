---
title: Platform Notes
summary: "A personal docs site with a kanban board, 3D task timeline, terminal, reader mode and an AI usage dashboard."
track: makers
type: site
stack: [Quartz 5, TypeScript, Docker, three.js, Node]
year: 2026
---
Runbooks, procedures and incident notes as Markdown, rendered by Quartz 5 and extended with custom page modules. It runs entirely in Docker and listens on localhost only.

## What is on it

- **Overview** with a pulse panel, KPI sparklines, a pull-request chart, an activity heatmap and an AI usage section.
- **Board** as an Obsidian Kanban file, with Kanban, Table, Calendar and a WebGL 3D view built from each card's added and completed dates.
- **Reader mode** (an e-ink style page), a backtick terminal with `ls`, `cat`, `grep` and `todo` over the notes, Cmd+K search, reader highlights, and a gallery for standalone diagrams.
- **Insights**: a host script reads local AI session logs and writes the numbers behind the dashboard.

## How AI was used

_To fill in: which modules were built with AI, which parts you designed yourself._

## Media

_To capture: the startup cover, the 3D board, the terminal._
