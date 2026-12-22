---
title: "BrainTRACE v2: Benchmarking Vision-Language Models and Tool-Using Agents on Multi-Disease, Longitudinal Brain MRI (arXiv 2612.27086)"
type: source
related:
  - concepts/scientific-image-analysis-agent-harness.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.27086-braintrace-v2-benchmarking-vision-language-model.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | BrainTRACE v2: Benchmarking Vision-Language Models and Tool-Using Agents on Multi-Disease, Longitudinal Brain MRI |
| Authors | Qizhen Lan, Hang Zhang, Xiangchen Guan, Jingwei Duan, Yao Zhao, Mengchen Fan, Ruiqi Chen, Shuheng Cao, Xi Xiao, Liang He, Yanshan Wang, Xiaoqian Jiang |
| Affiliation | UTHealth Houston; University of Pittsburgh; Amazon; MD Anderson; UAB; University of Michigan; UC San Diego; ETH Zurich |
| Type | Preprint, arXiv:2612.27086v1 [cs.CV] |
| arXiv | 2612.27086, 16 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.27086-braintrace-v2-benchmarking-vision-language-model.pdf` |
| URL | https://arxiv.org/abs/2612.27086 |
| Pages | 28 |
| Read status | read |

## Narrative

### What the paper is

BrainTRACE v2 evaluates clinical brain MRI reading from triage to fact-scored longitudinal reports [Source: arxiv-2612.27086-braintrace-v2-benchmarking-vision-language-model.pdf p.1]. It was co-designed with physicians across 18 datasets.

### Method

- The benchmark has **10,262 single-step questions** and **35 multi-visit complete readings** across routine normal scans and disease cohorts.
- It also introduces **BrainReader**, a radiology agentic harness with **18 specialist tools** and **25 clinical reading skills** [p.1].
- The same five frontier models read the same 35 patients in three settings: fixed 2D slices, a base 3D coding agent, and the base agent with BrainReader.

### Key results

- Frontier VLMs on 2D slices fail on over half of longitudinal reports [p.1].
- Giving 3D volumes and Python in a base agent brings no significant first-reading gain for four of five frontier models [p.1].
- Adding BrainReader raises all five models by **21 to 26 points** in first-reading accuracy [p.1].
- With BrainReader, the open-weight models decisively outperform closed-source frontier VLMs [p.1].

### Why it matters and where it belongs

This is a ccc domain-agent harness source for the new concept @concepts/scientific-image-analysis-agent-harness.md. The transferable lesson is that raw volume access and general coding are not enough; domain tools and reading skills are the harness layer that closes the gap. It is a weak ccc fit: the domain is radiology, the transferable part is harness design [TENTATIVE].

### Limits

The benchmark opens with physicians and is limited to brain MRI cohorts and 35 complete readings. It evaluates five frontier models. The eight-dataset release and scope details are in the appendix.

## Snippets

> "we introduce BrainTRACE v2, the first benchmark to evaluate clinical brain MRI reading from initial triage to fact-scored longitudinal reports." [Source: arxiv-2612.27086-braintrace-v2-benchmarking-vision-language-model.pdf p.1]

> "Equipped with BrainReader, all five models jump by 21 to 26 points in first-reading accuracy, enabling open-weight models to decisively outperform closed-source frontier VLMs." [Source: ... p.1]

> "granting 3D volumes and Python in a base agent brings no significant first-reading gain for four of five frontier models" [Source: ... p.1]
