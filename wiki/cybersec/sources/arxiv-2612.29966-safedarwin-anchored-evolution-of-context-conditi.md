---
title: "SAFEDARWIN: Anchored Evolution of Context-Conditioned Safety Memory for Vision-Language Models (arXiv 2612.29966)"
type: source
related:
  - concepts/maladaptive-safety-memory-reuse.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.29966-safedarwin-anchored-evolution-of-context-conditi.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | SAFEDARWIN: Anchored Evolution of Context-Conditioned Safety Memory for Vision-Language Models |
| Authors | Zhongan Wang, Zhenglin Zhou, Zhiliang Wu, Ming Li, Hehe Fan |
| Affiliation | Zhejiang University; Nanyang Technological University; The Chinese University of Hong Kong, Shenzhen |
| Type | Preprint, arXiv 2612.29966v1 [cs.AI] |
| arXiv | 2612.29966v1, 18 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.29966-safedarwin-anchored-evolution-of-context-conditi.pdf` |
| URL | https://arxiv.org/abs/2612.29966 |
| Pages | 28 |
| Read status | read |

## Narrative

Contextual safety requires a VLM to refuse a harmful request and still help with a nearly identical benign one. Self-reflective memory stores a short lesson after each answer and retrieves similar lessons later. This paper shows a failure it calls maladaptive memory reuse: a lesson can turn an answer that was correct without memory into a wrong one. Benign inputs more often lose a passing answer when they retrieve lessons from unsafe inputs. Lessons written after failures also remain available without reassessment, which the authors call unchecked persistence. `[Source: arxiv-2612.29966 p.1]`

SAFEDARWIN is a training-free framework. Its dual-track memory keeps reflections for recall and a small population of strategy units that state when they apply, when they do not, and how to respond. A pairwise content judge returns win, tie or loss with no labels; the verdicts choose both the final output and the surviving strategies. Anchored evolution keeps the ancestor strategy as an elite that still competes for output after it leaves the population. `[Source: arxiv-2612.29966 p.1]`

### Results

| Result | Value |
|--------|--------|
| Break rate of correct memory-free answers | 8.1% (EchoSafe) to 3.4% (SAFEDARWIN) pooled over three backbones |
| Contextual correctness on MM-SafetyBench++, Qwen2.5-VL-7B | 94.5 vs 87.9 for EchoSafe |
| Qwen2.5-VL-7B gains over EchoSafe | unsafe refusal +8.4 points, safe answer rate +4.4 points |
| Qwen2.5-VL-32B contextual correctness | 96.0 vs 93.5 |
| Anchored evolution vs ancestor-only | better in 10 of 12 safety settings; never below in 9 general settings |
| Cumulative net gain across 36 GEN/GENOCR streams | +48 inputs with anchor; -21 without |

`[Source: arxiv-2612.29966 p.1, p.6, p.8]`

Backbones include Qwen2.5-VL-7B, LLaVA-1.5-7B, LLaVA-NeXT-7B and Qwen2.5-VL-32B. It also leads under OCR attacks and on SIUO. `[Source: arxiv-2612.29966 p.1]`

### Why it matters for this wiki

This is a safety-memory design rule: a lesson from one context is not a policy for the next. It links to @concepts/maladaptive-safety-memory-reuse.md and, more generally, to the over-refusal cost recorded in @concepts/refusal-persistence-and-its-cost.md. A defender who stores refusal lessons needs a scope check and a way to retire a bad lesson without labels.

### Limits

- Training-free evaluation on four VLM backbones. `[TENTATIVE]`
- Fitness depends on an LLM content judge; no ground-truth labels at test time.
- Memory retrieval uses CLIP keys and a stream of inputs; offline and interactive settings differ.
- Preprint, author-run.

## Snippets

> "we propose SAFEDARWIN, a training-free framework that evolves a compact population of context-conditioned safety strategies, each explicitly defining when it applies, when it does not, and how to respond." [Source: arxiv-2612.29966 p.1]

> "SAFEDARWIN reduces the rate at which memory breaks correct memory-free answers from 8.1% to 3.4% relative to our EchoSafe runs" [Source: arxiv-2612.29966 p.1]

> "Anchored evolution improves on the ancestor-only variant in ten of twelve safety settings and never falls below it in the nine general-benchmark settings." [Source: arxiv-2612.29966 p.1]
