---
title: "eval 2026-12-10 URL 9 — joemighali/atlas-suisse (zero-dep Python atlas, Context)"
type: source
related:
  - sources/eval-2026-12-10-url-03-worldmonitor.md
  - sources/eval-2026-12-10-url-08-poi-atlas.md
  - sources/eval-2026-12-12-r-url-09-atlas-suisse.md
updated: 2026-12-10
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | joemighali/atlas-suisse |
| Source type | URL — GitHub repository. Graded `UNVERIFIED_RETRIEVAL` in the document; resolved by local pre-fetch on 2026-12-10 |
| URL | https://github.com/joemighali/atlas-suisse |
| License | **MIT** — GitHub licence API, confirmed by the README badge |
| Stars / commits / issues | 0 stars. 2.2 MB. Python. Pushed 2026-12-10 |
| Tier | **Context** |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki Batch Resource Evaluation.docx` |
| Retrieved | 2026-12-10 |
| Read status | skimmed (README, API metadata) |

## Narrative

A local interactive map of how Switzerland works: infrastructure, actors, dependencies, and how a news event propagates through them. It reads French, German and Italian Swiss press, places each story on the map, and shows the dependency links that carry a failure, vote or closure into other nodes.

The engineering shape is the interesting part:

- **Pure Python 3.8+, zero dependencies, no API keys.** It runs on `python3 atlas.py --ouvrir` and serves only on `127.0.0.1:8790`.
- **Local-only, five-minute refresh** while the window is open.
- No account, no package install, no cloud.

### Verdict after pre-fetch

**Tier: Context. Harness: NONE.** It is a strong reference for an entity-dependency atlas and for a stdlib-only local server, and it matches the workspace's zero-dependency preference. It has no named product gap: FlavorOrigins is a static Astro atlas built at deploy time, not a live news graph.

The transferable pattern is the dependency ripple model. It could inform an OSINT entity page on infrastructure coupling, but that is a concept note, not a brief.
