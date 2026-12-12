---
title: "eval 2026-12-12 second batch URL 4 — elastic/elasticsearch (Pass)"
type: source
related:
  - sources/eval-2026-12-10-url-04-elasticsearch.md
  - sources/eval-2026-12-12-r-url-13-tiktoken.md
updated: 2026-12-12
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | elastic/elasticsearch |
| Source type | URL — GitHub repository. Section "URL 4" inside the batch evaluation document (second batch, 2026-12-12) |
| URL | https://github.com/elastic/elasticsearch |
| License | Triple-licensed: **AGPL-3.0, SSPL, or Elastic License 2.0** |
| Stars / commits / issues | 78,981 stars. Latest release v9.5.7 on 2026-11-23 |
| Tier | **Pass** |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki Batch Resource Evaluation.docx` — this item is one section inside that file |
| Retrieved | 2026-12-12 |
| Read status | skimmed |

## Narrative

A distributed search, analytics and vector engine in Java. It is mature and well maintained, and it is the wrong shape for this workstation.

Two blockers, either one sufficient:

- **Licence.** All three options are copyleft or source-available. None is permissive.
- **Weight.** A JVM cluster is multi-gigabyte overhead against a lean stack of SQLite, static Astro, stdlib Python and Markdown.

No shipped stack has a search gap that Elasticsearch would fill. The local Markdown wiki is searched with text tools, and that is cheaper.

## Dead Ends

- Standing full-text cluster for a solo workstation. The operational cost exceeds the retrieval benefit at this corpus size.
