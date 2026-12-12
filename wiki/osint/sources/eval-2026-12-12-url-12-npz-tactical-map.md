---
title: "eval 2026-12-12 URL 12 — volobuevaleksand7-hue/npz-tactical-map (refinery strike map, Context)"
type: source
related:
  - sources/eval-2026-12-12-url-11-meshcore-map.md
updated: 2026-12-12
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | volobuevaleksand7-hue/npz-tactical-map |
| Source type | URL — GitHub repository. Graded `UNVERIFIED_RETRIEVAL` in the document; resolved by Phase-0 on 2026-12-12 |
| URL | https://github.com/volobuevaleksand7-hue/npz-tactical-map |
| License | **No licence file.** All rights reserved by default. The live site renders © OpenStreetMap tiles under the ODbL |
| Stars / commits / issues | 0 stars. Created 2026-07-07. The document recorded stars, commits and issues as NOT FOUND |
| Tier | **Context** — corrected from `UNVERIFIED_RETRIEVAL` |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Cemini Multi-Wiki Batch Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-12 |
| Read status | skimmed (evaluation document plus GitHub API metadata) |

## Narrative

An interactive OSINT map of Russian refineries. It is a Russian-language dashboard that
tracks strikes and capacity outages across Russian oil refineries. The description on the
repository reads "Interactive OSINT map of Russian refineries".

It renders with Leaflet over OpenStreetMap tiles. It reads `data/` JSON files directly
from GitHub raw. The document reports that automated news-gathering agents update the
JSON, and that a coordinator validates each file and rolls back a corrupt one.

### Phase-0 correction — 2026-12-12

The document could not reach the repository through GitHub, so it graded the item
`UNVERIFIED_RETRIEVAL` and asked for a local `gh repo view` check.

The repository resolves. The GitHub API returns 0 stars, created 2026-07-07, and no
licence file. The project is real, and the retrieval failure was temporary.

### Why Context and not higher

- **Licence.** No licence file means all rights reserved. The code cannot be reused or
  vendored. The OpenStreetMap basemap is ODbL, which the shipped atlas stack bans.
- **Weight and scope.** Leaflet over raster OSM tiles is the opposite of the shipped
  vector stack.
- **One transferrable idea.** The agent-plus-coordinator pattern is worth a look: agents
  write JSON, a coordinator validates it, and a corrupt file rolls back. That pattern fits
  a scheduled alert pipeline. The source code was not read, so the pattern stays a claim,
  not a verified method.

Do not clone the code. Treat the dashboard as a finding aid, and verify every claim
against a primary source.

### Open questions

- `[NEEDS VERIFICATION 2026-12-12]` The validation and rollback behaviour rests on the
  live `/sources` page. The repository source code was not read.
