---
title: Amodal intrinsic layer decomposition for object reinsertion
type: concept
related:
  - sources/arxiv-2611-37846-intrinsiclayers-amodal-intrinsic-layers.md
  - entities/models/intrinsiclayers.md
  - concepts/albedo-guided-instance-video-editing.md
  - concepts/pixel-space-image-matting.md
  - concepts/video-try-on-anything.md
  - concepts/two-pass-generation-workflow.md
  - sources/eval-2026-12-13-url-10-live2d-forge.md
maturity: draft
updated: 2026-12-13
---

## Raw Concept

Question this page answers: what does a single image need to give up before its objects can be reused in a new scene?

From IntrinsicLayers (arXiv:2611.37846, Beihang University and Meitu MT Lab), ingested 2026-12-03. See @sources/arxiv-2611-37846-intrinsiclayers-amodal-intrinsic-layers.md.

## Narrative

### Three properties a reusable asset needs

A cutout is not an asset. An object pulled from a photo is only reusable if it has three properties:

1. **Completeness.** Parts hidden behind other objects are inferred, not missing.
2. **Decoupling.** Appearance carries material, not the original room's light and reflections.
3. **A clean plate.** The background is free of the object and of its shadows, reflections, and emitted light.

Each property fails on its own. A layer method can complete occlusions but leaves the look coupled to the source scene. An inverse renderer decouples material but only on visible surfaces, and it leaves a hole rather than a background. Neither gives a background free of an emissive object's glow.

### The counterfactual trick

Supervision for removal is the hard part, because a real photo has no object-absent twin. IntrinsicPairs renders each Blender scene twice, with and without the target, from one viewpoint. The absent render is ground truth for the clean plate. The difference between the two renders is the object's full effect on the scene, including reflections and emitted light. This is the same move that made amodal completion trainable: manufacture the missing counterfactual by rendering it.

### Six streams, one noise level

The model denoises background, foreground, and the intrinsic maps together at a shared noise level. The streams attend to each other, so the foreground completion informs the background and the material maps inform the foreground.

Material properties get their own conditioning path. Learned queries read the scene features and emit metalness, roughness, and transmission cues. Those cues enter the material stream through adapters. This is a different route from a text prompt: the model reads material evidence from the scene itself.

### Why a frozen inserter is a teacher

A per-pixel loss on an emission map is a weak signal. An emission bulb may cover 1% of pixels but light 40% of the scene. Pixel error under-counts that.

The fix is to supervise through the effect. A frozen insertion model renders the scene from the predicted attributes. If the attributes are wrong, the rendered scene moves away from the scene rendered from ground-truth attributes. Matching the two single-step scene velocities gives a loss that spreads across every affected token. This is why emission improves most in the second training stage.

The general lesson: when an attribute's effect is spatially diffuse, supervise the effect, not the map.

### Pipeline position

Compared with matting, this concept does more. Matting returns alpha only; see @concepts/pixel-space-image-matting.md. IntrinsicLayers returns alpha, a completed occluded region, a clean plate, and physical material maps.

For video, the closest neighbour is AlbedoEdit, which edits albedo on an instance across frames; see @concepts/albedo-guided-instance-video-editing.md. AlbedoEdit assumes a first-frame albedo and an edit; IntrinsicLayers estimates the amodal layers and can reinsert them.

### Limits

- Still images only. No temporal consistency across frames.
- Heavily dependent on rendered training data. Real-world emission and transmission may differ from Blender's light transport.
- Requires a 20B-class backbone and 40 sampling steps at inference.
- Reinsertion is a separate model, so quality depends on that model as much as on the extracted layers.
