---
title: "CertMem: Towards Reliable Long-Term Memory for LLM Agents via Certain Answers (arXiv 2612.24625)"
type: source
related:
  - concepts/agent-memory-stack-comparison.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.24625-certmem-towards-reliable-long-term-memory-for-ll.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | CertMem: Towards Reliable Long-Term Memory for LLM Agents via Certain Answers |
| Authors | Enhao Huang, Kaichun Hu, Yiming Li, Mengze Hong, Di Jiang, Wangze Ni, Zhan Qin, Kui Ren |
| Affiliation | Zhejiang University; Nanyang Technological University; Hong Kong Polytechnic University |
| Type | Preprint, arXiv:2612.24625v1 [cs.AI] |
| arXiv | 2612.24625, 15 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.24625-certmem-towards-reliable-long-term-memory-for-ll.pdf` |
| URL | https://arxiv.org/abs/2612.24625 |
| Pages | 14 |
| Read status | read |

## Narrative

### What the paper is

CertMem addresses the reliability of LLM agent memory under conflicts, dependency changes and deletions [Source: arxiv-2612.24625-certmem-towards-reliable-long-term-memory-for-ll.pdf p.8]. The authors argue that existing memories assume every conflict has a single winner. That assumption fails silently under partially ordered evidence, dependency changes and deletions.

### Method

- CertMem confines the LLM to extraction and query translation.
- It answers with the **certain answers** of prioritized repair semantics that encode keys, dependency rules and deletions.
- Evaluated on three benchmarks (MEME, FactConsolidation, FC-PO), two harnesses (opencode, mini-swe-agent) and three backbones.

### Key results

- On MEME, CertMem has the highest accuracy and lowest wrong-answer rate with every backbone and harness: **4.1%-6.8% wrong answers** versus **19.0%-51.3%** for baselines [p.6].
- After a dependency changes, baselines repeat the old value; CertMem's absence rate is 79%-91% versus at most 34% for the best baseline [p.6].
- On FC-PO (partial order), CertMem's wrong-answer rate is 1.0%-3.8%, versus 13.1%-34.8% for valid-time overwrite and read-time resolutions [p.6].
- On FactConsolidation, it stays within 2.4 points of the most accurate baseline [p.6].
- CertMem reads 2-46x fewer tokens per question than full-context reading [p.2]. On FC-PO, full-context wrong answers rise from 32.3% at 32K to 63.3% at 262K, while CertMem stays below 3% [p.6].
- Full-context reading loses 31.3 points of SubEM from 32K to 262K on FactConsolidation; CertMem loses 10.8 [p.6].

### Why it matters and where it belongs

This is a ccc memory-reliability source for @concepts/agent-memory-stack-comparison.md. It replaces LLM judgment over conflicting memory with database-semantics answers, and it has a useful abstention story. Author-only numbers are [TENTATIVE].

### Limits

The evidence covers three memory benchmarks and two harnesses with three backbones. The conclusion states that reliability of agent memory is decided by database semantics rather than by the LLM that reads it [p.8].

## Snippets

> "We revealed that existing agent memories assume every conflict has a single winner, and showed that this assumption fails silently under partially ordered evidence, dependency changes and deletions." [Source: arxiv-2612.24625-certmem-towards-reliable-long-term-memory-for-ll.pdf p.8]

> "at 4.1–6.8% wrong answers compared with 19.0–51.3% for the baselines" [Source: ... p.6]

> "Notably, CertMem reads 2–46× fewer tokens per question than full-context reading" [Source: ... p.2]
