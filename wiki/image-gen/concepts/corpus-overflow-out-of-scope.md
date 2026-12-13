---
title: Corpus overflow — out-of-scope research stubs
type: concept
related:
  - sources/arxiv-2611-37877-echomerit-clinical-echo-agent.md
  - sources/arxiv-2612-04328-aftermath-3d-world-motion.md
  - sources/arxiv-2612-06316-loopdrive-autonomous-driving.md
  - sources/arxiv-2612-07921-llm-introspection-verbalization-workshop.md
  - sources/arxiv-2612-17345-vitro-refractive-container-extraction.md
maturity: draft
created: 2026-12-06
updated: 2026-12-13
---

## Raw Concept

Question this page answers: where do ingests go when a paper arrives in this domain's inbox but has no image-generation or image-editing content?

Mirrors the same hub in `@seo-wiki/concepts/corpus-overflow-out-of-scope.md` and `@osint-wiki/concepts/corpus-overflow-out-of-scope.md`.

## Narrative

### Inclusion criteria

A source lands here when it was dropped into the image-gen inbox, a source page was created for inventory, and the paper has no image-generation or image-editing content. The usual cause is a category match: `cs.CV` covers robotics, autonomous driving, 3D reconstruction and clinical imaging, none of which is generated pixels.

### Why keep them

Deleting the page loses the record that the source was already triaged and rejected. The next sweep would fetch it again and reach the same conclusion. Keeping it here is the "we looked, we passed" marker, and it stops the domain accumulating unlinked pages.

### Current contents

| Stub | Topic | Why out of scope |
|---|---|---|
| @sources/arxiv-2611-37877-echomerit-clinical-echo-agent.md | EchoMERIT — clinical echocardiography agent (arXiv 2611.37877) | Clinical imaging agent. No generation, no editing. Reached this lane on a `cs.CV` match (2026-12-03) |
| @sources/arxiv-2612-04328-aftermath-3d-world-motion.md | AfterMath — predicting 3D world motion from human video (arXiv 2612.04328) | Predicts 3D point trajectories, not pixels. Motion forecasting, not generation (2026-12-06) |
| @sources/arxiv-2612-06316-loopdrive-autonomous-driving.md | LoopDrive — compact end-to-end autonomous driving (arXiv 2612.06316) | Driving policy. No generative model, no video synthesis (2026-12-06) |
| @sources/arxiv-2612-07921-llm-introspection-verbalization-workshop.md | LLM introspection / verbalization workshop paper | A workshop position paper on whether models can report their own internals. No image-generation content despite the `image-gen` inbox placement (2026-12-08) |
| @sources/arxiv-2612-17345-vitro-refractive-container-extraction.md | VITRO — extracting objects sealed in refractive containers | Gaussian ray tracing and inverse rendering, not generation. Diffusion serves only as a repair prior. Reached this lane on a category match (2026-12-13) |