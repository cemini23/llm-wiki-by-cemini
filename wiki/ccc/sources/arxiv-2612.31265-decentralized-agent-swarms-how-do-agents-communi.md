---
title: "Decentralized Agent Swarms: How Do Agents Communicate and Coordinate? (arXiv 2612.31265)"
type: source
related:
  - concepts/decentralized-multi-agent-harness-scaling.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.31265-decentralized-agent-swarms-how-do-agents-communi.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Decentralized Agent Swarms: How Do Agents Communicate and Coordinate? |
| Authors | Haizhou Shi, Srijan Bansal, Zeyu Liu, Shrey Pandit, Yiran Zhao, Yang Li, Jiayu Wang, Shafiq Joty, Semih Yavuz |
| Affiliation | Salesforce AI Research |
| Type | Preprint, arXiv:2612.31265v1 [cs.AI] |
| arXiv | 2612.31265, 18 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.31265-decentralized-agent-swarms-how-do-agents-communi.pdf` |
| URL | https://arxiv.org/abs/2612.31265 |
| Pages | 62 |
| Read status | read |

## Narrative

### What the paper is

This paper systematically studies how decentralized coding-agent swarms communicate and coordinate [Source: arxiv-2612.31265-decentralized-agent-swarms-how-do-agents-communi.pdf p.1]. It disengages communication, workspace and integration mechanisms across swarms of up to eight coding agents, two frontier and two open-weight models, five benchmarks and two harnesses.

### Key results

- Agents concurrently verify peers' work in **fewer than 9%** of tasks and produce competing file versions in up to **77%**. They build on the winning version in at most **21%** of cases [p.1].
- Swarm gains depend on task headroom: eight workers improve Qwen3.8-27B by **32%** on NL2RepoBench, against **19%** for GLM-5.3-Flash [p.1].
- Transferring communication guidance from stronger models improves a weaker swarm's reward by about **27 pp**, with limited and inconsistent benefit for stronger swarms [p.1].
- Restricting frontier swarms to pull-request communication reduces average scores by **less than 3%**; sharing a workspace can improve scores by **up to 2x** [p.1].
- Explicit ownership and stopping rules reduce token consumption by **at least 33%** while preserving performance [p.1]. A stopping vote cuts tokens by a third to a half at similar success [p.17].

### Why it matters and where it belongs

This is a ccc multi-agent orchestration source for @concepts/decentralized-multi-agent-harness-scaling.md. It argues that organization — harness, workspace, ownership, stopping rules — matters more than communication richness.

### Limits

The study covers coding tasks, two harnesses and four models. It introduces "swarm debt" and task headroom as explanatory variables [p.1]. Author-only numbers are [TENTATIVE].

## Snippets

> "We find that increased parallel activity does not necessarily translate into cumulative progress." [Source: arxiv-2612.31265-decentralized-agent-swarms-how-do-agents-communi.pdf p.1]

> "eight workers improve Qwen3.8-27B by 32% on NL2RepoBench, compared with 19% for GLM-5.3-Flash, suggesting stronger workers leave less for peers." [Source: ... p.1]

> "explicit ownership and stopping rules reduce token consumption by ≥33% while preserving performance." [Source: ... p.1]
