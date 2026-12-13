---
title: "eval 2026-12-13 URL 4 — antoniaci/blackbird (Context, username and email OSINT)"
type: source
related:
  - concepts/tool-evaluation-framework.md
updated: 2026-12-13
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | antoniaci/blackbird |
| Source type | URL — GitHub repository. URL 4 is one section inside the Cemini Multi-Wiki Repo Evaluation (batch 2026-12-13) |
| URL | https://github.com/antoniaci/blackbird |
| Licence | **Not found** in the `antoniaci/blackbird` LICENSE file. LibHunt reports MIT for the upstream `p1ngul1n0/blackbird`. `blackbird.py` references WhatsMyName under a Creative Commons Attribution notice |
| Stars / commits / issues | Not found for `antoniaci/blackbird`. Third-party snapshots of the upstream `p1ngul1n0` repo vary from 3.5k to 10.1k+ over time |
| Tier | **Context** |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Cemini Multi-Wiki Repo Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-13 |
| Read status | skimmed |

## Narrative

A Python OSINT CLI. It searches social-network accounts by username and email, using the WhatsMyName site corpus. An optional AI summary and `--pdf` report export are available.

It is a general recon reference for the OSINT wiki and for authorized recon in the cybersec wiki. It does not advance the Atto workflow. Atto works on historical Italian civil records, not modern social handles. It also does not advance collectibles pricing or grading, FlavorOrigins, or seo-pulse.

Two cautions apply:

1. **Licence.** Confirm the exact SPDX licence of the local LICENSE file before any reuse.
2. **Corpus terms.** Confirm the WhatsMyName Creative Commons variant (CC BY or CC BY-SA-NC). False-positive rates are noted in third-party comparisons. Human verification is required before any automated use.

### Open questions

- `[NEEDS VERIFICATION 2026-12-13]` The exact SPDX licence of `antoniaci/blackbird`, the WhatsMyName CC variant, and the commit freshness are not confirmed.
