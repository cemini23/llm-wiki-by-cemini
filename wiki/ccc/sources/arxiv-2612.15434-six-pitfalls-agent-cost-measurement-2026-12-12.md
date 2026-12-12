---
title: Six pitfalls in measuring the cost of coding agents (2026-12-12)
type: source
tags: [source, arxiv, agent-cost, measurement, harness, ccc-primary]
keywords: [code-mode, prompt-cache, cost-of-pass, pre-registration, gateway-metering]
related:
  - "@game-dev-wiki/concepts/agent-harness-castle-project.md"
read_status: read
source_type: arxiv-paper
source_url: https://arxiv.org/abs/2612.15434
maturity: draft
updated: 2026-12-12
---

## Raw Concept

**arXiv:2612.15434** — A cross-provider study of agent cost measurement. Max Reischl and Alexander Feurer, independent researchers, Vienna. Submitted 9 December 2026. Category cs.SE.

Location: `research to be indexed/game-dev/arxiv-2612.15434-six-pitfalls-in-measuring-the-cost-of-coding-age.pdf`.

**Home wiki: CCC.** The paper is measurement methodology for coding agents. It has no game-development content. This page exists to inventory the source and to record the transferable rule. The full treatment belongs in @ccc-wiki.

## Narrative

### What the study did [CONFIRMED]

The authors compared code mode, where an agent writes a program that calls its tools, against native tool calling. The matrix covered six models from five providers, four other open-source harnesses, two task suites and 8,520 planned cells. A gateway between harness and provider recorded each provider's own usage block, including the cache split. The protocol was pre-registered, with 23 documented amendments.

### The six pitfalls [CONFIRMED]

| # | Pitfall | Quantified effect |
|---|---------|-------------------|
| 1 | Token volume is not cost | Pricing without cache accounting reverses the point-estimate sign for 3 of 6 models |
| 2 | Cache configuration is part of the treatment | Moving the cache breakpoint made the same matrix 3.4 times cheaper |
| 3 | Accounting can be missing | 128.1M input tokens arrived without a cache split on one compatibility endpoint |
| 4 | Execution order carries cost | One configuration varied 1.75–3.82-fold by slot; significant in 1 of 9 re-run rows |
| 5 | Cost without quality misleads | A mode looked 54% dearer per task but 101% dearer per solved task, because it solved fewer |
| 6 | One suite is not enough | Two interleaved collections of identical requests differed by −5.3%; half-width 11.6% at 31 tasks; the pre-registered replication failed |

### The result on code mode [CONFIRMED]

On the second suite, code mode saved −21.8% per task for DeepSeek and −16.6% for gpt-6-luna. A counterbalanced re-run reproduced the saving (−16.8% and −19.0%). On batch 1 the saving does not appear, and on Claude Haiku 4.5 code mode is dearer and less reliable.

### Why game-dev keeps a copy [TENTATIVE]

This wiki records cost claims on harness pages, for example @entities/tools/gamedevbench.md and the castle harness. The pitfall list is a check for any such number:

1. Meter the real bill. Do not multiply tokens by a list price.
2. Name the cache setting. It changes the result.
3. Report cost per solved task, not per task.
4. Re-run in a different order.
5. Use more than one task suite.

The rule for this wiki: a cost number without a metered source and a quality column stays `[TENTATIVE]`.

### Cross-wiki

- Primary: @ccc-wiki. The gateway, logs and analysis code are released with the paper.
- Cost-per-scene precedent in a 3D harness: @sources/arxiv-2612.15487-aha-3d-real2sim-blender-harness-2026-12-12.md.

## Snippets

```
"Token volume is not cost: pricing tokens without cache accounting reverses the point-estimate sign of the code-mode effect for three of six models."
"Cost without quality misleads."
"We give a checklist for cost measurement and release the gateway, logs and analysis code."
```

## Dead Ends

- No game-dev content. The paper does not test a game, an engine or a game harness.
- Not distributed from this wiki. Route to CCC.
