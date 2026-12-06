---
title: "Rover — interaction-preserving video reshooting (arXiv:2612.04354)"
type: source
tags: [paper, video-generation, reshooting, novel-view, camera-control, interaction, nvidia]
keywords: [Rover, video reshooting, interaction preservation, ObjAlive, target-view warp, Plucker rays, coordinate maps, Wan2.1-I2V, MEt3R, PA-MPJPE]
related:
  - concepts/interaction-preserving-video-reshooting.md
  - entities/models/rover.md
  - concepts/camera-controlled-video-generation.md
  - concepts/hand-object-interaction-generation.md
maturity: draft
read_status: read
updated: 2026-12-06
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Rover: Interaction-Preserving Video Reshooting |
| Authors | Chaoyue Song, Tianshi Cao, Kangxue Yin, Shengyu Huang, Tianchang Shen, Zan Gojcic, Fayao Liu, Guosheng Lin, Jiawei Ren |
| Affiliation | NVIDIA; Nanyang Technological University; A*STAR |
| Type | arXiv:2612.04354v1 [cs.CV], 2 Dec 2026, 39 pages |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.04354-rover-interaction-preserving-video-reshooting.pdf` |
| URL | https://arxiv.org/abs/2612.04354 · https://research.nvidia.com/labs/sil/projects/rover/ |
| Retrieved | 2026-12-06 |
| Read status | read (abstract, method, experiments) |

## Narrative

**Task.** Given a source video and a target camera trajectory, synthesize new views that keep the observed human–object or robot–object interaction. Contact, motion, and object state must survive the viewpoint change.

**Why warps fail.** Depth-and-camera warps leave holes where hands, tools, and arms occlude objects. Inaccurate depth distorts thin structures. The generator must fill missing regions and correct the projection at the same time. [Source: arxiv-2612.04354 p.1–2]

**Training data.** The core idea is to distill interaction priors from a pretrained video generator. The authors build **ObjAlive**, 13.5K filtered image-to-video clips from about 15K generations. The set covers contact-rich manipulation, fluid motion, deformation, topology change, articulation, and appearance change. Generated clips add event coverage that synchronized multi-view datasets lack. They train on ObjAlive plus multi-view data (MultiCamVideo 13.6K, Syn4D 565, PhysInOne 5.3K, DexYCB 1K, HO-Cap 64) and real single-view data (HOI4D 2.9K). [Source: arxiv-2612.04354 p.2, p.7]

**Model.** They fine-tune Wan2.1-I2V-14B. The VAE, cross-attention, and feed-forward layers stay frozen; self-attention and conditioning modules train. Four conditions enter the DiT:

| Condition | Role |
|-----------|------|
| Unwarped source video | Anchors appearance and interaction dynamics |
| Target-view warp | Spatially aligned, incomplete geometry |
| Plücker camera rays | Viewpoint, independent of warp visibility |
| Timestamp-aligned coordinate maps | Ties each warped pixel to its source pixel |

The camera and coordinate encodings are added to the query and key projections of self-attention. Long video adds history conditioning and a static background memory accumulated in a shared 3D store. Output is 49 frames at 832 × 480; inference uses 50 steps and an empty text prompt. [Source: arxiv-2612.04354 p.3–7]

**Results.** Blinded four-way human evaluation with 21 participants and 25 held-out videos per domain:

- Interaction fidelity votes: **71.6%** on human–object interaction, **63.6%** on robotic manipulation.
- Robotics visual quality **64.0%**, camera control **59.4%**.
- Best MEt3R (source–output consistency) in both domains: 0.207 human–object, 0.231 robotics.
- Hand PA-MPJPE **6.16 mm** against 6.70 mm for the best baseline (Vista4D).
- On DyCheck, full-frame PSNR is **+0.69 dB** over Vista4D.

[Source: arxiv-2612.04354 p.1, p.9–10]

**Ablation.** A step-matched ablation shows ObjAlive preserves contact and non-rigid dynamics. Without it, MEt3R and hand-pose error worsen while camera error barely moves. [Source: arxiv-2612.04354 p.2, p.10]

**Limits.** The project page is public, but the paper states no code or weight release. Evaluation uses single-view input and object-centric target trajectories; only DyCheck supplies synchronized target-view ground truth. Depth and cameras come from a predictor (DA3) for most inputs. The model inherits the Wan2.1-I2V-14B licence. `[TENTATIVE]` for any local deployment until weights exist.

### Workspace relevance

This is a **video reshooting** lever, not a text-to-video lever. For persona work it means re-angling an existing clip without regenerating identity: the source video anchors the face and body, and only the camera changes. That removes one cause of identity drift across takes. The 14B base and 50 sampling steps put it above a consumer card. See @concepts/interaction-preserving-video-reshooting.md and @entities/models/rover.md.

## Snippets

> "Extending video reshooting from general scenes to object interactions requires preserving contact, motion, and object state across viewpoints." [Source: arxiv-2612.04354 p.1]

> "Our key finding is that interaction and dynamics priors learned by a pretrained video generator can improve reshooting through generated training videos." [Source: arxiv-2612.04354 p.2]
