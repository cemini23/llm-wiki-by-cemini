---
title: "eval v10.15 URL 2 — Niko1221/Strata (consumer-GPU MoE inference engine)"
type: source
related:
  - concepts/local-abliterated-llm-pentest-stack.md
  - entities/tools/strata.md
updated: 2026-12-06
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Niko1221/Strata |
| Source type | URL — GitHub repository |
| URL | https://github.com/Niko1221/Strata |
| License | MIT for engine code only. Model weights carry separate terms. Qwen3.8-Flash-Next weights use Qwen Community License 1.0, which restricts commercial "Model as a Service" and "AI Work Assistant" use |
| Stars / commits / issues | 53.4k stars, 6.2k forks / last commit on the repo 2026-11-27; v0.2.25 released 2026-12-03 per RepoWise / 66 open issues at an earlier ~10k-star snapshot; live count NOT FOUND |
| Tier | Watch |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki GitHub Repo Evaluation.docx` — a section inside that document, not a separate file |
| Evaluated | 2026-12-06 (eval v10.15) |

## Narrative

### What it is

A Mixture-of-Experts inference engine. The core is C++. A Python CLI and server expose the API. A Rust and TypeScript desktop GUI wraps it.

Strata splits a large MoE model across consumer hardware. It uses 8–24 GB of GPU VRAM plus 32–64 GB of system RAM. It supports NVIDIA, AMD, Intel Arc and Apple Silicon. It exposes OpenAI- and Anthropic-compatible APIs on localhost. Image input is optional.

The eval uses Qwen3.8-Flash-Next, a 125B MoE model, as the example load.

### Why the eval grades it Watch

Three blockers apply. All three must clear before a re-evaluation.

1. **Code health.** A third-party RepoWise analysis scores the repository 5.2/10 ("needs work").
2. **Upgrade churn.** Community reports describe breaking changes across releases. One r/LocalLLaMA post says "Do not upgrade Strata! Tons of breaking changes!"
3. **Model-weight restrictions.** The flagship Qwen3.8-Flash-Next weights use Qwen Community License 1.0. That licence restricts commercial "Model as a Service" and "AI Work Assistant" business use.

The weight restriction is the disqualifying blocker for this lane. The zero-copyleft lane requires a licence that permits commercial use of the full stack. MIT on the engine does not remove the restriction on the weights.

### Revenue and harness lenses

- Revenue hypothesis: reduce RunPod GPU spend for Projects/collectibles, and add local reasoning depth for the local-abliterated-lab. Revenue confidence: low. Timeline: 90 days.
- Revenue claim: the project cites up to 94 tokens/s on a 12 GB GPU with 64 GB RAM. This is CLAIMED and not independently verified.
- Shipped-stack gap beaten: none proven today. Stability is poor, and the project optimises for NVIDIA over Apple Silicon.
- Harness verdict: NONE. A heavy C++/Python/Rust desktop runtime with a 32–64 GB RAM footprint adds bloat. It does not improve agent token efficiency, accuracy or routing.

On macOS Apple Silicon, `jundot/omlx` is a better fit. See @sources/eval-v1015-url-04-mozilla-llamafile.md for the portable-runner alternative, and the runtime table in @concepts/local-abliterated-llm-pentest-stack.md.

### Relation to the earlier K284 decision

This wiki already holds an entity page for Strata at @entities/tools/strata.md. That page records a K284 CONDITIONAL-GO. The v10.15 eval revises the tier to Watch. The revision does not reverse the licence finding on the engine. It records that the weights do not pass the zero-copyleft lane, and that code health and upgrade churn are not yet stable.

### Implementation notes

- Licence and local-first gate: PASS_PERMISSIVE for the engine (MIT). The gate does not pass for the bundled weights. Verify each model-weight licence before any commercial product use.
- Business risk: breaking changes between releases. Qwen Community License 1.0 restricts commercial model-serving use.
- [NEEDS VERIFICATION 2026-12-06]: independent Apple Silicon throughput and VLM accuracy benchmark against RunPod Qwen2.5-VL on card images. Current open issue count.

### Routing

Cross-wiki routing: Cybersec wiki primary; CCC wiki and Image-gen wiki secondary. Active project routing: local-abliterated-lab. Brief action: WIKI_ONLY_NO_BRIEF.

## Snippets

> "Splits large Mixture-of-Experts models (e.g., Qwen3.8-Flash-Next 125B MoE) across consumer GPUs (8–24 GB VRAM) and 32–64 GB system RAM" [Source: eval v10.15 URL 2, retrieved 2026-12-06]

> "Grade Watch on Product and NONE on Harness (no brief staged; re-evaluate only if we add a dedicated Linux/NVIDIA local inference box)." [Source: eval v10.15 URL 2, retrieved 2026-12-06]
