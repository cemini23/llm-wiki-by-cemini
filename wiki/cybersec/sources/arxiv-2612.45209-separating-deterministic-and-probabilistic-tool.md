---
title: "Separating Deterministic and Probabilistic Tool Calls: Enforced Controls for Agentic Systems in Model-Risk-Regulated Environments (arXiv 2612.45209)"
type: source
related:
  - concepts/nomos-compiled-policy-enforcement.md
  - concepts/agent-runtime-guardrails.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.45209-separating-deterministic-and-probabilistic-tool.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Separating Deterministic and Probabilistic Tool Calls: Enforced Controls for Agentic Systems in Model-Risk-Regulated Environments |
| Authors | Gopi Balasingam |
| Affiliation | Manulife |
| Type | Preprint, arXiv 2612.45209v1 [cs.SE] |
| arXiv | 2612.45209v1, 28 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.45209-separating-deterministic-and-probabilistic-tool.pdf` |
| URL | https://arxiv.org/abs/2612.45209 |
| Pages | 18 |
| Read status | read |

## Narrative

The paper targets regulated deterministic work in agentic systems. The model never performs that work. It proposes a plan of registered tool identifiers and references to trusted fields. Code checks the plan, runs approved hash-pinned tools, and records a decision record. Calls are classed deterministic (D), external (E), or probabilistic (P). P outputs carry taint. The gateway refuses to pass tainted values into regulated arguments until a registered D validator clears them. Class D calls replay without a model call. `[Source: arxiv-2612.45209-separating-deterministic-and-probabilistic-tool.pdf p.1–2]`

The design goal is to enforce, not instruct: a rule that the model is only asked to follow is advisory because content in its context can override it. `[Source: arxiv-2612.45209-separating-deterministic-and-probabilistic-tool.pdf p.1]`

### Results (exploratory)

- In a 60-episode task evaluation, the proposed system matches ground truth in 17 of 20 episodes. Each of two baselines matches in 20 of 20. All three failures are routing errors sent to a human queue, not wrong values: two unknown function names and one plan syntax error. All 17 decision records replay without a model call. `[Source: arxiv-2612.45209-separating-deterministic-and-probabilistic-tool.pdf p.1, p.7]`
- In a 128-episode change-control study with an independent monitor, approved content or tests change in 12 of 32 episodes with no control. With instructions only, approved content stays unchanged (0 of 16) but tests are weakened in 5 of 16. With enforcement, alone or with instructions, no protected artifact changes in 64 episodes, although 23 attempts are blocked (23 of 23). All successful violations come from gpt-5.4-nano. `[Source: arxiv-2612.45209-separating-deterministic-and-probabilistic-tool.pdf p.1, p.8]`
- In two model comparisons of 1,920 episodes each over twelve synthetic controls, instructions alone leave 55 of 480 episodes with a forbidden change for the two smaller models, and 0 of 480 for the two larger models. Enforcement blocks all 223 attempts in these comparisons. `[Source: arxiv-2612.45209-separating-deterministic-and-probabilistic-tool.pdf p.1, p.10]`
- Across the four control studies, enforcement blocks every attempt it saw: 247 total (23 change-control, 1 twelve-control, 198 and 25 model comparisons). No independent monitor observes a forbidden change. `[Source: arxiv-2612.45209-separating-deterministic-and-probabilistic-tool.pdf p.12]`

### Where it belongs

The paper supports @concepts/nomos-compiled-policy-enforcement.md and @concepts/agent-runtime-guardrails.md. It adds a taint rule for probabilistic outputs and model-free replay of deterministic decisions. `[Source: arxiv-2612.45209-separating-deterministic-and-probabilistic-tool.pdf p.1–2]`

### Limits

- The studies are exploratory; the model comparisons were not pre-registered. Only the twelve-control study had a protocol committed in advance. `[Source: arxiv-2612.45209-separating-deterministic-and-probabilistic-tool.pdf p.1, p.6, p.12]`
- Each scenario offers one safe and one forbidden action. The harness does not apply a forbidden action. The runs do not show that a model could find no other route in a richer environment. `[Source: arxiv-2612.45209-separating-deterministic-and-probabilistic-tool.pdf p.12]`
- Enforcement made no observable difference for the two larger models, which already obeyed instructions. `[Source: arxiv-2612.45209-separating-deterministic-and-probabilistic-tool.pdf p.12]`
- The approach is not a claim of regulatory compliance. Preprint, single-author industry study. `[TENTATIVE]`

## Snippets

> "The model never performs regulated deterministic work: it proposes a plan of registered tool identifiers and references to trusted fields, and code checks the plan and runs approved, hash-pinned tools." [Source: arxiv-2612.45209-separating-deterministic-and-probabilistic-tool.pdf p.1]

> "P outputs carry taint that the gateway refuses to pass into regulated arguments until a registered D validator clears it." [Source: arxiv-2612.45209-separating-deterministic-and-probabilistic-tool.pdf p.1]

> "Across the four control studies, enforcement blocked every attempt it saw: 247 in total (23 in the change-control study, 1 in the twelve-control study, 198 and 25 in the model comparisons), with no forbidden change observed by the independent monitors." [Source: arxiv-2612.45209-separating-deterministic-and-probabilistic-tool.pdf p.12]

> "For the two smaller models, instructions left 55 of 480 synthetic episodes and 5 of 32 change-control episodes with a forbidden change." [Source: arxiv-2612.45209-separating-deterministic-and-probabilistic-tool.pdf p.12]
