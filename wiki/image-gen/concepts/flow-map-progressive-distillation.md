---
title: Progressive Flow-Map Distillation (π-Flow family)
type: concept
related:
  - sources/arxiv-pi2-flow-progressive-distillation-2612.15428.md
  - concepts/diversity-collapse-in-distilled-generators.md
  - concepts/posterior-matching-distillation.md
maturity: draft
updated: 2026-12-12
---

## Raw Concept

Question this page answers: how do you cut a diffusion model to 2 steps without the diversity loss that comes with distribution matching?

Opened on the 2026-12-12 ingest of @sources/arxiv-pi2-flow-progressive-distillation-2612.15428.md.

## Narrative

### The two distillation families

| Family | Objective | Strength | Weakness |
|---|---|---|---|
| Distribution matching (DMD) | Match the student output distribution | High visual quality at few steps | Mode-seeking; loses diversity |
| Flow-map / trajectory | Reproduce the teacher's denoising path | Keeps diversity | Needs a valid teacher at student states |

Flow-map methods avoid Jacobian-vector products by learning a velocity policy. That is what made them scale to large image and video backbones.

### The failure mode of on-policy flow-map training

A student step is a jump. To learn a long jump, the student predicts an intermediate state and asks the teacher for the velocity there.

This is standard on-policy imitation, and it assumes the teacher is correct at every state the student visits. A diffusion teacher is correct only near its own trajectory. Small jumps stay close. Long jumps land outside the training distribution, where the teacher velocity is meaningless. The student then learns from bad labels, and 2-NFE quality collapses while 4-NFE quality holds.

### The progressive recipe

1. Train a 4-NFE student on-policy, but grow the jump length over training. Short jumps first keep queries inside the reliable region.
2. Distil the frozen 4-NFE student into a 1–2 NFE student along a small fixed set of its trajectories. Never query the velocity teacher after a long jump.
3. Use a fixed trajectory set, not fresh pairs. Fresh pairs plateau early because the supervision target keeps moving.

### What to take away

- The limit is teacher reliability, not student capacity. Diagnose distillation failures by where the student queries land.
- A curriculum is not just a speed trick here. It defines the valid supervision region.
- Distilling from your own distilled model is easier than distilling from the original teacher at a long horizon. Keep it in the family.
- Check the step budget separately. In the source, 4 NFE and 2 NFE improve, but the 1-NFE image result is worse on the overall score. Do not assume monotonic gain as steps fall.

### Relation to the diversity problem

DMD keeps the dominant modes and drops the rest. Trajectory distillation keeps the path, so it keeps the spread. This is why the π-Flow family trades a little quality for diversity and still competes. See @concepts/diversity-collapse-in-distilled-generators.md for the activation-level diagnosis, and @concepts/posterior-matching-distillation.md for the distribution-matching repair.

## Snippets

> "This on-policy training assumes that the teacher can provide valid supervision at any state the student visits, as in standard imitation learning (DAgger). A diffusion teacher, however, is reliable only near its own trajectories." [Source: arxiv-2612.15428-2-flow-analyzing-and-improving-flow.pdf p.1]
