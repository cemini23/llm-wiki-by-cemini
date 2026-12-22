---
title: "Agentic Proofreading for Live-Cell Microscopy Tracking (arXiv 2612.30657)"
type: source
related:
  - concepts/scientific-image-analysis-agent-harness.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.30657-agentic-proofreading-for-live-cell-microscopy-tr.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Agentic Proofreading for Live-Cell Microscopy Tracking |
| Authors | Yu Zhou, Justin Sonneck, Hang Yin, Lukas Johanns, Matthias Gunzer, Jianxu Chen |
| Affiliation | Leibniz-Institut für Analytische Wissenschaften (ISAS), Dortmund; Ruhr University Bochum; University Hospital Essen; University of Duisburg-Essen |
| Type | Preprint, arXiv:2612.30657v1 [cs.CV] |
| arXiv | 2612.30657, 18 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.30657-agentic-proofreading-for-live-cell-microscopy-tr.pdf` |
| URL | https://arxiv.org/abs/2612.30657 |
| Pages | 18 |
| Read status | read |

## Narrative

### What the paper is

This paper introduces a VLM agent framework that repairs live-cell tracking outputs by resolving segmentation, linking and division errors together [Source: arxiv-2612.30657-agentic-proofreading-for-live-cell-microscopy-tr.pdf p.1]. It targets the tedious human proofreading in two-stage segmentation-then-linking pipelines.

### Method

- The **agentic repair harness** gives a VLM tools to inspect cell morphology and trajectories, invoke SAM 2 for mask refinement, and apply mask, link or division updates that the harness verifies before acceptance [p.2].
- The benchmark has **647 cases and 881 targets** across seven collections (five in-distribution, two zero-shot OOD) [p.9].
- The authors fine-tune a compact open-weight VLM with supervised trajectories (Agent-SFT) and on-policy preference optimization (Agent-DPO).

### Key results

- On 387 in-distribution cases, target removal rises from Base 48.1% to Agent-SFT 63.8% to Agent-DPO **72.2%**; clean cases rise from 38.8% to 54.5% to **58.9%** [p.9].
- GPT-6.2 Sol reaches 86.9% target removal and 74.2% clean cases [p.9].
- Agent-DPO recovers 83% of GPT-6.2 Sol's target removals and 79% of its clean cases at zero API cost, with fewer introduced errors (191 vs 203) and **30% fewer tool calls** (4.3 vs 6.1) [p.8].
- Enabling low test-time reasoning on the base model raises target removal from 38.2% to 46.2% [p.8].

### Why it matters and where it belongs

This is a ccc domain-agent harness source for the new concept @concepts/scientific-image-analysis-agent-harness.md. It is a weak ccc fit (microscopy), but it shows a harness pattern: a VLM proposes edits, a deterministic verifier accepts or rejects them, and a compact model can approach a frontier model.

### Limits

The harness handles 2D time-lapse only, not 3D+t. Interior endpoint screening misses clean identity swaps between touching cells. Whole-movie proofreading on dense or noisy recordings incurs substantial compute [p.13]. Author-only numbers are [TENTATIVE].

## Snippets

> "we build an agentic repair harness that equips a VLM with tools to actively inspect cell morphology and motion trajectories and directly correct tracking errors" [Source: arxiv-2612.30657-agentic-proofreading-for-live-cell-microscopy-tr.pdf p.1]

> "Agent-DPO further improves to 72.2% target removal and 58.9% clean cases." [Source: ... p.8]

> "we construct a multi-collection tracking-repair benchmark to systematically evaluate how current VLMs handle tracking errors across imaging modalities and cell types" [Source: ... p.1]
