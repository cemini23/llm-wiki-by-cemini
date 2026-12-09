---
title: "eval 2026-12-08 URL 17 — AshuaiStudio/DesignFirst-Pro (design/CAD skill pack, non-commercial licence, Pass)"
type: source
related:
  - concepts/agent-harness-tooling-2026-11.md
  - "@seo-wiki/sources/eval-2026-12-08-url-04-vantage.md"
updated: 2026-12-08
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | AshuaiStudio/DesignFirst-Pro |
| Source type | URL — GitHub repository, evaluated in the Multi-Wiki 20-URL Dual-Track Evaluation (batch 2026-12-08) |
| URL | https://github.com/AshuaiStudio/DesignFirst-Pro |
| License | **Custom non-commercial licence** — `LICENSE` read at source on 2026-12-08. Personal study and non-commercial use only; commercial use needs written permission. GitHub shows NOASSERTION |
| Stars / commits / issues | 36 stars. Created 2026-12-07. Size 2.9 MB. Language Python. Pushed 2026-12-07 |
| Tier | **Pass** — licence and Gate #3 both block adoption |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki 20-URL Dual-Track Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-08 |
| Read status | skimmed (evaluation document plus GitHub API metadata; repository contents not read) |

## Narrative

### What the evaluation recorded

The document found zero GitHub search results and no direct repository data. Web queries for "AshuaiStudio" returned only unrelated YouTube Shorts channels. It graded Pass and added a verification request.

### The correction — 2026-12-08

The repository exists and is public. The GitHub API returns:

| Field | Value |
|---|---|
| `license.spdx_id` | NOASSERTION |
| `stargazers_count` | 23 |
| `created_at` | 2026-12-07 |
| `size` | 3.0 MB |
| `language` | Python |

23 stars in one day is a real signal. 3.0 MB is a real code base. The evaluation's "no repository exists" finding is void.

### Why Pass held before the read (superseded below)

The reason changes. Three facts blocked adoption at that point:

1. **NOASSERTION licence.** The scanner found a licence file it cannot classify. Until the file is read, the default is all rights reserved. No copy, no port.
2. **The purpose is unread.** The name suggests a design-first workflow tool. The method, the entry point, and the dependency tree are unverified. `[NEEDS VERIFICATION 2026-12-08]`
3. **The Gate #3 exclusion.** The evaluation states that generic UI and design-style prompt packs are excluded from harness adoption. If the project is a design-style pack, the exclusion applies. If it is something else, the exclusion does not apply. The contents decide.

None of the three is "inaccessible". Two of the three are checks that a 15-minute read can settle.

### What the repository actually is — read at source, 2026-12-08

| Field | Finding |
|---|---|
| Shape | An AI **skill pack**, not a standalone application. Root holds `skills/`, `docs/`, `project-template/` and `showcase/` |
| Skill entry | `skills/designfirst-pro/SKILL.md`, with `cad/`, `knowledge_base/`, `references/` and `examples/` |
| Executable part | A Python CAD engine in `skills/designfirst-pro/cad/`. Dependencies: `ezdxf`, `shapely`, `fonttools`, `pypdf`, `pymupdf`, `python-docx`, plus optional `pywin32` on Windows |
| Purpose | Engineering space planning and automatic CAD drawing. Turns a client brief and a base plan into a preliminary design memo, a confirmation checklist, and editable `.dxf` / `.dwg` / vector `.pdf` output |
| Target agents | Claude Code, Codex, Cursor, Antigravity, Cline, WorkBuddy |
| Licence | Custom **non-commercial** licence. Personal study and non-commercial exchange are allowed; resale, paid products, SaaS and paid plugins are prohibited without written permission |

### Verdict — replacement

**Tier: Pass. Harness verdict: NONE. The Pass now rests on two confirmed facts, not on inaccessibility.**

1. **The licence blocks every adoption path.** It is not permissive, not open source in the OSI sense, and it forbids commercial integration without written permission. A zero-copyleft workspace does not install it and does not extract from it into a product.
2. **Gate #3 excludes it on purpose.** It is a design-domain skill pack: a SOP plus a CAD drawing engine for architecture and interior planning. It is not a cross-project workflow or routing mechanism. The one executable part is domain-specific drawing automation, which no active project needs.

It is executable tooling, not a UI style pack — but that distinction does not rescue it. It fails the licence gate first, and the Gate #3 fit test second.

If the licence ever changes to a permissive one, re-check only the CAD side: `ezdxf` and `shapely` are permissively licensed, and the drawing engine could serve the 3D-printing or FlavorOrigins map-print lanes. That is a Watch condition, not a current action.

The shared retrieval-failure mode links the corrected items: `@seo-wiki/sources/eval-2026-12-08-url-04-vantage.md` and `@seo-wiki/sources/eval-2026-12-08-url-06-ai-visibility-audit-geo.md`.

### Open questions

- `[OPEN QUESTION 2026-12-08]` Does 36 stars on day one indicate a launch post or a trend? Re-check in two weeks.
- `[OPEN QUESTION 2026-12-08]` If the licence became Apache-2.0, would the CAD engine alone justify a clean-room extract for map or print work? Not now.
