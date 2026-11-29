---
title: "Deep Research multi-wiki batch link evaluation — agentic search, CAN bus, inference (2026-11-29)"
type: source
related:
  - concepts/agent-link-evaluation-gates-v1013.md
  - sources/2026-11-26-deep-research-batch-audit.md
  - entities/tools/xerj.md
  - entities/tools/geo-sleuth.md
  - "@image-gen-wiki/entities/tools/video-explainer.md"
  - "@cybersecurity-wiki/concepts/automotive-can-bus-toolchain.md"
  - "@ccc-wiki/concepts/agent-harness-patterns-2026-11.md"
  - "@game-dev-wiki/entities/tools/daisy.md"
updated: 2026-11-29
maturity: draft
read_status: read
---

## Raw Concept

- **Title:** Multi-Wiki Batch Link Evaluation (batch G)
- **Author:** Deep Research run under rubric **v10.14**
- **Type:** vendor-link evaluation report (DOCX)
- **Location:** `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki Batch Link Evaluation.docx`
- **Retrieved:** 2026-11-29
- **Pages:** 20 URLs, no images
- **Read status:** read

Batch theme: local AI inference and agent harnesses, agentic search and OSINT and
video pipelines, automotive CAN-bus reverse engineering, and utility or binary
translation tools.

## Narrative

This is the first batch under **rubric v10.14**. Three URLs earned Extract and none
earned Integrate.

### What changed in v10.14

Two changes matter for how we read the report.

**FlavorOrigins and seo-pulse joined Priority #1** — co-equal with Atto and
Collectibles. That is why a video tool for an atlas is now a graded winner rather than
a Context note.

**The UNAVAILABLE rule was tightened**, and it now matches Gate 0:

> NEVER mark a URL as UNAVAILABLE based on a search-index miss alone ... Only grade
> UNAVAILABLE if direct HTTP navigation returns an explicit 404/410/DNS failure.

This is the fix for the defect we recorded across three consecutive batches — six false
UNAVAILABLE verdicts between 2026-11-17 and 2026-11-26. This batch returned **zero**
UNAVAILABLE verdicts out of twenty. The rule worked.

### Graded outcomes

| Tier | Count | Items |
|------|-------|-------|
| Extract | 3 | `video-explainer`, `xerj`, `geo-sleuth` |
| Watch | 1 | `openset-llm` |
| Context | 12 | `opencode-rune`, `dsh-purge`, `migrate-to-rust`, `can-utils`, `SavvyCAN`, `python-can`, `cantools`, `opendbc`, `openpilot`, `demolab`, `daisy`, `reclaim` |
| Pass | 4 | `nolimitai.app/limits`, `hackllm.biz/jailbreaks`, `g1-acq`, `dream-queue` |

### Phase-0 results

| Item | Licence | Cloud | Gap check | Verdict |
|------|---------|-------|-----------|---------|
| `video-explainer` | MIT [CONFIRMED] | local render | Atlas101 has no video tooling | **survives** |
| `xerj` | Apache-2.0 [CONFIRMED] | local index | atto has no local retrieval index | **survives** |
| `geo-sleuth` | MIT [CONFIRMED] | **partial** — AWS elevation tiles | atto has no photo geolocation | **survives, conditional** |

`geo-sleuth` is the one with a caveat. It reads signage with Apple Vision and RapidOCR
locally and matches skylines against **AWS Terrarium elevation tiles** — a public
terrain fetch. The tile fetch reads public data; it does not send the photograph. That
keeps it inside Atto's local-only rule, but the condition must be stated, not assumed.

### Licence notes

MIT: `video-explainer` (with the bundled Inter font under SIL OFL), `geo-sleuth`,
`SavvyCAN`, `cantools`, `opencode-rune`, `dsh-purge`, `openset-llm`. Apache-2.0:
`xerj`, `migrate-to-rust`, `demolab`.

Three items carry a licence problem and none was graded above Context:

- **`can-utils`** is **GPL-2.0 / LGPL / BSD mixed** — copyleft, so it can never be
  vendored.
- **`python-can`** is **LGPL-3.0-only**.
- **`daisy`** is **PolyForm Noncommercial** — excluded from any revenue project.
- **`opendbc`** and **`openpilot`** show **NOT FOUND**. Absence of a licence is all
  rights reserved, not permissive.

## Snippets

> NEVER mark a URL as UNAVAILABLE based on a search-index miss alone ... Only grade
> UNAVAILABLE if direct HTTP navigation returns an explicit 404/410/DNS failure.
> [Source: Deep Research evaluation rubric v10.14]

> Actionable budget: Enforcing v10.14 Mandatory Gates — uncapped merit-based grading
> with strict anti-bloat discipline, mandatory Workstation Harness Freeze, zero-copyleft
> & local-first gates for Integrate, and 1 Consolidated Project Rollup per affected
> project.
> [Source: Multi-Wiki Batch Link Evaluation.docx, research plan]

## Dead Ends

- **Reading a licence off a mixed-licence repository.** `can-utils` carries GPL-2.0,
  LGPL, and BSD in one tree; the strictest part governs reuse.
- **Assuming an unlicensed repo is permissive.** `opendbc` and `openpilot` carry none.
