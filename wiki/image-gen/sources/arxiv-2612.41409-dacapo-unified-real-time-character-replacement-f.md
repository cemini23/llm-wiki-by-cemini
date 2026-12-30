---
title: "DaCapo: Unified Real-Time Character Replacement for Minute-Scale Videos (arXiv 2612.41409)"
type: source
related:
  - concepts/video-character-replacement.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.41409-dacapo-unified-real-time-character-replacement-f.pdf
---

## Raw Concept

| Field | Value |
|---|---|
| Title | DaCapo: Unified Real-Time Character Replacement for Minute-Scale Videos |
| Authors | Shengrong Gu, Peiyan Guan, Yequan Bie, Duo Li, Quande Liu, Xi Chen, Zili Yi |
| Affiliation | Nanjing University; Online Video BU, Tencent; The Hong Kong University of Science and Technology |
| Type | Preprint, arXiv 2612.41409v1 [cs.CV] |
| arXiv | 2612.41409, 24 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.41409-dacapo-unified-real-time-character-replacement-f.pdf` |
| URL | https://arxiv.org/abs/2612.41409 |
| Pages | 25 |
| Read status | read |

## Narrative

DaCapo replaces people in a source video with reference identities while keeping motion, lighting, bystanders, and lip sync. It is mask-free and pose-free, and targets minute-scale video from short-clip training. [Source: arxiv-2612.41409-dacapo-unified-real-time-character-replacement-f.pdf p.1]

### Method

The design splits replacement into two temporal densities. Reference-guided anchoring sets target identity on sparse keyframes. Source-guided temporal synthesis then generates each chunk from three signals: the keyframe anchor, the unmasked source stream, and its own history. One In-Context LoRA on one DiT is jointly trained for both roles, separated by non-overlapping 3D RoPE layouts. [Source: arxiv-2612.41409-dacapo-unified-real-time-character-replacement-f.pdf p.2]

To bridge short-clip training and long-horizon inference, the authors use reverse-paired real supervision, history corruption, and periodic anchor refresh. For speed, they pair 4-step DMD2 distillation with stage-aligned history conditioning and wavefront scheduling across 8 H100 GPUs. [Source: arxiv-2612.41409-dacapo-unified-real-time-character-replacement-f.pdf p.2]

### Key numbers

- 768p streaming at 27.3 FPS end-to-end on 8x H100 GPUs, with 34.2 FPS DiT throughput. One 2 s (48-frame) chunk completes every 1.76 s after a 4-round warmup. [Source: arxiv-2612.41409-dacapo-unified-real-time-character-replacement-f.pdf p.8]
- On 20 paired 60 s BEDLAM2.0 videos, PSNR over 0–20 s / 20–40 s / 40–60 s is 21.89 / 21.57 / 21.72, against MoCha's 21.24 / 20.50 / 20.83 and Seedance 2.5's 20.09 / 20.13 / 19.20. Subject DINO is 0.8988 / 0.8960 / 0.8949. [Source: arxiv-2612.41409-dacapo-unified-real-time-character-replacement-f.pdf p.10]
- Throughput is 6.3–14.9x higher than 4-step alternatives. LightX2V 4-step baselines reach only 1.83–4.35 FPS at 768p. [Source: arxiv-2612.41409-dacapo-unified-real-time-character-replacement-f.pdf p.10] [Source: arxiv-2612.41409-dacapo-unified-real-time-character-replacement-f.pdf p.12]

### Why it matters

This is a streaming identity-replacement system that runs in real time at 768p over minute-scale videos. It is relevant to video editing, subject replacement, and avatar/persona pipelines. [TENTATIVE — author-reported numbers on BEDLAM2.0 paired videos]

### Limits

- The LTX high-compression VAE leaves local blur in low-resolution inputs and fast-motion regions.
- Because the method is mask-free and relies on user text descriptions, it may confuse subjects of similar appearance in multi-person scenes. [Source: arxiv-2612.41409-dacapo-unified-real-time-character-replacement-f.pdf p.12]

## Snippets

> "After a 4-round pipeline warmup, one 2s (48-frame) chunk completes every 1.76s, sustaining 27.3 FPS end-to-end and 34.2 FPS DiT throughput on minute-scale 768p videos." [Source: arxiv-2612.41409-dacapo-unified-real-time-character-replacement-f.pdf p.8]

> "Even with 8 GPUs and pre-encoded conditions, LightX2V 4-step baselines achieve only 1.83–4.35 FPS (6.3–14.9× slower than DaCapo)." [Source: arxiv-2612.41409-dacapo-unified-real-time-character-replacement-f.pdf p.10]

> "since DaCapo is mask-free and relies on user text descriptions, it may confuse subjects of similar appearance in multi-person scenes." [Source: arxiv-2612.41409-dacapo-unified-real-time-character-replacement-f.pdf p.12]
