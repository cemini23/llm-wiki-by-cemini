---
title: "WorldRender — multi-fidelity proxy dataset for world models (arXiv:2612.11702)"
type: source
related:
  - concepts/world-models-video-generation.md
  - concepts/latent-spatial-memory-video-world-models.md
  - concepts/implicit-memory-retrieval-video-world-models.md
read_status: skimmed
maturity: draft
created: 2026-12-10
updated: 2026-12-10
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | WorldRender: A Multi-Modal and Multi-Fidelity Dataset for Proxy-Conditioned World Modeling |
| Authors | Chaofan Luo, Zihao Yang, Wangbo Yu, Wenbo Hu, Xiao-Lei Li, Yiran Wang, Zhihang Zhong, Shaofeng Zhang, Ying Shan, Yanyong Zhang (Tencent ARC Lab IEG + Tsinghua + SJTU) |
| Type | arXiv:2612.11702v1 [cs.CV], 22 pages |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.11702-worldrender-a-multi-modal-and-multi-fidelity-dat.pdf` |
| URL | https://arxiv.org/abs/2612.11702 · https://luocfprime.github.io/WorldRender/ |
| Retrieved | 2026-12-10 |
| Read status | skimmed (abstract, introduction) |

## Narrative

WorldRender is a synthetic rendering dataset for **proxy-conditioned video world models**. An agent builds a coarse scene proxy, and a video diffusion model adds realistic appearance under that geometric control.

**Contents.** 461 game maps. The authors report 3,699 local revisit trajectories. Each sequence pairs RGB video with:

- white-box proxies at fine, medium and coarse levels of detail,
- aligned depth, surface normals, optical flow,
- material buffers (albedo, roughness, metallic),
- first-person and third-person views.

The proxy pipeline is agentic: it decides which scene parts to keep, merge, or remove. The authors state that this preserves object identity better than primitive abstraction methods.

**The memory mechanism.** The paper adds a geometry-guided memory step. It traces visible surfaces through the rendered proxy depth back to historical cameras, then selects reference views with occlusion-aware visibility tests. This is a target-to-history formulation. The authors state that it avoids sampling errors in sparse forward projection.

**The benchmark.** The paper adds an appearance-memory benchmark over scenes and revisit intervals. It measures how well a model keeps generated content under proxy control. Trained on WorldRender, the model is reported to beat closed-source models on revisit consistency `[TENTATIVE]`.

### Judgement — generation or evaluation

It is **both**, and the distinction is useful.

- **As a dataset**, it trains proxy-conditioned generation across proxy fidelities.
- **As a benchmark**, it measures revisit consistency, which is the hard failure of long-horizon world models.
- **As a memory method**, the visibility-test retrieval is a transferable design.

The honest limit: the scenes are game maps. The proxy types are white-box renders of game assets. Generalization to real footage or hand-built meshes is not tested here. Dataset licence and release status are not stated in the text read. `[NEEDS VERIFICATION 2026-12-10]`

## Snippets

> "We introduce WorldRender, the largest open-source synthetic rendering dataset to date for proxy-conditioned world modeling with 461 scenes." [Source: arxiv-2612.11702 p.2]

> "Our memory tracing uses rendered proxy depth to trace target-visible surfaces back to historical cameras and select complementary references through occlusion-aware visibility tests." [Source: arxiv-2612.11702 p.2]

## Dead Ends

- **Using this as a general image dataset.** It is game-rendered footage with exact geometry. It does not train photorealism on real scenes.
- **Assuming the dataset is downloadable.** Release terms are not stated in the text read.
