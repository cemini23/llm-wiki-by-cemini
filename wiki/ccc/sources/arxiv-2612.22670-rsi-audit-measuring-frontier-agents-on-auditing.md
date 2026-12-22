---
title: "RSI-Audit: Measuring Frontier Agents on Auditing RL Environments for Recursive Self-Improvement (arXiv 2612.22670)"
type: source
related:
  - concepts/eval-integrity-minimum-standards.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.22670-rsi-audit-measuring-frontier-agents-on-auditing.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | RSI-Audit: Measuring Frontier Agents on Auditing RL Environments for Recursive Self-Improvement |
| Authors | Zhengyan Shi, Yixuan Su, Anqing Zheng, Billy Porter, Jeonghye Kim, Yao Lu, Hyunwoo Kim, Qiang Zhang, Xingdi Yuan |
| Affiliation | Scalable Worlds; University of Colorado Boulder; KAIST; UCL; NVIDIA |
| Type | Technical report, arXiv:2612.22670v1 [cs.AI] |
| arXiv | 2612.22670, 14 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.22670-rsi-audit-measuring-frontier-agents-on-auditing.pdf` |
| URL | https://arxiv.org/abs/2612.22670 |
| Pages | 31 |
| Read status | read |

## Narrative

### What the paper is

RSI-Audit measures whether LLM agents can audit benchmarks and RL training environments for unfair tests [Source: arxiv-2612.22670-rsi-audit-measuring-frontier-agents-on-auditing.pdf p.1]. It has **40 long-horizon software-engineering environments** and **2,061 candidate fail-to-pass tests**. A test counts as unfair when one valid solution passes it and another valid solution is falsely rejected with zero reward.

### Method

- Each unfair-test label is backed by a concrete valid solution, not by an LLM judge or cross-model vote [p.1].
- Evaluates 26 frontier LLMs with their agent harnesses, three trials per environment (120 trials per model), except one trial per environment for Claude Fable 5.2.
- Scoring is exact set match against the full set of unfair tests. Only 6 of 40 environments are clean (15.0%).
- An always-empty baseline scores 15.0% Pass@1.

### Key results

- Claude Fable 5.2 (max, Claude Code) leads at **57.5% Pass@1** but costs **$110.76 per audit** and 1.27M output tokens [p.1].
- Claude Opus 5.5 (max), Gemini 4 Neon (xhigh) and Gemini 4 Carbon (high) reach 45.0%, 45.0% and 43.3% Pass@1; 60.0%, 52.5% and 52.5% Pass@3 [p.8].
- Seven models fall in 23.3%-30.0%; fifteen score 10.8%-22.5%, versus 15.0% for the always-empty baseline [p.8].
- Models return an empty list on 25.0%-95.0% of runs; even the top three three-trial models claim "clean" about half the time [p.8].
- Accuracy collapses with multiple defects: mean exact match falls from **19.7%** (1 unfair test) to **17.0%** (2) to **5.8%** (>=3); 12 of 25 models drop to 0.0% on >=3 [p.9].
- Six of 34 defective environments record 0 exact matches across all 26 models combined [p.9].
- Higher token spend does not buy accuracy; Haiku 5.5 uses 376.0k output tokens and GLM-5.4 144.2k for lower Pass@1 than Qwen4-Max at 70.0k [p.8].

### Why it matters and where it belongs

This is a ccc eval-integrity source for @concepts/eval-integrity-minimum-standards.md. It quantifies a bottleneck for RSI: if LLM-generated environments are not audited, bad tests corrupt reward signals. Author-only numbers are [TENTATIVE].

### Limits

The release isolates F2P unit-test false rejections in software with single-agent CLI harnesses. It does not cover false acceptances, reward hacking, P2P regression tests or non-SWE verifiers [p.12].

## Snippets

> "Claude Fable 5.2 (max) reaches 57.5% Pass@1 but costs $111 per audit (1.27M output tokens)" [Source: arxiv-2612.22670-rsi-audit-measuring-frontier-agents-on-auditing.pdf p.1]

> "Only 6 of 40 environments (15.0%) are clean (zero unfair tests), yet evaluated models return an empty list on 25.0%–95.0% of runs" [Source: ... p.8]

> "mean exact match falls from 19.7% on single-defect tasks to 17.0% on two-defect tasks and 5.8% on tasks with ≥3 unfair tests" [Source: ... p.9]
