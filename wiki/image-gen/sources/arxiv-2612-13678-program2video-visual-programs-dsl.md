---
title: "Program2Video — visual programs as a control vocabulary (arXiv:2612.13678)"
type: source
related:
  - concepts/code-proxy-video-control.md
  - concepts/knowledge-graph-structured-video-control.md
read_status: skimmed
maturity: draft
created: 2026-12-10
updated: 2026-12-10
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Program2Video: Visual Programs as a Unified Vocabulary for Controllable Video Generation |
| Authors | Niladri Shekhar Dutt, Hyeonho Jeong, Niloy J. Mitra, Jakub Fiser (Adobe Research + UCL) |
| Type | arXiv:2612.13678v1 [cs.CV], 41 pages |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.13678-program2video-visual-programs-as-a-unified-vocab.pdf` |
| URL | https://arxiv.org/abs/2612.13678 · https://program2video.github.io |
| Retrieved | 2026-12-10 |
| Read status | skimmed (abstract, introduction) |

## Narrative

Program2Video controls video generation with a **visual program** written in a domain-specific language. The program declares persistent entities, their states over time, camera moves, time warps and physics events. A compiler resolves everything into one world-time schedule and rasterizes it as a control video. The user can preview and edit that video before generation.

**Why a program, not a prompt.** Text and image prompts leave layout, motion and timing open. Point tracks and 3D proxies are hard to author and hard to edit when several objects move together. A program is readable by a person and by an LLM agent, and it can be revised line by line.

**Training.** The authors extract keyframes from augmented professional motion-graphics templates. Template execution gives exact geometry and timing for every entity. They then fine-tune a pretrained video diffusion transformer with low-rank adapters. The model is trained only on motion graphics.

**Controls exposed by the one representation.** Layout and count, physics, camera motion, bullet time, visual effects, light, lens focus, horizon.

**Real-video editing.** The pipeline extracts a program from a real video, the user edits it (add an entity, reverse a facing, spread a group), and the model regenerates.

**Results.** On realistic and motion-graphics benchmarks with exact spatiotemporal references, the paper reports better geometric and temporal accuracy than several baselines and common input representations. A user study and a VLM judge support the claim. On Physics-IQ Verified, it lifts Wan 2.2 by 12 points `[TENTATIVE]`. Code and benchmarks are stated to release upon acceptance.

### Judgement

This is a **real method**, not a paper about paper. It is the strongest form of the code-proxy idea seen in this wiki so far: the authored artifact compiles deterministically, and the renderer learns to follow it.

### Workspace relevance

- Shot planning for persona videos: camera orbit, bullet time and time warp become explicit values.
- Motion-graphics lane: the model was trained on motion graphics, so that is its strongest domain.
- LLM authoring: a DSL is a natural target for an agent, which fits the operator's agent-assisted video lane.

## Snippets

> "We argue that a control representation should (i) encode multiple factors (such as identity, location, motion, timing, stacking order, and camera movement) in a unified control space that can be used to supervise a video generator, and (ii) be easy for users and LLM agents to author and revise predictably." [Source: arxiv-2612.13678 p.1]

> "Trained solely on motion graphics, the model follows these programs more closely than existing controls, including on realistic videos and editing." [Source: arxiv-2612.13678 p.1]

## Dead Ends

- **Assuming code availability now.** The text states release upon acceptance. Check before planning an integration. `[NEEDS VERIFICATION 2026-12-10]`
- **Expecting photoreal humans.** Training data is motion graphics. Real-video results exist, but they are not the training distribution.
