---
title: "Causal Parallel Decoding Distillation for Few-Step Autoregressive Video Generation (arXiv:2612.27215)"
type: source
related:
  - concepts/parallel-decoding-distillation.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.27215-causal-parallel-decoding-distillation-for-few-st.pdf
---

## Raw Concept

| Field | Value |
|---|---|
| Title | Causal Parallel Decoding Distillation for Few-Step Autoregressive Video Generation |
| Authors | Chao Liu, Ying Shen, Shaowei Liu, Julius Berner, Amirmojtaba Sabour, Liyuan Zhu, Alex Trevithick, Rafał Karp, Enting Liu, Shalini De Mello, Ismini Lourentzou, Arash Vahdat |
| Affiliation | NVIDIA; University of Illinois at Urbana-Champaign; University of Toronto; Stanford University |
| Type | Preprint, arXiv 2612.27215v1 [cs.CV] |
| arXiv | 2612.27215, 16 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.27215-causal-parallel-decoding-distillation-for-few-st.pdf` |
| URL | https://arxiv.org/abs/2612.27215 |
| Pages | 38 |
| Read status | read |

## Narrative

Causal PDD is a single-stage distillation method for few-step autoregressive (causal) video diffusion. It trains a block-causal student on its own rollouts, and addresses three problems: exposure bias, sampling speed, and long-range consistency.

### Method

- **Chunk-wise trajectory matching** aligns each chunk's denoising trajectory with a causal teacher conditioned on the student's own history.
- **Window-wise distribution matching** aligns the joint distribution of several consecutive chunks with a bidirectional teacher.
- **Learnable KV compressor and selector** compresses older frames and retrieves relevant history, bounding attention cost on long videos while preserving distant detail (e.g. a camera returning to a viewpoint). [Source: arxiv-2612.27215-causal-parallel-decoding-distillation-for-few-st.pdf p.1]
- Four-step causal students with chunk size 3 latent frames (Wan-based, 16 fps) or 5 (H3-based, 24 fps). [Source: arxiv-2612.27215-causal-parallel-decoding-distillation-for-few-st.pdf p.6]

### Results

- VBench (5 s videos), 1.3B models: Causal PDD scores 85.01 total / 86.18 quality / 80.31 semantic / 24.34 diversity, vs CausVid 82.97/84.01/78.79/16.18 and Causal Forcing 84.88/85.86/80.96/20.82. [Source: arxiv-2612.27215-causal-parallel-decoding-distillation-for-few-st.pdf p.7]
- 14B models: Causal PDD 85.22 / 86.14 / 81.50 / 21.80 vs Krea Realtime 14B 84.39/85.08/81.61/17.09 and CausVid-14B 84.77/85.66/81.23/13.97. [Source: arxiv-2612.27215-causal-parallel-decoding-distillation-for-few-st.pdf p.7]
- Speed: the camera-controlled Wan2.1-I2V-14B student with KV memory generates 60 s rollouts in real time on one NVIDIA GB300 GPU (16 fps with the Wan decoder, 18 fps with TAEHV), and 53 fps on eight GPUs. The Wan2.1-VACE-14B student reaches 20 fps on four GPUs and 27 fps on eight for 15 s rollouts. [Source: arxiv-2612.27215-causal-parallel-decoding-distillation-for-few-st.pdf p.9]
- Tested on text-to-video, camera-controlled I2V with viewpoint revisits (Isekai3D-Real), and depth-conditioned video-to-video; best judge score, motion error, and revisit averages on the memory benchmarks in Figure 1. [Source: arxiv-2612.27215-causal-parallel-decoding-distillation-for-few-st.pdf p.9]

### Why it matters

This is the causal/video extension of the PDD concept already in the wiki. It introduces a memory mechanism for streaming world models, and it reports real-time throughput on a single GPU. It is not the image-generation PDD; the shared idea is parallel decoding of block steps plus distribution matching.

### Limits

- The compressed KV cache keeps growing; eviction or further compression is future work.
- Long-horizon results are visualised on benchmarks with specific revisit data; training mixes curated web data and synthetic Isekai3D renders. [Source: arxiv-2612.27215-causal-parallel-decoding-distillation-for-few-st.pdf p.6]
- Author-only numbers. [TENTATIVE]

## Snippets

> "we introduce Causal Parallel Decoding Distillation (Causal PDD), a single-stage distillation framework that achieves superior quality and diversity by matching the chunk-wise trajectory of a causal teacher and the window-wise distribution of a bidirectional teacher." [Source: arxiv-2612.27215-causal-parallel-decoding-distillation-for-few-st.pdf p.1]

> "Our four-step students achieve state-of-the-art quality and long-horizon consistency in real time across T2V, camera-controlled I2V, and depth-conditioned V2V generation." [Source: arxiv-2612.27215-causal-parallel-decoding-distillation-for-few-st.pdf p.9]

> "the camera-controlled Wan2.1-I2V-14B student with KV memory generates 60 s rollouts in real time on a single NVIDIA GB300 GPU (16 fps with the Wan decoder, 18 fps with TAEHV) and at 53 fps on eight GPUs with the Wan decoder." [Source: arxiv-2612.27215-causal-parallel-decoding-distillation-for-few-st.pdf p.9]
