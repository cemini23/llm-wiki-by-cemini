---
title: Video character replacement
type: concept
related:
  - sources/arxiv-2612.41409-dacapo-unified-real-time-character-replacement-f.md
  - concepts/video-identity-inheritance.md
updated: 2026-12-30
maturity: draft
---

## Raw Concept

The question this page answers: how can a video system swap one or more people in a source video for reference identities over minute-scale durations, in real time, without masks or pose skeletons? The evidence base is DaCapo (Nanjing University; Tencent; HKUST, arXiv:2612.41409) — @sources/arxiv-2612.41409-dacapo-unified-real-time-character-replacement-f.md.

## Narrative

**Task.** Video character replacement swaps people in a source video for reference identities while motion, camera motion, lighting, bystanders, and lip sync stay unchanged. Existing approaches use short 5–10 s clips: inpainting pipelines need per-frame masks and 2D poses, and in-context models place references, source, and target in one sequence, where attention grows quadratically with length. [Source: arxiv-2612.41409-dacapo-unified-real-time-character-replacement-f.pdf p.1]

**DaCapo design.** The method splits replacement into two temporal densities. Reference-guided anchoring sets target identity on sparse keyframes. Source-guided temporal synthesis then generates each chunk from the anchor, the unmasked source stream, and its own history. One In-Context LoRA on one DiT serves both roles, separated by non-overlapping 3D RoPE layouts. Short-clip training is bridged to long-horizon inference with reverse-paired real supervision, history corruption, and periodic anchor refresh. [Source: arxiv-2612.41409-dacapo-unified-real-time-character-replacement-f.pdf p.2]

**Real-time results.** On 8x H100 GPUs DaCapo streams 768p at 27.3 FPS end-to-end (34.2 FPS DiT throughput). On paired 60 s BEDLAM2.0 videos it has the highest PSNR across all three 20 s windows (21.89 / 21.57 / 21.72) and 6.3–14.9x higher throughput than 4-step alternatives. [Source: arxiv-2612.41409-dacapo-unified-real-time-character-replacement-f.pdf p.10]

**Limits.** The high-compression LTX VAE leaves local blur on low-resolution inputs and fast-motion regions. The mask-free method relies on text descriptions and can confuse similar-looking people in multi-person scenes. [Source: arxiv-2612.41409-dacapo-unified-real-time-character-replacement-f.pdf p.12]

## Snippets

> "one 2s (48-frame) chunk completes every 1.76s, sustaining 27.3 FPS end-to-end and 34.2 FPS DiT throughput on minute-scale 768p videos." [Source: arxiv-2612.41409-dacapo-unified-real-time-character-replacement-f.pdf p.8]

> "since DaCapo is mask-free and relies on user text descriptions, it may confuse subjects of similar appearance in multi-person scenes." [Source: arxiv-2612.41409-dacapo-unified-real-time-character-replacement-f.pdf p.12]
