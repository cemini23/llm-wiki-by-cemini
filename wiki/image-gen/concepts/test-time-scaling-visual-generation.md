---
title: Test-time scaling for visual generation — breadth, depth, hybrid
type: concept
related:
  - sources/arxiv-2612-17346-code-as-pixels-image-diffusion-programs.md
  - concepts/pixel-space-programmatic-image-editing.md
  - sources/arxiv-2612-11710-test-time-scaling-visual-generation.md
  - concepts/decomposed-graded-verifier.md
  - concepts/video-generation-energy-scaling-laws.md
  - concepts/budget-aware-diffusion-caching.md
maturity: draft
created: 2026-12-10
updated: 2026-12-13
---

## Raw Concept

The question this page answers: **given a fixed inference budget, where should the compute go for an image prompt?** The evidence base is Jaiswal et al. (arXiv:2612.11710), a systematic comparison across five strategies.

## Narrative

**Four axes of test-time compute.**

| Axis | Mechanism | Best when |
|------|-----------|-----------|
| Depth (sampler) | More denoising steps | The model is under-sampled |
| Breadth | N samples plus verifier | The prompt is simple and throughput matters |
| Construction | Plan, then build sub-goals | The prompt decomposes cleanly |
| Refinement | Generate, verify, edit | Many bindings must all hold |
| Hybrid | Breadth plus construction plus refinement | Correctness is the priority |

**The decision rule.** Match the policy to the prompt and to the deployment bottleneck. Breadth is parallel and cheap per unit time. Refinement is sequential and repairs semantic errors, but it needs a good verifier and a good editor. Construction is the weakest of the three: the paper finds that early layout choices constrain later steps, so it does not behave like chain-of-thought in text.

**Cost is not the only constraint.** Refinement adds latency and can lose visual quality through repeated edits. Breadth multiplies memory and verifier calls. Depth is the cheapest lever and the first to saturate.

**The verifier is the bottleneck.** Every strategy except pure depth depends on a judge. A binary judge caps the gain. A graded, decomposed verifier (@concepts/decomposed-graded-verifier.md) is what makes refinement and best-of-N pay.

**Relation to efficiency work.** Caching and distillation (@concepts/budget-aware-diffusion-caching.md) lower the cost of one call. Test-time scaling spends more calls. The two compose: a cheaper base model makes a larger search budget affordable, which is exactly the paper's headline configuration.

## Snippets

> "With only an 8-step Qwen-Image-2.1-Turbo and Inkling 2 Mini, our best hybrid policy beats GPT-Image-2.6 (flare) in prompt adherence on GenEval2 and T2I-CoReBench." [Source: arxiv-2612.11710 p.1]

> "Refinement-based scaling is bottlenecked by verifier and editor reliability." [Source: arxiv-2612.11710 p.1]

## Dead Ends

- **Assuming depth scaling always helps.** Past a point, more denoising steps do not add bindings.
- **Assuming step-by-step always helps.** The paper finds the opposite for layout and scale decisions.
