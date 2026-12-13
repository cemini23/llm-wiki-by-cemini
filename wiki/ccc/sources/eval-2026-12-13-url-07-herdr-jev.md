---
title: "eval 2026-12-13 URL 7 — flaviomartil/herdr-jev (resolved, Context, HARNESS_WATCH)"
type: source
related:
  - concepts/agent-toolkit-routing-research-backlog.md
updated: 2026-12-13
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | flaviomartil/herdr-jev |
| Source type | URL — GitHub repository. URL 7 is one section inside the Cemini Multi-Wiki Repo Evaluation (batch 2026-12-13). Graded `UNVERIFIED_RETRIEVAL` in the document; resolved by the GitHub API on 2026-12-13 |
| URL | https://github.com/flaviomartil/herdr-jev |
| Licence | **MIT** confirmed through the GitHub API on 2026-12-13 |
| Stars / commits / issues | **271 stars**. Created 2026-09-18. TypeScript. Last push reported by the evaluation as unavailable; the API confirmed the repository and its metadata |
| Tier | **Context** |
| Harness verdict | **HARNESS_WATCH** |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Cemini Multi-Wiki Repo Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-13 |
| Read status | skimmed (evaluation document, plus Phase-0 API confirmation) |

## Narrative

A TypeScript plugin, with `src/triage/client.ts` and `docs/architecture.html`. The description reads "Jev-driven multi-model triage and Triad orchestration plugin for Herdr and AI-Harness". It routes and triages work across multiple models with TypeSafe JEV, inside the Herdr terminal and harness.

That overlaps our shipped workstation harness: TypeSafe JEV plus OpenRouter routing and `/route`.

### Original verdict and resolution

The evaluation document graded the item **UNVERIFIED_RETRIEVAL** with `RETRY_LOCAL_PREFETCH`. The direct fetch failed without an HTTP 404, 410 or DNS error. The primary README, source tree and LICENSE could not be inspected. Two other repositories with the same name, `murat-saglam/herdr-jev` and `muthuishere/herdr-jev`, were excluded as different slugs.

Phase-0 on 2026-12-13 resolves it. The GitHub API returns `flaviomartil/herdr-jev`: **MIT**, **271 stars**, created **2026-09-18**, TypeScript, and the "Jev-driven multi-model triage and Triad orchestration" description. It is real and reasonably mature. It is materially more substantial than a 0-star retry item usually turns out to be.

### The v10.16 rule

A retrieval failure is not a finding about the repository. The original grade recorded the failure of the fetch, not a defect in the project. The retry shows a real, nine-month-old, MIT repository with 271 stars.

### Why HARNESS_WATCH

The grade stays at HARNESS_WATCH, for new reasons. The licence and maturity now pass. Two questions remain open:

1. Whether the routing logic extracts without a hard Herdr terminal or multiplexer dependency.
2. Whether terminal and agent transcripts leave the machine for a cloud JEV classifier, and how secrets are redacted before those calls.

Do not adopt before the source is read and the JEV data-flow boundaries are confirmed.

### Open questions

- `[NEEDS VERIFICATION 2026-12-13]` The secret-redaction posture and the JEV API data-flow boundaries are unconfirmed. The README and `src/triage/client.ts` were not read at source.
