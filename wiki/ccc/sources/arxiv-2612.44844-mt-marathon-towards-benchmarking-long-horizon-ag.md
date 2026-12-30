---
title: "MT-Marathon: Towards Benchmarking Long-Horizon Agentic Translation (arXiv 2612.44844)"
type: source
related:
  - concepts/multilingual-long-horizon-agent-eval.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.44844-mt-marathon-towards-benchmarking-long-horizon-ag.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | MT-Marathon: Towards Benchmarking Long-Horizon Agentic Translation |
| Authors | Minghao Wu, Weixuan Wang, Yuchun Fan, Jiangnan Li, Ruize Gao, Jialong Tang, Haoran Wei, Alexandra Birch, Baosong Yang |
| Affiliation | Alibaba Token Hub, Alibaba Group; Ant International; Northeastern University; Monash University; University of Edinburgh |
| Type | Preprint, arXiv:2612.44844v1 [cs.CL] |
| arXiv | 2612.44844, 28 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.44844-mt-marathon-towards-benchmarking-long-horizon-ag.pdf` |
| URL | https://arxiv.org/abs/2612.44844 |
| Pages | 22 |
| Read status | read |

## Narrative

### What the paper is

MT-Marathon benchmarks translation agents on complete client assignments that span multiple related documents [p.1]. It has 60 assignments across five domains and both directions between Chinese and English, with rubrics derived from client briefs and source documents [p.1].

### Method

- Two harnesses: OpenClaw 2026.9.5 and Claude Code 2.1.257 [p.6].
- 17 models in three groups: 8 flagship, 5 efficient, 4 lightweight [p.6].
- Three metrics: Task Pass Rate (TPR, all rubrics pass), Deliverable Pass Rate (DPR, all files pass), Rubric Pass Rate (RPR) [p.6].
- Each model runs each task once; 120 runs per model [p.1].

### Key results

- GPT 6 ASTRA ranks first on all three metrics: TPR 10.8%, DPR 55.7%, RPR 92.7% [p.6].
- Claude Opus 5.5: TPR 6.7%, DPR 49.1%, RPR 91.0%. GPT 6.1 Sol: 4.2% / 49.9% / 91.0% [p.6].
- Only flagship models pass an entire task. All 17 models average more than two million tokens per task [p.1, p.6].
- Most sampled failures stem from errors in the first draft. When reviewing, agents check form more than meaning and often miss omissions and mistranslations [p.1].
- Scores are lower for Chinese→English than for English→Chinese [p.6].
- The golden delivery passes every rubric on all 60 tasks [p.6].

### Why it matters and where it belongs

This is the ccc source for @concepts/multilingual-long-horizon-agent-eval.md. It extends long-horizon agent evaluation to professional translation assignments and shows a wide gap between per-rubric success and whole-task success.

### Limits

Chinese–English only; 424 hours of expert review; small sample per domain; reviewers may miss subtle terminology errors [p.8]. Author-only numbers are [TENTATIVE].

## Snippets

> "Across two agent harnesses, the strongest of 17 models passes 92.7% of the rubrics on average, yet only 10.8% of its submissions pass every rubric." [Source: arxiv-2612.44844-mt-marathon-towards-benchmarking-long-horizon-ag.pdf p.1]

> "Most of the failures we examine stem from errors in the first draft. When reviewing their translations, agents focus on form rather than meaning and often overlook omissions and mistranslations." [Source: arxiv-2612.44844-mt-marathon-towards-benchmarking-long-horizon-ag.pdf p.1]

> "Only GPT 6 ASTRA achieves a deliverable pass rate above 50%. All 17 models average more than two million tokens per task across 120 runs each." [Source: arxiv-2612.44844-mt-marathon-towards-benchmarking-long-horizon-ag.pdf p.1]
