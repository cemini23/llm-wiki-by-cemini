---
title: AHa-3D — 3D-based feedback and refinement loop for agentic Real2Sim (2026-12-12)
type: source
tags: [source, arxiv, 3d, blender, asset-pipeline, real2sim, agent-harness]
keywords: [aha-3d, real2sim, blender-program, x-ray-overlay, chamfer-distance, gpt-6-astra]
related:
  - concepts/agentic-real2sim-blender-harness.md
  - concepts/vibeworlding-3d-agent-stub.md
  - concepts/art-pipeline-v0-requirements.md
  - concepts/ai-assisted-game-dev-workflows.md
  - concepts/agent-harness-castle-project.md
read_status: read
source_type: arxiv-paper
source_url: https://arxiv.org/abs/2612.15487
maturity: draft
updated: 2026-12-12
---

## Raw Concept

**arXiv:2612.15487** — AHa-3D, a harness that turns a photo or a video of a room into a complete Blender scene program. Congrong Xu, Siyuan Bian and Jun Gao, University of Michigan. Submitted 9 December 2026. Category cs.CV.

Location: `research to be indexed/game-dev/arxiv-2612.15487-aha-3d-3d-based-feedback-and-refinement-loop-for.pdf`.

## Narrative

### The problem the paper names [CONFIRMED]

A frontier coding agent can write a whole room as a Blender program. The scene still has errors: missing objects, shifted objects, wrong sizes, and lighting or textures that do not match the input. The agent works in a loop: write the program, render, compare with the input, edit. The paper finds a fault in each half of that loop.

| Loop half | Fault | Cause |
|-----------|-------|-------|
| Feedback | The agent cannot locate the error | It does not know which objects and frames to inspect, and it misses small misalignments in a side-by-side image |
| Refinement | The agent tunes numbers by trial and error | Object poses and light powers need a solver, not a guess |

### What the harness does [CONFIRMED]

AHa-3D moves the 3D vision work into tools. The agent keeps only the judgement: what is wrong, and which fix to accept.

- **Feedback** — priority queues rank objects by their physical error. Frame proposals pick the frames that show each item best. X-Ray projects the depth difference and the object edges onto the input image, so a few-pixel offset becomes visible.
- **Refinement** — numerical solvers fit each object pose and each light power. The agent accepts or rejects each fit.

This is the same split as the castle-sim harness rule: tools compute, the agent decides. See @concepts/agent-harness-castle-project.md.

### Results [TENTATIVE]

Result numbers come from one paper. No independent replication exists.

| Metric | Result |
|--------|--------|
| Chamfer Distance, best prior, HARMONY300 | −20% |
| Photometric loss, HARMONY300 | halved |
| Video benchmarks | beats all baselines, two suites |
| Cost per scene | lowest among the compared systems; HARMONY reports no cost |

Evaluation covers 50 HARMONY300 scenes, plus in-the-wild RGB video with no depth and with occlusions.

### Why this page is in game-dev [CONFIRMED]

The product is an agent-written Blender scene. That is an asset and level-blockout pipeline. The transferable part is the harness design, not the room reconstruction target:

1. **Give the agent a measuring tool, not an eyeball task.** A side-by-side render hides a small offset. An overlay that marks the offset does not.
2. **Split the error into a ranked queue.** The agent fixes the worst object first. This stops it from wandering over a whole scene.
3. **Use a solver for numbers, and let the agent judge the fit.** Pose and light values are optimisation problems. The agent should not predict them token by token.
4. **Keep a cost column.** The paper reports cost per scene beside quality. A harness claim without cost is incomplete. See @sources/arxiv-2612.15434-six-pitfalls-agent-cost-measurement-2026-12-12.md.

Status for castle-sim: research shelf. The target is a Godot castle, not a Blender room. The pattern fits a later 3D asset or greybox step, and it does not fit milestone v0. See @concepts/vertical-slice-v0.md.

### Cross-wiki

- 3D world construction agents → @concepts/vibeworlding-3d-agent-stub.md, with depth in @ccc-wiki
- Generated 3D assets and textures → @image-gen-wiki

## Snippets

```
"In feedback, the agent struggles to locate errors: it does not know which objects and frames to inspect, and can overlook small misalignments."
AHa-3D "brings 3D vision into the agentic loop as tools and leaves the judgments to the agent."
X-Ray "overlays the depth difference and the object's edges on the input, so that even a few-pixel offset becomes visible."
```

## Dead Ends

- Direct castle-sim use: the pipeline reconstructs an existing room from a photo. Castle-sim needs authored medieval geometry, not a digital twin of a real room.
- Running the full AHa-3D stack on the laptop: it depends on GPT-6 Astra and 3D vision models. No local port was tested.
