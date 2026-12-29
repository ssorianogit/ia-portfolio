---
title: Infrastructure readiness reports as AI skills
summary: "A family of read-only skills that collect live data from a service, score each topic and publish a report."
track: work
type: skill
stack: [Agent skills, Python, Cloud APIs, Confluence]
year: 2026
---
One pattern repeated for several infrastructure components: a skill collects live data with read-only credentials, computes a status per topic, projects a growth scenario, and renders a report in a fixed structure that can be published to a wiki.

Product names, cluster names and findings are intentionally left out of this page.

## Design rules that carry over

- Read-only by default. Anything that modifies a resource shows the exact command and waits for approval.
- The report states its inputs and the command that produced each number.
- One skill per component, one shared report structure.

## How AI was used

_To fill in._
