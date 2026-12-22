---
title: "eval 2026-12-22 URL 3 — google-gemini/demolab deep-research SKILL.md (Context, HARNESS_EXTRACT)"
type: source
related:
  - concepts/agent-skills-progressive-disclosure.md
  - concepts/agent-skills-taxonomy.md
updated: 2026-12-22
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | google-gemini/demolab/tree/main/skills/deep-research |
| Source type | URL — GitHub repository skill folder. Section "URL 3" inside the batch evaluation document (batch 2026-12-22) |
| URL | https://github.com/google-gemini/demolab/tree/main/skills/deep-research |
| Licence | **Apache-2.0** — confirmed by GitHub API on 2026-12-22; `SKILL.md` frontmatter declares `license: Apache-2.0`. The document also confirmed it in SKILL.md and plugin.json |
| Stars / commits / issues | **8,295 stars** (GitHub API, 2026-12-22); the document's 6.6k (repowise snapshot) is stale. Pushed **2026-12-21**, default branch main, not archived. `skills/deep-research/` contains ONLY `SKILL.md` (no scripts). The document recorded 2026-12-08 commit 482f4ef, 2 contributors; issues NOT FOUND |
| Tier | **Context** |
| Harness verdict | **HARNESS_EXTRACT** |
| Brief action | **MERGE_INTO_HARNESS_ROLLUP** |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Dual-Track Multi-Wiki Asset Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-22 |
| Read status | skimmed |

## Narrative

### What it is

A Markdown Agent Skill (`SKILL.md`) inside Google's experimental `google-gemini/demolab` library (plugin.json v1.2.0). The repo README lists 4 skills; companion skills add Node.js/sharp/Playwright scripts. `deep-research/SKILL.md` itself contains only prompt orchestration rules with no execution scripts. Phase-0 confirms that `skills/deep-research/` contains ONLY `SKILL.md`.

### The five-phase protocol

1. **Orient first** — clarify only if genuinely ambiguous; 1 quick search; narrow lookups use a direct answer or max 2 subagents; broad topics split into 3–5 non-overlapping sub-questions (cap 2–3 on slow/high-thinking models).
2. **Gather in parallel** — concurrent subagents with sequential fallback if unavailable; distinct angle, timeframe, and source scope; hard budget of at most 8–12 web searches or tool steps per worker.
3. **Keep evidence primary** — verify claims against primary sources rather than search results; exact quotes or raw outputs for key numbers; return partial verified findings plus remaining gaps on budget exhaustion instead of looping.
4. **Resolve gaps and avoid straggler stalls** — read findings as they arrive; cancel a stalled worker if most finish; max 1 targeted follow-up pass; fresh verification subagent only for high-stakes or data-heavy reports.
5. **Synthesize** — Simplified Technical English, inline clickable citations, 2-sentence top-line summary, brief Unresolved section for conflicts/missing data; short pointer + key decisions in chat when writing an artifact.

### Phase-0 confirmation — 2026-12-22

The GitHub API shows licence **Apache-2.0**, **8,295 stars**, pushed **2026-12-21**, default branch main, not archived. `skills/deep-research/` contains ONLY `SKILL.md` (no scripts). The `SKILL.md` frontmatter declares `license: Apache-2.0` and its 5-step protocol matches the document. **Phase-0 PASS — HARNESS_EXTRACT stands.** The >90% judge-preference figure is vendor-reported and unverified.

### Verdict reasoning

`deep-research/SKILL.md` clears all four Gate #3 checks for HARNESS_EXTRACT Slot 1 of 2: Apache-2.0 pure Markdown with no execution scripts; concrete token/latency/accuracy leverage via worker step caps and stall cancellation; an established Google Gemini team repo (now 8,295 stars); and a zero-footprint bloat delta when extracted as prompt rules rather than installing the full 4-skill plugin. Companion UI/parallax skills (`gemini-frontend-design`, `nano-banana-parallax`, `research-visuals`) are excluded to avoid bloat. The document notes secondary coverage labels it "16-line", though the SKILL.md instructions span five detailed paragraphs.

- **Harness fit:** token-efficiency.
- **Bloat delta:** zero-footprint (clean-room extraction of the 5-step rule block into the existing local research/eval workflow prompt — NOT installing the full demolab plugin or companion frontend/parallax/visual skills).
- **Bake-off gate:** test the extracted 5-step rule block on 3 multi-source Claude Code eval prompts (e.g. FlavorOrigins GIS license sweep, Collectibles grading-tier comp check, batch repo audit) vs an unguided baseline; confirm lower tool-call count, zero stalled-worker hangs, and fewer unverified secondary claims.
- **Business risk:** avoid the `npx skills add` install path after Image 1; manual extraction avoids registry risk. The repo disclaimer states it is experimental and not an officially supported Google product.

### Open questions

- `[NEEDS VERIFICATION 2026-12-22]` Measure win-rate and cost delta on Claude Opus 5.6 / Sonnet 5.6 rather than relying on Google's Gemini 4 blind eval (>90% judge preference, vendor-reported and unverified). The live star count is now confirmed by Phase-0 (8,295).

## Snippets

Verbatim quotes from URL 3 of the batch document:

> "deep-research/SKILL.md itself contains only prompt orchestration rules with no execution scripts shown14."

> "License: Apache-2.0 (confirmed directly in SKILL.md and plugin.json11)"

> "Google's README reports >90% judge preference across hundreds of blind Gemini 4 evaluations vs. no skill13 — vendor-reported and untested on Claude models."

> "Bloat delta: zero-footprint (clean-room extraction of the 5-step rule block into existing local research/eval workflow prompt — NOT installing the full demolab plugin or companion frontend/parallax/visual skills13)"
