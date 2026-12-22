---
title: "MolmoWeb2: Advancing Open Visual Web Agents with Reinforcement Learning (arXiv 2612.27067)"
type: source
related:
  - concepts/computer-use-agent-harness.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.27067-molmoweb2-advancing-open-visual-web-agents-with.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | MolmoWeb2: Advancing Open Visual Web Agents with Reinforcement Learning |
| Authors | Peter Sushko, Guang Yang, Mingqian Zheng, Shakti Senthil, Zixian Ma, Harsh Trivedi, Taylor Blanton, Taira Anderson, Ranjay Krishna, Noah A. Smith, Ashish Sabharwal, Pradeep Dasigi |
| Affiliation | Allen Institute for AI; University of Washington; Carnegie Mellon University |
| Type | Preprint, arXiv:2612.27067v1 [cs.AI] |
| arXiv | 2612.27067, 16 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.27067-molmoweb2-advancing-open-visual-web-agents-with.pdf` |
| URL | https://arxiv.org/abs/2612.27067 |
| Pages | 31 |
| Read status | read |

## Narrative

### What the paper is

MolmoWeb2 is a family of fully open visual web agents at **2B, 4B, 9B and 27B** parameters [Source: arxiv-2612.27067-molmoweb2-advancing-open-visual-web-agents-with.pdf p.1]. The report covers data, harness design, two-stage SFT, asynchronous RL on live websites and safety training. It releases models, intermediate checkpoints, data, code and a Chrome extension.

### Method

- MolmoWebMix2 has **33K new trajectories and 589K steps** targeting long-tail sites, unsolved tasks, multi-website tasks and safe refusals [p.1].
- RL runs on live websites with a single-call GPT-6 Luna judge as reward. The asynchronous loop makes each RL step about **3x faster** than the synchronous OpenWebRL loop it builds on [p.1].
- The 2B model needs 8 GB of GPU memory.
- Safety uses a small amount of refusal data in SFT.

### Key results

- MolmoWeb2-27B reaches **75.3% on Online-Mind2Web** and solves **46.0%** of long-horizon Odysseys tasks; it is competitive with GPT-6.2 Astra and Fable 5.2 [p.1].
- RL reduces repetition loops by up to **3.7x** and raises the answer rate on DeepShop from **64.7% to 84.2%** with fewer steps [p.1].
- RL lifts the 27B model from 32.7% to 41.6% on WebTailBench2 and adds backtracking behavior [p.1].
- Safety: refusal data raises 27B refusal from 61.9% to 95.5% [p.2]; the 2B model refuses 96.7% of harmful tasks on WebTailBench-Refusals [p.1]. RL lowers the rate only slightly.
- The 27B model matches its 12x larger teacher, GLM-5.3-Flash [p.1].

### Why it matters and where it belongs

This is a ccc web-agent harness/training source for @concepts/computer-use-agent-harness.md. It gives a full open recipe and shows that RL on live sites removes SFT failure modes (loops, no answer) while safety data survives RL.

### Limits

A human evaluation confirms that the judge gains reflect real task success rather than judge bias [p.1]. Trajectories are single-turn instructions with no follow-up user input [p.1]. Author-only numbers are [TENTATIVE].

## Snippets

> "MolmoWeb2-27B is competitive with GPT-6.2 Astra and Fable 5.2, reaching 75.3% on Online-Mind2Web and perfectly solving 46.0% of tasks on the long-horizon Odysseys benchmark" [Source: arxiv-2612.27067-molmoweb2-advancing-open-visual-web-agents-with.pdf p.1]

> "RL fixes the main failure modes of the SFT model: repetition loops drop by up to 3.7×, and the agent finishes with an answer far more often (64.7% →84.2% on DeepShop) while requiring fewer steps." [Source: ... p.1]

> "a small amount of refusal data in SFT is enough for the 2B model to refuse 96.7% of harmful tasks on WebTailBench-Refusals" [Source: ... p.1]
