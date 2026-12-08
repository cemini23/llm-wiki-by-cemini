---
title: "eval 2026-12-08 URL 7 — Sagbot-Apps/sagbot (Pass, no licence)"
type: source
related:
  - concepts/generative-engine-optimization.md
updated: 2026-12-08
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | Sagbot-Apps/sagbot |
| Source type | URL — GitHub repository, evaluated in the Multi-Wiki 20-URL Dual-Track Evaluation (batch 2026-12-08) |
| URL | https://github.com/Sagbot-Apps/sagbot |
| License | **none.** The GitHub API licence field is empty on 2026-12-08. No licence file is detected. This defaults to all rights reserved |
| Stars / commits / issues | 0 stars. Created 2026-10-28. Size 181 KB. No primary language detected |
| Tier | **Pass** |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki 20-URL Dual-Track Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-08 |
| Read status | skimmed (evaluation document plus GitHub API metadata) |

## Narrative

### What the directory claims

The third-party directory `agent2all.com` lists the project as a "Free AI-readiness checker: 45 checks, Agent-ready and Answer-ready". It also lists 0 stars, 0 forks, and a **45/100 trust score**.

Tag both claims as third-party. `agent2all.com` computes the trust score. It is not a GitHub or an OpenSSF measure. `[NEEDS VERIFICATION 2026-12-08]` The 45-check count is unverified. The evaluation did not read the rubric.

### The licence finding

GitHub reports **no licence at all**. The API licence field is empty and no licence file is detected. Under default copyright, the code is all rights reserved. No copy, no port, no vendor.

For a repository with no licence, the only safe actions are to read it and to describe it. Extraction is not available.

### Why Pass

- **No licence.** The default is all rights reserved. This alone closes the tier.
- **No adoption signal.** 0 stars, 0 forks, no detected language, 181 KB.
- **No gap beaten.** `Projects/Atlas101` enforces build-time Zod depth gates, FAQPage schema, and Markdown twins. `Projects/seo-pulse` covers live AI citation tracking through the URL 2 Extract. A 45-check AI-readiness list adds nothing over the `openaeo` crawlability checks already targeted for seo-pulse.
- **Maturity risk.** A zero-star repository with no licence has a high abandonment risk.

### Watch condition

Re-check only if the project gains traction **and** adds a licence. Do not read the 45 checks before the licence appears.

### Open questions

- `[NEEDS VERIFICATION 2026-12-08]` Confirm the licence status at source. A missing GitHub detection can hide a licence file with an unusual name.
- `[NEEDS VERIFICATION 2026-12-08]` Treat the 45/100 trust score as a site-specific opinion, not a security measure.

See `@concepts/generative-engine-optimization.md` for the subject area.
