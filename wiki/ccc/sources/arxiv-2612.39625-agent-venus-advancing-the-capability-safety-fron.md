---
title: "Agent-Venus: Advancing the Capability-Safety Frontier in Efficient Agentic Intelligence (arXiv 2612.39625)"
type: source
related:
  - concepts/harness-policy-co-evolution-safety.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.39625-agent-venus-advancing-the-capability-safety-fron.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Agent-Venus: Advancing the Capability-Safety Frontier in Efficient Agentic Intelligence |
| Authors | Venus Team, Ant Group |
| Affiliation | Ant Group |
| Type | Preprint, arXiv:2612.39625v1 [cs.AI] |
| arXiv | 2612.39625, 23 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.39625-agent-venus-advancing-the-capability-safety-fron.pdf` |
| URL | https://arxiv.org/abs/2612.39625 |
| Pages | 34 |
| Read status | read |

## Narrative

### What the paper is

Agent-Venus is a family of intrinsically safe Mixture-of-Experts agents: 125B total / 6B active (125BA6B) and 35B total / 3B active (35BA3B) [p.1]. It pairs capability training with paired execution safety across four domains: tool use and skills, terminal and files, browser and search, computer use [p.2].

### Method

- **Tri-engine recursive self-improvement.** A controller uses recurring failures and costly successes to co-evolve an Environment Engine, a Harness Engine, and a Curation Engine [p.2].
- **Shared-environment safety.** Counterfactual controls vary intent, evidence, and permission under one safety taxonomy on the same executable environments [p.1].
- **Three-stage post-training.** Mid-training with early safety exposure (up to 2B tokens per domain), SFT with turn-level loss masking (up to 1B tokens per domain), then safety annealing at a 1:15 safety-to-replay token ratio [p.3].
- **Stack.** 256K-context multimodal training on domestic accelerators [p.1].

### Key results (author-reported)

- 125BA6B outperforms all evaluated baselines on 18 of 20 capability benchmarks, at 68.2 mean score vs 64.7 for 552B DeepSeek-V4.1-Flash and 61.3 for 320B GLM-5.3-Flash [p.2, p.23].
- 35BA3B reaches 64.3 mean, 7.0 pp above its Qwen4-35B-A3B backbone and 0.4 pt below DeepSeek-V4.1-Flash [p.23].
- Token cuts in 12 of 16 matched-harness benchmarks for 125BA6B (up to 61.7%) and 11 of 16 for 35BA3B [p.1].
- Agentic behavioral safety aggregate: 85.6 (125B) and 81.6 (35B) vs 80.5 for the best baseline [p.23].
- AA Safety Index v1 (locally reproduced): 77.9 and 75.8, gains of +17.0 and +15.5 over their backbones [p.1].

### Why it matters and where it belongs

This is a ccc source for @concepts/harness-policy-co-evolution-safety.md. It is a model-vendor report: the useful part is the paired counterfactual safety construction on the same harness environments, plus loss masking that keeps recovery signals in context.

### Limits

Results are vendor-reported on the team's own harnesses and safety protocol. The locally reproduced AA index is not an independent venue score. Author-only numbers are [TENTATIVE].

## Snippets

> "Across 20 capability benchmarks, Agent-Venus-125BA6B outperforms all evaluated baselines on 18 with 6B active parameters while cutting generated tokens on 12 of 16 matched-harness benchmarks versus its backbone (up to 61.7%)." [Source: arxiv-2612.39625-agent-venus-advancing-the-capability-safety-fron.pdf p.1]

> "A compact, safety-anchored stage with a 1:15 safety-to-replay token ratio overcoming supervision dilution without forgetting or over-refusal." [Source: arxiv-2612.39625-agent-venus-advancing-the-capability-safety-fron.pdf p.3]

> "Agent-Venus-125BA6B and Agent-Venus-35BA3B lead the best baseline, DeepSeek-V4.1-Flash-1017, by 5.1 and 1.1 points, respectively." [Source: arxiv-2612.39625-agent-venus-advancing-the-capability-safety-fron.pdf p.23]
