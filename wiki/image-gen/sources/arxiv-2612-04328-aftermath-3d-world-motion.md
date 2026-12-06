---
title: "AfterMath — 3D world motion from human and robot actions (arXiv:2612.04328) — peripheral, skip"
type: source
tags: [paper, world-model, robotics, 3d-trajectory, peripheral, skip]
keywords: [AfterMath, 3D point trajectories, action-conditioned prediction, video diffusion backbone, DQS, hand mesh tokens, robot manipulation]
related:
  - concepts/corpus-overflow-out-of-scope.md
maturity: draft
read_status: skimmed
updated: 2026-12-06
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | AfterMath: Predicting 3D World Motion from Human and Robot Actions |
| Authors | Suyu Ye, Yash Jangir, Tianmin Shu, Homanga Bharadhwaj (Johns Hopkins University) |
| Type | arXiv:2612.04328v1 [cs.CV], 2 Dec 2026, 22 pages |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.04328-aftermath-predicting-3d-world-motion-from-human.pdf` |
| URL | https://arxiv.org/abs/2612.04328 · https://aftermathwm.github.io |
| Retrieved | 2026-12-06 |
| Read status | skimmed (abstract, intro) |

## Narrative

**Peripheral.** AfterMath predicts how 3D points in a scene will move in response to intended human or robot actions. It outputs point trajectories, not pixels. It is a physical-intelligence and robotics paper, and it does not serve image or video generation.

**What it does.** Given an initial image, its 3D pointmap, and a sequence of future hand or robot-arm motions, the model forecasts dense 3D point displacement, velocity, and acceleration. It repurposes a pretrained video diffusion backbone as a dynamics predictor and runs a single forward pass with no iterative denoising. Actions enter as 3D mesh tokens for hands and robot arms, which gives one geometric input across embodiments.

**Numbers, recorded for the audit trail.** 21 future frames per second on one RTX PRO 6000 Blackwell, at 8.7 GB peak GPU memory. Dynamics quality (DQS) improves 53.3% over prior state of the art on out-of-distribution human evaluation, and matches it with 4.6× fewer training epochs. Evaluated on human interaction video and five robot embodiments. [Source: arxiv-2612.04328 p.1]

**One point of interest.** The paper shows a video diffusion backbone can act as a one-step dynamics prior without pixel decoding. That is a world-model result, not a generation result. If the wiki later tracks action-conditioned world models, this is a reference; today it does not enter the generation stack.

**Relevance.** None for image or video generation. No concept page, no entity page.

## Snippets

> "AfterMath forecasts 21 future frames in one second, with peak GPU memory usage of 8.7 GB." [Source: arxiv-2612.04328 p.1]

> "We repurpose a pretrained video diffusion backbone to forecast these trajectories in a single forward pass, without iterative denoising." [Source: arxiv-2612.04328 p.1]
