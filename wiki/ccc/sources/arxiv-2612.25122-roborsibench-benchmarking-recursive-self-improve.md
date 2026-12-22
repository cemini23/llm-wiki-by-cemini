---
title: "RoboRSIBench: Benchmarking Recursive Self-Improvement in Embodied Agents (arXiv 2612.25122)"
type: source
related:
  - concepts/seagym-self-evolving-harness-evaluation.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.25122-roborsibench-benchmarking-recursive-self-improve.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | RoboRSIBench: Benchmarking Recursive Self-Improvement in Embodied Agents |
| Authors | Weiye Hu, Baijun Chen, Zhangzheng Tu et al. |
| Affiliation | Shanghai Jiao Tong University; Zhejiang University; NUS; Shenzhen University; UNC Chapel Hill; Shanghai AI Laboratory |
| Type | Technical report, arXiv:2612.25122v1 [cs.RO] |
| arXiv | 2612.25122, 15 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.25122-roborsibench-benchmarking-recursive-self-improve.pdf` |
| URL | https://arxiv.org/abs/2612.25122 |
| Pages | 26 |
| Read status | read |

## Narrative

### What the paper is

RoboRSIBench benchmarks recursive self-improvement (RSI) in embodied agents [Source: arxiv-2612.25122-roborsibench-benchmarking-recursive-self-improve.pdf p.1]. It separates transferable capability growth from single-task memorization. The suite has **30 dynamic, time-critical and mobile manipulation tasks** across kitchen, biological laboratory and supermarket domains.

### Method

- Tasks are organized into a three-tier skill-dependency DAG (Levels A, B, C) with fine-grained physical verification.
- The **Playground-Exam protocol** gives agents 6,000 control steps of practice with graded reset feedback. Agents freeze updated experience into versioned snapshots, then face isolated single-attempt evaluation on unseen tasks.
- It contrasts Zero-Shot, Direct Practice and DAG Transfer on two RSI agents, EmbodiedEvo and RPent.
- Evaluation uses continuous Isaac Sim workers, OS-level sandboxing, single-clock stepping and a hidden Git-backed version tree.

### Key results

- On 15 Level B/C targets, DAG Transfer gives a net **+5.3 pp** macro-averaged autonomous success rate for both agents: EmbodiedEvo 10.7% -> 16.0% and RPent 18.7% -> 24.0% [p.15].
- Domain divergence is large: EmbodiedEvo's Kitchen scene mean SR quadruples from 8.0% to 32.0%; RPent's Supermarket mean rises from 12.0% to 28.0% [p.15].
- Negative transfer appears: EmbodiedEvo's Biological Laboratory scene mean falls from 16.0% to 4.0%; both agents regress on Kitchen B3 [p.15].
- Direct Practice vs DAG Transfer: EmbodiedEvo direct mean SR 24.0% vs 12.0% for DAG, driven by B2; on the compositional C1 task DAG wins 60% vs 40% [p.15].
- Eight demanding targets remain at 0% SR across both regimes [p.15].

### Why it matters and where it belongs

This is a ccc embodied-RSI benchmark source for @concepts/seagym-self-evolving-harness-evaluation.md. Its Playground-Exam split and skill-dependency DAG give a reusable design for separating practice gains from transfer.

### Limits

The paper concludes that current systems achieve task-level adaptation within fixed workflows rather than full recursive self-improvement. Peak-to-final retention drops and domain-dependent negative transfer remain. Evaluation is simulation-only [p.1, p.17]. Author-only numbers are [TENTATIVE].

## Snippets

> "To separate transferable capability growth from single-task overfitting, we introduce RoboRSIBench, a benchmark and evaluation framework for embodied RSI." [Source: arxiv-2612.25122-roborsibench-benchmarking-recursive-self-improve.pdf p.1]

> "Macro-averaged over all 15 targets, both agents achieve an identical net gain of +5.3 percentage points in autonomous SR, rising from 10.7% to 16.0% for EmbodiedEvo and from 18.7% to 24.0% for RPent." [Source: ... p.15]

> "current systems achieve task-level adaptation within fixed workflows rather than full recursive self-improvement." [Source: ... p.17]
