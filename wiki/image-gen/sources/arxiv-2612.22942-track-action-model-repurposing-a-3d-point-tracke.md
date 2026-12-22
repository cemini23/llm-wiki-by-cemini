---
title: "Track Action Model: Repurposing a 3D Point Tracker as a Generalizable Manipulation Policy (arXiv:2612.22942)"
type: source
related:
  - concepts/latent-action-learning-video-dit.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.22942-track-action-model-repurposing-a-3d-point-tracke.pdf
---

## Raw Concept

| Field | Value |
|---|---|
| Title | Track Action Model: Repurposing a 3D Point Tracker as a Generalizable Manipulation Policy |
| Authors | Jini Yang, Chenglin Cui, Seungryong Kim, Changjae Oh |
| Affiliation | KAIST AI; Queen Mary University of London |
| Type | Preprint, arXiv 2612.22942v1 [cs.CV] |
| arXiv | 2612.22942, 14 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.22942-track-action-model-repurposing-a-3d-point-tracke.pdf` |
| URL | https://arxiv.org/abs/2612.22942 |
| Pages | 24 |
| Read status | read |

## Narrative

Track Action Model (TAM) repurposes a pretrained video-diffusion 3D point tracker (TrackCraft3R) as a robot manipulation policy. From one RGB-D observation and a language instruction, it forecasts dense 3D scene motion anchored to the initial scene. An action head reads these motion latents at task-relevant points and predicts a full sequence of robot poses and gripper commands.

### Method

- Retains TrackCraft3R's reference-anchored structure so forecast motion latents stay aligned with the initial scene geometry.
- The action head pairs motion latents with the corresponding initial 3D geometry and robot state (reference-based action readout).
- Trains on 40,000 synthetic demonstrations with aligned dense 3D tracks and robot actions. Joint training keeps track supervision active during action learning.
- Adapts with LoRA rank 128 in the video DiT; base DiT, pretrained LoRA, encoders, and track head stay frozen.

### Results

- **Zero-shot real-world transfer.** Trained only on synthetic data, TAM handles occlusion, distractors, and pouring. It beats a video-generation pipeline and a simulation-trained VLM-based policy. [Source: arxiv-2612.22942-track-action-model-repurposing-a-3d-point-tracke.pdf p.1]
- **SimplerEnv WidowX (zero-shot).** Average task success 32.3%, average grasp rate 72.9% (highest among learned policies), Carrot->Plate success 79.2%. [Source: arxiv-2612.22942-track-action-model-repurposing-a-3d-point-tracke.pdf p.8]
- **Few-shot new tasks (10 demonstrations).** Open Toolbox and Build Bridge. On 10-Diverse Demo, TAM scores 5/5 on both; on 10-Diverse Large shifts, 4/5 (Open Toolbox) and 2/5 (Build Bridge), against 0/5 for DP, DP3, 3PoinTr, and pi0.5 in most challenging columns. Table 1 header shows Layouts for 10-Similar and 10-Diverse. [Source: arxiv-2612.22942-track-action-model-repurposing-a-3d-point-tracke.pdf p.6]
- Keeping dense track supervision during action learning improves both forecasting accuracy and task success (ablation Table 3). [Source: arxiv-2612.22942-track-action-model-repurposing-a-3d-point-tracke.pdf p.5]

### Why it matters

This is the "read a video model's geometry latent instead of generating pixels" pattern applied to robot control. It is close in spirit to latent action learning: the video DiT is a motion representation, and an action head reads it. Robot manipulation is only a weak fit for an image-generation wiki; the reusable piece is the latent readout.

### Limits

- Requires RGB-D input.
- Runs open-loop; no closed-loop replanning.
- Only synthetic manipulation pretraining plus 10-shot real adaptation.
- Author-only numbers. [TENTATIVE]

## Snippets

> "We present Track Action Model (TAM), which repurposes a pretrained video-diffusion 3D point tracker into a manipulation policy." [Source: arxiv-2612.22942-track-action-model-repurposing-a-3d-point-tracke.pdf p.1]

> "Trained only on synthetic data, TAM transfers zero-shot to real-world tasks with occlusion, distractors, and pouring, outperforming a video-generation pipeline and a simulation-trained VLM-based policy." [Source: arxiv-2612.22942-track-action-model-repurposing-a-3d-point-tracke.pdf p.1]

> "Table 4 reports an average task success rate of 32.3%, competitive with the compared policies trained on Bridge data. TAM achieves an average grasp rate of 72.9%, the highest among the compared learned policies, and a task success rate of 79.2% on Carrot→Plate." [Source: arxiv-2612.22942-track-action-model-repurposing-a-3d-point-tracke.pdf p.8]

> "TAM requires RGB-D input to ground predictions in 3D geometry and currently executes open-loop, leaving closed-loop replanning for future work." [Source: arxiv-2612.22942-track-action-model-repurposing-a-3d-point-tracke.pdf p.8]
