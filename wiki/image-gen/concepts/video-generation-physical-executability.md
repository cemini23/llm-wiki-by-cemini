---
title: Video generation physical executability (Dream.exe)
type: concept
tags: [concept, video-generation, benchmark, world-model, physics, robotics, evaluation]
keywords: [Dream.exe, physical executability, video-to-execution, world model hypothesis, robot manipulation benchmark, simulation grounding]
related:
  - sources/arxiv-2612-17344-sophy-physical-plausibility-self-distillation.md
  - concepts/keyframe-interpolation-self-distillation.md
  - sources/arxiv-2606-04811-dream-exe-robot-executability.md
  - concepts/world-models-video-generation.md
  - sources/arxiv-yocausal-world-model-benchmark-2605-30346.md
  - sources/arxiv-proprio-physics-video-2605-28230.md
  - sources/arxiv-2603-18639-orthophys-physics-video.md
  - sources/video-generation-survey-2026.md
  - entities/models/wan-2-2.md
  - entities/models/hunyuanvideo-1-5.md
  - entities/models/ltx-2.md
  - sources/arxiv-2606-14317-causalmotion-physical-reasoning-video.md
  - concepts/vlm-guided-physical-video-generation.md
  - entities/models/causalmotion.md
  - concepts/physical-ai-native-world-model-stacks.md
  - sources/arxiv-2606-16533-kairos-native-world-model-stack.md
  - sources/arxiv-2606-18375-paiworld-3d-consistent-world-foundation.md
  - concepts/multi-view-3d-consistent-world-models.md
  - sources/arxiv-2609-38152-fracgen.md
  - sources/arxiv-2610-02197-hiphy.md
  - sources/arxiv-2610-06847-s2pd.md
  - concepts/serial-to-parallel-diffusion-schedule.md
  - sources/arxiv-2610-08791-world-models-physics-exam.md
  - sources/arxiv-2611.17324-k2v-generative-keyframing.md
  - concepts/training-free-keyframe-latent-conditioning.md
maturity: draft
created: 2026-06-07
updated: 2026-12-13
---

## Relations

@sources/arxiv-2606-04811-dream-exe-robot-executability.md @concepts/world-models-video-generation.md @sources/arxiv-yocausal-world-model-benchmark-2605-30346.md @entities/models/wan-2-2.md @sources/arxiv-2609-38152-fracgen.md @sources/arxiv-2610-02197-hiphy.md @sources/arxiv-2610-06847-s2pd.md @concepts/serial-to-parallel-diffusion-schedule.md @sources/arxiv-2610-08791-world-models-physics-exam.md

## Raw Concept

Concept from 2026-06-07 ingest — arXiv:2606.04811 Dream.exe.

## Narrative

**Gap in standard eval:** VBench / aesthetic scores measure how videos *look*, not whether implied motion could succeed in reality. A robot arm passing through a table scores like a valid grasp.

**Dream.exe criterion:** generated manipulation video → extracted 3D trajectory → **simulator execution success** as primary metric. Three tracks: visual QA, trajectory fidelity, closed-loop physics sim.

**Implication for world models:** internet-scale video generators (Wan, Hunyuan, LTX, closed APIs) may already encode **executable** physics — but **visual leadership ≠ physical leadership**. Persona/video operators should treat flashy I2V as untrusted for contact-heavy motion until executability-style probes exist for their domain.

**Wiki physics cluster:** YoCausal (causal understanding), Proprio (physics scoring at inference), OrthoPhys (multi-view plausibility) — Dream.exe adds **action grounding** via robot sim.

**Benchmark context (2026-11-14).** K2V reports on Physics-IQ Verified, a benchmark that scores error beyond the variance between two ground-truth videos. It reports a key finding for this page: visual quality and physical understanding are largely uncorrelated across current generators. K2V raises Wan2.2-14B from 32.2 to 55.0 on the I2V track, and states that Sora 2 scores 26.5. See @sources/arxiv-2611.17324-k2v-generative-keyframing.md.

## Snippets

(See @sources/arxiv-2606-04811-dream-exe-robot-executability.md)

## Dead Ends

Robot-manipulation-specific — not a lipsync/persona quality metric. No local benchmark runner at ingest.
