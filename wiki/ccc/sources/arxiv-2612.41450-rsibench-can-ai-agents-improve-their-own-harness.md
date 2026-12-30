---
title: "RSIBench: Can AI Agents Improve Their Own Harnesses? (arXiv 2612.41450)"
type: source
related:
  - concepts/self-harness-model-specific-improvement-loop.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.41450-rsibench-can-ai-agents-improve-their-own-harness.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | RSIBench: Can AI Agents Improve Their Own Harnesses? |
| Authors | Yuxuan Zhang, Haoxiang Cao, Weicheng Gu, Weichu Xie, Hao Zhang, et al., Dongfu Jiang, Rui Meng, Wenhu Chen, Shen Yan, Kelsey R. Allen |
| Affiliation | University of British Columbia; Vector Institute; University of Waterloo; and others |
| Type | Preprint, arXiv:2612.41450v1 [cs.CL] |
| arXiv | 2612.41450, 24 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.41450-rsibench-can-ai-agents-improve-their-own-harness.pdf` |
| URL | https://arxiv.org/abs/2612.41450 |
| Pages | 38 |
| Read status | read |

## Narrative

### What the paper is

RSIBench tests whether an agent can revise its own harness with model weights frozen [p.1]. Each model starts from the open-source Pi harness and may edit 18 parts of it. After each round, the revised harness solves tasks and proposes the next revision. The final harness is scored on held-out tasks [p.1].

### Method

- 100 tasks across Terminal (15 train / 15 test), Environment Learning (15/15), SWE (8/8), and Science (12/12) [p.2].
- Five rounds per run; seven models; 28 single-search runs. A revision is kept only if it raises mean training score, improves at least two tasks, and avoids severe regression [p.3].
- **RSI lift** = final harness held-out score minus initial harness held-out score [p.1].

### Key results

- All seven models obtain positive overall held-out lift; mean +3.75 pp (bootstrap 95% CI +1.93 to +5.80) [p.6, p.7].
- Claude Opus 5 has the largest lift, +8.33 pp (36.42 → 44.75), and is the only model positive in all four domains. In SWE, held-out rises 66.67 → 79.17 (+12.50 pp) [p.1, p.7].
- GPT-5.5 gains only +0.55 pp overall and loses 8.33 pp on Science (11.11 → 2.78) [p.1, p.7].
- Kimi K3 +7.05 pp; GLM-5.3 +3.44; DeepSeek V4 Pro +2.67; Claude Opus 4.8 +2.44; GPT-5.6-Sol +1.78 [p.7].
- 32 of 140 revisions are accepted (22.9%). 11 build on an earlier revision; 7 of 8 multi-accept runs beat the initial harness on held-out tasks [p.7].
- Held-out scores improve in 16 of 21 runs with an accepted revision [p.7].
- Cross-domain transfer is selective: mean gains −0.89 to +5.00 pp across 12 directed domain pairs [p.2].
- Prompt-only edits on Terminal: Opus 5 gains 15.56 pp, DeepSeek V4 Pro loses 4.44 pp [p.2].
- Initial competence does not predict lift: Spearman ρ = −0.018 (p = 0.929) [p.7].

### Why it matters and where it belongs

This is the ccc source for @concepts/self-harness-model-specific-improvement-loop.md. It adds held-out evaluation to recursive harness self-improvement and shows that the same edit helps one model and hurts another.

### Limits

One five-round search per model-domain pair, 8–15 held-out tasks per domain, and no fixed-H0 proposer control, so the study cannot isolate recursive from non-recursive search [p.12]. Author-only numbers are [TENTATIVE].

## Snippets

> "Claude Opus 5 achieves an RSI lift of +8.33 percentage points (pp) across all held-out tasks. However, for GPT-5.5, the overall gain is small (+0.55 pp) and uneven: it improves on Science training tasks but loses 8.33 pp on held-out tasks." [Source: arxiv-2612.41450-rsibench-can-ai-agents-improve-their-own-harness.pdf p.1]

> "The training gate accepts 32 revisions in 140 rounds (22.9%)." [Source: arxiv-2612.41450-rsibench-can-ai-agents-improve-their-own-harness.pdf p.7]

> "When we restrict edits to Prompt on Terminal, Opus 5 gains 15.56 pp and DeepSeek V4 Pro loses 4.44 pp relative to their respective starting scores." [Source: arxiv-2612.41450-rsibench-can-ai-agents-improve-their-own-harness.pdf p.2]
