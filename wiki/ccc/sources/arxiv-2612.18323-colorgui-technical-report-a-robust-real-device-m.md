---
title: "ColorGUI Technical Report: A Robust Real-Device Mobile GUI Agent Built on Model-Harness Co-Evolution (arXiv 2612.18323)"
type: source
related:
  - concepts/computer-use-agent-harness.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.18323-colorgui-technical-report-a-robust-real-device-m.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | ColorGUI Technical Report: A Robust Real-Device Mobile GUI Agent Built on Model-Harness Co-Evolution |
| Authors | TOPO Team (core: Teng Wang, Qiqiang Lin, Hongjiang Chen, Jinxiang Xia, Jiamu Zhou; corresponding: Xingyu Lou, Jun Wang) |
| Affiliation | TOPO Team (no institutional affiliation listed in the PDF) |
| Type | Technical report, arXiv:2612.18323v1 [cs.AI] |
| arXiv | 2612.18323, 11 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.18323-colorgui-technical-report-a-robust-real-device-m.pdf` |
| URL | https://arxiv.org/abs/2612.18323 |
| Pages | 45 |
| Read status | read |

## Narrative

### What the paper is

ColorGUI is a production-oriented mobile GUI agent built as a model-harness co-evolution system [Source: arxiv-2612.18323-colorgui-technical-report-a-robust-real-device-m.pdf p.1]. The harness runs knowledge-conditioned planning, stepwise action generation and asynchronous dual-screenshot memory compression. Failure-driven knowledge evolution writes validated standard operating procedures (SOPs) without changing model weights.

### Method and data

- The data flywheel collects real-device trajectories over more than 100 applications [Source: ... p.1].
- Post-training has decision-level offline RL on more than 150K samples, then online RL on about 1.5K verifiable tasks across real apps and trace-grounded mock apps.
- The internal benchmark has 1,000 manually authored tasks over more than 80 apps. Eleven annotators run it on Android devices, and one round takes about 13 hours per annotator [p.27].
- Models: ColorGUI-27B and ColorGUI-4B (Qwen3.5-4B based).

### Key results

- ColorGUI-27B reaches **76.7% success** on the 1,000-task internal benchmark and **86.32%** on the 117 GUI-only tasks of MobileWorld without SOP assistance [p.1, p.28].
- ColorGUI-4B reaches 60.8% on the internal benchmark [p.27].
- On 206 tasks flagged by an ORM as failures, SOP guidance raises success from **40.78% to 45.63% (+4.85 pp)** [p.27].
- Asynchronous memory compression reduces mean step latency by **28.4%-50.2%** against synchronous execution [p.1].
- Online RL iteration 2 raises in-domain success 73.22% -> 81.15% and overall 74.50% -> 76.70%, but OOD success falls 75.24% -> 74.13% [p.27].

### Why it matters and where it belongs

This is a ccc primary source for @concepts/computer-use-agent-harness.md. It shows a harness that carries an evolving knowledge layer (SOPs, app function trees, MetaSkills) beside a trained operator, and a flywheel that keeps training data aligned with harness changes. All numbers are author-only [TENTATIVE].

### Limits

The internal benchmark needs human assessment. Online RL trades OOD accuracy for in-domain accuracy. The authors note that evaluator comparability and benchmark-specific harness optimization remain open problems [p.31]. The 4B model is distilled from 27B checkpoints.

## Snippets

> "Built on a 27B backbone, ColorGUI achieves success rates of 76.7% on our internal benchmark and 86.32% on the GUI-only split of MobileWorld without SOP assistance" [Source: arxiv-2612.18323-colorgui-technical-report-a-robust-real-device-m.pdf p.1]

> "Asynchronous dual-screenshot memory compression reduces mean step latency by 28.4%-50.2% over synchronous execution." [Source: ... p.1]

> "Adding SOPs increases the success rate from 40.78% to 45.63%, representing an improvement of 4.85 percentage points." [Source: ... p.27]
