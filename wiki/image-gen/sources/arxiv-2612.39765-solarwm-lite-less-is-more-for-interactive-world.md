---
title: "SolarWM-Lite: Less Is More for Interactive World Models (arXiv 2612.39765)"
type: source
related:
  - concepts/world-models-video-generation.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.39765-solarwm-lite-less-is-more-for-interactive-world.pdf
---

## Raw Concept

| Field | Value |
|---|---|
| Title | SolarWM-Lite: Less Is More for Interactive World Models |
| Authors | Junchao Huang, Shengju Qian, Zixin Zhang, Zhuoran Zhao, Guian Fang, Dongyue Lu, Xinye Li, Yue Su, Xianghao Kong, Yihua Du, Zhuotao Tian, Xinting Hu, Shaoshuai Shi, Xin Wang, Li Jiang |
| Affiliation | CUHK-SZ; SLAI; NUS; CUHK; HKUST; HKUST-GZ; HKU |
| Type | Preprint, arXiv 2612.39765v1 [cs.CV] |
| arXiv | 2612.39765, 23 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.39765-solarwm-lite-less-is-more-for-interactive-world.pdf` |
| URL | https://arxiv.org/abs/2612.39765 |
| Pages | 23 |
| Read status | read |

## Narrative

SolarWM-Lite is a training framework and SolarWM-H3-Lite is its 33B camera-controlled interactive world model, built on MiniMax-H3. The paper tests whether interactive world models need more data, more steps, and a full retraining pipeline for every new capability. Its answer is to curate a small clip set and to attach new capabilities as transferable LoRAs. [Source: arxiv-2612.39765-solarwm-lite-less-is-more-for-interactive-world.pdf p.1]

### Data and training

The data engine converts 1.43M clips from ten sources into a frame-aligned record of video, audio, metric camera, captions, and quality metadata. The authors keep only 67k key clips (under 5% of the corpus) that balance event-rich dynamics, aligned audio, and clean camera motion. They shorten the bidirectional adaptation stage from 20k to 4k steps (80% fewer). [Source: arxiv-2612.39765-solarwm-lite-less-is-more-for-interactive-world.pdf p.1] [Source: arxiv-2612.39765-solarwm-lite-less-is-more-for-interactive-world.pdf p.5]

### Key numbers

| Metric | Value |
|---|---|
| FVD, bidirectional (held-out test set) | 214.87 → 164.55 (−23%) |
| WBench navigation overall | 74.8 → 82.7 (first among compared models) |
| WBench video quality / setting | 77.4 → 84.7 / 72.3 → 88.2 |
| Orbia, 4-step student + Memory LoRA | 81.41 overall; persistence 70.28 → 79.89 |
| DiT chunk time | 2,396.5 ms → 539.9 ms |
| Equivalent DiT throughput | 7.1 → 31.5 FPS |
| Streaming DiT+VAE | 24.4 FPS at 768p |
| Action-to-first-frame latency | 6.90 s → 0.58 s |

Sources: [Source: arxiv-2612.39765-solarwm-lite-less-is-more-for-interactive-world.pdf p.5] [Source: arxiv-2612.39765-solarwm-lite-less-is-more-for-interactive-world.pdf p.6] [Source: arxiv-2612.39765-solarwm-lite-less-is-more-for-interactive-world.pdf p.7] [Source: arxiv-2612.39765-solarwm-lite-less-is-more-for-interactive-world.pdf p.12]

### Plug-in capability LoRAs

The event LoRA adds text-triggered events. Event tokens are visible only to chunks from the trigger point onward, so the history before the event does not change. The memory LoRA retrieves overlapping previously generated views and feeds them back as memory tokens that keep their own camera poses. Both LoRAs are trained once on the frozen teacher-forced causal model and plugged directly into the 4-step student without re-distillation. [Source: arxiv-2612.39765-solarwm-lite-less-is-more-for-interactive-world.pdf p.2]

### Why it matters

This is a hardware-relevant world-model result: a smaller curated corpus and fewer steps improve FVD, and capability adapters transfer to the distilled student. It speaks to training efficiency for interactive video world models. [TENTATIVE — author-reported benchmark runs]

### Limits

The event interface has five practical boundaries: one active event slot serializes overlapping prompts at 0.71 s chunk edges; weather and lighting changes have no continuous intensity control; chunk-level masking limits response latency to one 17-frame chunk (0.71 s); new objects can take about 0.5 s to settle and worst-case bidirectional lag is about one chunk (0.7 s); and the 4-step student can break physical surface contact on unseen fine hand manipulation. [Source: arxiv-2612.39765-solarwm-lite-less-is-more-for-interactive-world.pdf p.14]

## Snippets

> "Compared with SolarWM-H3, SolarWM-H3-Lite reduces FVD from 214.87 to 164.55 (23%) for bidirectional generation on the same held-out test set." [Source: arxiv-2612.39765-solarwm-lite-less-is-more-for-interactive-world.pdf p.5]

> "The optimizations in Sec. 3.5 reduce full DiT chunk time from 2,396.5 ms to 539.9 ms, raising equivalent throughput from 7.1 to 31.5 FPS." [Source: arxiv-2612.39765-solarwm-lite-less-is-more-for-interactive-world.pdf p.7]

> "the serial DiT–VAE pipeline reaches 24.4 FPS in steady state." [Source: arxiv-2612.39765-solarwm-lite-less-is-more-for-interactive-world.pdf p.7]
