---
title: "RUAcc-3D — chip and harness co-design for robot-use agents"
type: source
maturity: draft
read_status: read
updated: 2026-12-08
related:
  - concepts/agentic-robotics-harness.md
  - concepts/system-scaling-harness-agentic-ai.md
  - concepts/kv-cache-working-set-serving.md
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | RUAcc-3D: Toward Practical Robot-Use Agents via Chip and Harness Co-Design |
| Authors | Dongzhan Zhou, Xinchi Zhou, Ming Yang, Gang Wu, Wanli Ouyang, Weinan Zhang (Shanghai AI Laboratory; LibSemi AI; SJTU; CUHK) |
| arXiv | 2612.11103 [cs.RO] |
| File | `arxiv-2612.11103-ruacc-3d-toward-practical-robot-use-agents-via-c.pdf` |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.11103-ruacc-3d-toward-practical-robot-use-agents-via-c.pdf` |
| Retrieved | 2026-12-08 |
| Pages | 35 |
| URL | https://arxiv.org/abs/2612.11103 |
| Read status | read (abstract, introduction, profiling result) |

## Narrative

### The measurement that frames the paper

Over a thousand trajectories of an open-source robot-use agent on LIBERO-Pro and RoboDojo: the robot spends more than 90% of each episode waiting for the model, and **single-stream decode takes about 80% of total time**. Multimodal history passes 100k tokens per call, but more than 90% of each request hits the prefix KV cache, so uncached input is only about five times the output.

Batching cannot fix this. A physical robot runs a strictly sequential loop; batching raises server throughput and leaves one robot's critical path unchanged. On DeepSeek-V4.1-Flash, each token streams about 13 GB of active weights, which caps the official API near 170 tokens per second.

### The two halves

**Chip.** RUAcc-3D is a 3D-stacked accelerator: DRAM directly above 128 cores, 64 TB/s. Co-designed kernels sustain over 96% of 3D DRAM bandwidth in decode and up to 67.8% whole-chip Tensor MFU in prefill. In architectural simulation it decodes one stream at about 3,300 tokens per second across contexts up to 640K tokens, and keeps 85% of its decode speed at one third of the compute clock.

**Harness.** Because decode still dominates even on that chip, the authors add a general, **stateless** tool layer. It computes geometry from public observations, refuses unsafe or unreachable actions before execution, and stabilises low-level motion inside the executor.

### Results

| Metric | Value |
|--------|-------|
| RoboDojo success, tool layer only | 11.1% → 29.4% |
| Decode tokens per success, tool layer | −65% |
| Inference time per successful task, RoboDojo | about 160 min (official API) → about 8 min (RUAcc-3D) → under 3 min (with tool layer), 56.4× total |
| LIBERO-Pro | about 11 min → under 30 s, 22.2× total |

[TENTATIVE: author-reported, simulated accelerator design; not measured silicon]

### Bearing on ccc

Robotics-lane content, but two structural lessons survive the domain:

1. **A harness has a speed floor set by serving.** No amount of harness cleverness shortens a single-stream decode on a fixed model and API. When a user complains that an agent is slow, measure the decode share before rewriting the loop.
2. **A stateless tool layer that refuses before acting is a good shape.** The tool computes from public observations only, holds no hidden state, and rejects impossible actions before they run. That is the pre-execution gate pattern, applied to motion instead of to repositories. It raised success and cut tokens per success at the same time, which is rare.

What does not transfer: the chip. The numbers above come from architectural simulation of a proposed 3D-stacked design, not from hardware anyone can buy.

## Snippets

> "Optimizing the agent harness alone cannot deliver deployable speed without dedicated low-latency serving." [Source: arxiv-2612.11103-ruacc-3d-toward-practical-robot-use-agents-via-c.pdf p.1]

> "the tool layer raises RoboDojo leaderboard success rate from 11.1% to 29.4% while cutting decode tokens per success by 65%" [Source: same file, p.1]
