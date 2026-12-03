---
title: "IntrinsicLayers — amodal layering plus intrinsic decomposition for object editing and reinsertion (arXiv:2611.37846)"
type: source
related:
  - concepts/amodal-intrinsic-layer-decomposition.md
  - entities/models/intrinsiclayers.md
  - concepts/albedo-guided-instance-video-editing.md
  - concepts/pixel-space-image-matting.md
  - concepts/video-try-on-anything.md
maturity: draft
read_status: read
updated: 2026-12-03
---

## Raw Concept

| Field | Value |
|---|---|
| Title | Intrinsic Layers: Unifying Amodal Layering and Intrinsic Decomposition for Object Editing and Cross-Scene Reinsertion |
| Authors | Rui Chen, Yue Gong (equal contribution), Xiang Li, Dongliang Shao, Le Zhang, Jun Huang, Xiaochao Qu, Luoqi Liu, Junlin Hu (corresponding), Ting Liu (corresponding) |
| Affiliations | Beihang University; MT Lab, Meitu Inc. |
| Type | arXiv:2611.37846v1 [cs.CV] |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2611.37846-intrinsic-layers-unifying-amodal-layering-and-in.pdf` |
| URL | https://arxiv.org/abs/2611.37846 · https://cr-1201.github.io/IntrinsicLayers/ |
| Retrieved | 2026-11-30 |
| Pages | 36 |
| Read status | read (abstract, method, results tables, ablations, conclusion) |

## Narrative

### What it is

IntrinsicLayers takes one image and returns a reusable object asset plus a clean background. The asset is complete, even where the object was occluded. It carries separate physical attributes, not baked-in RGB. The background is free of the object and its effects.

Four outputs come from one forward pass:

1. Amodal foreground RGBA, complete behind occluders.
2. Object-absent background.
3. Intrinsic maps: albedo, normal, metalness, roughness, transmission, emission.
4. Whatever is needed for reinsertion into a new scene.

### The two gaps it closes

**Layering alone** gives an RGBA cutout, but the cutout keeps the original scene's light and reflections. Reuse in a new scene looks wrong. The cutout also has no material controls, so material edits are impossible.

**Inverse rendering alone** gives albedo and normals, but only on visible surfaces. It does not complete occluded regions, and it does not produce an object-free background.

IntrinsicLayers does both in one diffusion Transformer, with six denoised streams that share a noise level.

### Data — IntrinsicPairs

The supervision needs a counterfactual. So each Blender scene is rendered twice: once with the target object and once without, from the same viewpoint. Each pair carries an amodal foreground and intrinsic annotations. The pairs also supervise the light transport from transparent and emissive objects, which a single RGB image cannot specify.

Scenes are assembled from Objaverse++ objects, a background pool, and an LLM-guided matching agent. IntrinsicPairs-Test holds 300 samples. Both the foreground assets and the background scenes are disjoint from training.

### Method

- **Base model:** Qwen-Image-2.1 with rank-64 LoRA at 1024×1024.
- **Material query conditioning:** learned queries read scene features and emit metalness, roughness, and transmission cues. The cues enter the material stream through adapters.
- **Stage I, supervised joint decomposition:** flow matching on all six streams, plus decoded pixel losses on colour, alpha, normals, material maps, and emission. 15k steps.
- **Stage II, insertion-response consistency:** a frozen companion model, IntrinsicInsert, generates a scene from a target background and the predicted attributes. The loss matches its single-step scene velocity under predicted attributes against ground-truth attributes. Gradients reach the predicted maps through the frozen model. 5k further steps.

IntrinsicInsert needs no target geometry and no target light rig. It takes the RGB background, a placement box, and the attribute references. It handles transmission and emission adaptation from that alone.

### Results

IntrinsicPairs-Test, single view, camera-space normals:

| Measure | IntrinsicLayers | Best baseline |
|---|---|---|
| Albedo PSNR / SSIM / LPIPS | 21.56 / 0.774 / 0.145 | DiffusionRenderer 15.05 / 0.671 / 0.335 |
| Normal mean angle (lower is better) | 15.07° | Marigold V2 15.88° |
| Normal 11.25° accuracy | 60.20% | Marigold V2 56.74% |
| Metalness MSE / MAE | 0.053 / 0.091 | SuperMat 0.097 / 0.189 |
| Roughness MSE / MAE | 0.038 / 0.139 | SuperMat 0.063 / 0.192 |

It also leads the albedo numbers on Arb-Objaverse, TensoIR-Synthetic, and Stanford-ORB against the same inverse-rendering baselines.

### Ablation

Stage I gives most of the material gain. Stage II, the insertion-response term, adds the emission gain: emission PSNR rises from 55.00 to 59.50. The authors explain this plainly. Emission can cover a small map region but light a large part of the scene, so a per-pixel loss under-weights it, while a scene-velocity loss spreads the signal across many tokens.

### Workspace relevance

This is a **compositing and asset-extraction** tool, not a generator. Its value for persona work is the reusable asset: pull a character, garment, or prop out of one image, edit its material, and reinsert it with plausible shadow and reflection.

Two limits matter. It is built on Qwen-Image-2.1, so it inherits that model's licence and censoring behaviour. And it takes 40-step Euler sampling on a 20B-class backbone, so it is a workstation tool, not a laptop tool.

It is a still-image method. The video analogue is AlbedoEdit, which edits instance albedo in video; see @concepts/albedo-guided-instance-video-editing.md.
