---
title: "eval 2026-12-22 URL 9 — benchflow-ai/awesome-evals (Context, HARNESS_WATCH)"
type: source
related:
  - concepts/eval-integrity-minimum-standards.md
updated: 2026-12-22
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | benchflow-ai/awesome-evals |
| Source type | URL — GitHub repository. Section "URL 9" inside the batch evaluation document (batch 2026-12-22) |
| URL | https://github.com/benchflow-ai/awesome-evals |
| Licence | CC0-1.0 (cited in the June 2026 vendored mirror referencing upstream LICENSE; the BenchFlow org page omits the license token). Verify the live LICENSE before extracting |
| Stars / commits / issues | 1,388 stars, 216 forks (org snapshot); ~early Dec 2026 ("Updated 2 weeks ago"); 2 open issues. PR count discrepancy: tab shows 81 in `/issues` view vs 109 in `/pulls` view |
| Tier | **Context** |
| Harness verdict | **HARNESS_WATCH** |
| Brief action | **WIKI_ONLY_NO_BRIEF** |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Dual-Track Multi-Wiki Asset Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-22 |
| Read status | skimmed |

## Narrative

### What it is — [TENTATIVE], not re-verified on 2026-12-22

A curated, annotated Markdown library of AI agent evaluation resources maintained by BenchFlow (xdotli / Xiangyi): "540+ curated links · 143 deep reading notes" across 10 themes (eval-as-RL-env, model/harness/skill decomposition, observability, eval infra, benchmark integrity, verifiers/LLM-as-judge, and adversarial safety including AgentDojo, AgentHarm, CaMeL, PyRIT, and OWASP agentic top-10). An earlier June 25, 2026 vendored mirror reports 443+ links, 146 notes, `PATTERNS.md` (10 runnable eval patterns: human-aligned LLM-as-judge, pass@k/pass^k, code-based assertions, open→axial coding error analysis, trajectory eval, CI gating, contamination resistance), `SCAN.md`, and `.github/workflows/eval-scan.yml`. Direct `PATTERNS.md` body content was not retrieved.

### Verdict reasoning

`awesome-evals` is an actively maintained, CC0-cited reference library. It is distinct from sibling repos `benchflow-ai/benchflow` (Apache-2.0, 383 stars) and `skillsbench` (Apache-2.0, 1,980 stars). Because it is a reading catalog rather than an executable linter and the `PATTERNS.md` body text was not retrieved, it routes as Context (wiki-only) and `HARNESS_WATCH` pending a direct read of `PATTERNS.md` and `LICENSE`.

- **Harness fit:** qa-lint.
- **Leverage claim:** `PATTERNS.md` could standardize lightweight deterministic evals across repos, though awesome-evals itself is a curated index rather than an executable tool.
- **Bloat delta:** zero-footprint if referencing 1–2 patterns only. Do NOT install the sibling `benchflow-ai/benchflow` Docker/UV runner without a separate eval.
- **Bake-off gate:** fetch `PATTERNS.md` and `LICENSE` directly via local git clone or API. Check whether any single Python assertion or axial-coding template beats existing test harnesses before staging an extraction.
- **Business risk:** avoid drifting into eval-runner bloat (do not install the sibling Docker-based benchflow CLI unless justified separately).

### Open questions

- `[NEEDS VERIFICATION 2026-12-22]` Live LICENSE SPDX; current `PATTERNS.md` contents; PR count discrepancy (81 vs 109).

## Snippets

Verbatim quotes from URL 9 of the batch document:

> "Curated, annotated Markdown library of AI agent evaluation resources maintained by BenchFlow (xdotli / Xiangyi): "540+ curated links · 143 deep reading notes" across 10 themes"

> "awesome-evals is an actively maintained, CC0-cited reference library (1,388 stars34), distinct from sibling repos benchflow-ai/benchflow (Apache-2.0, 383 stars) and skillsbench (Apache-2.0, 1,980 stars)36."

> "Because it is a reading catalog rather than an executable linter and PATTERNS.md body text was not retrieved35, it routes as Context (wiki-only) and HARNESS_WATCH pending a direct read of PATTERNS.md and LICENSE."

> "PASS_PERMISSIVE (CC0-1.0 per June 2026 vendored mirror34; verify live LICENSE file)"
